"""Backup and restore service tests (file-level, isolated temp directories)."""

import json
import sqlite3
import tempfile
import zipfile
from pathlib import Path

from django.test import SimpleTestCase, override_settings

from doku_platform.database.backups import (
    BackupError,
    create_backup,
    list_backups,
    restore_backup,
)


class BackupServiceTests(SimpleTestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        root = Path(self._tmp.name)
        self.backup_dir = root / "backups"
        self.backup_dir.mkdir(parents=True, exist_ok=True)
        self.storage = root / "storage"
        self.db_path = root / "doku.sqlite3"
        self.storage.mkdir()
        (self.storage / "docs").mkdir()
        (self.storage / "docs" / "note.txt").write_text("hello", encoding="utf-8")
        connection = sqlite3.connect(str(self.db_path))
        connection.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT)")
        connection.execute("INSERT INTO items (name) VALUES ('first')")
        connection.commit()
        connection.close()
        self.override = override_settings(
            DOKU_BACKUP_DIR=str(self.backup_dir),
            STORAGE_ROOT=self.storage,
            DOKU_BACKUP_DATABASE_PATH=str(self.db_path),
        )
        self.override.enable()

    def tearDown(self):
        self.override.disable()
        self._tmp.cleanup()

    def _names(self):
        connection = sqlite3.connect(str(self.db_path))
        try:
            return [row[0] for row in connection.execute("SELECT name FROM items ORDER BY id")]
        finally:
            connection.close()

    def test_create_backup_writes_verified_archive_with_manifest_and_storage(self):
        result = create_backup(note="Test backup", created_by="tester")

        self.assertTrue(result["name"].startswith("doku-backup-"))
        self.assertTrue(result["path"].is_file())
        self.assertEqual(result["file_count"], 1)
        with zipfile.ZipFile(result["path"]) as archive:
            names = set(archive.namelist())
            self.assertIn("manifest.json", names)
            self.assertIn("database.sqlite3", names)
            self.assertIn("storage/docs/note.txt", names)
            manifest = json.loads(archive.read("manifest.json"))
        self.assertEqual(manifest["note"], "Test backup")
        self.assertEqual(manifest["created_by"], "tester")

    def test_list_backups_returns_newest_first_with_manifest_metadata(self):
        first = create_backup(note="First", created_by="a")
        second = create_backup(note="Second", created_by="b")

        rows = list_backups()

        self.assertEqual([row["name"] for row in rows], [second["name"], first["name"]])
        self.assertEqual(rows[0]["note"], "Second")
        self.assertEqual(rows[1]["created_by"], "a")

    def test_restore_replaces_database_and_storage_and_keeps_safety_backup(self):
        backup = create_backup(note="Before change", created_by="tester")

        connection = sqlite3.connect(str(self.db_path))
        connection.execute("INSERT INTO items (name) VALUES ('second')")
        connection.commit()
        connection.close()
        (self.storage / "docs" / "note.txt").write_text("changed", encoding="utf-8")
        (self.storage / "extra.txt").write_text("extra", encoding="utf-8")

        result = restore_backup(backup["name"])

        self.assertEqual(self._names(), ["first"])
        self.assertEqual((self.storage / "docs" / "note.txt").read_text(encoding="utf-8"), "hello")
        self.assertFalse((self.storage / "extra.txt").exists())
        self.assertIsNotNone(result["safety_backup"])
        self.assertTrue((self.backup_dir / result["safety_backup"]).is_file())

    def test_restore_rejects_path_traversal_and_missing_backup(self):
        bad = self.backup_dir / "doku-backup-evil.zip"
        with zipfile.ZipFile(bad, "w") as archive:
            archive.writestr("manifest.json", "{}")
            archive.writestr("database.sqlite3", b"not sqlite")
        with self.assertRaises(BackupError):
            restore_backup("doku-backup-evil.zip")
        with self.assertRaises(BackupError):
            restore_backup("../doku.sqlite3")
        with self.assertRaises(BackupError):
            restore_backup("doku-backup-missing.zip")

    def test_restore_rejects_archive_with_unexpected_member(self):
        good = create_backup(note="", created_by="")
        tampered = self.backup_dir / "doku-backup-tampered.zip"
        with zipfile.ZipFile(good["path"]) as source, zipfile.ZipFile(tampered, "w") as target:
            for name in source.namelist():
                target.writestr(name, source.read(name))
            target.writestr("evil.sh", "rm -rf /")
        with self.assertRaises(BackupError):
            restore_backup("doku-backup-tampered.zip")
