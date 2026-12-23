"""Local backup and restore for the single-computer V1 deployment.

A backup is one zip archive under the configured backup directory containing:

- ``manifest.json`` - creation metadata (UTC timestamp, note, author, counts);
- ``database.sqlite3`` - a consistent snapshot taken with SQLite's online
  backup API (not a raw file copy);
- ``storage/<path>`` - the business file store (documents, job files).

Restore validates the archive first (member paths, SQLite integrity check),
takes an automatic safety backup of the current state, then replaces the
database and the file store. The web layer requires password re-authentication
and typed confirmation before calling :func:`restore_backup`.
"""

from __future__ import annotations

import json
import re
import shutil
import sqlite3
import tempfile
import zipfile
from datetime import UTC, datetime
from pathlib import Path

from django.conf import settings

BACKUP_PREFIX = "doku-backup-"
MANIFEST_NAME = "manifest.json"
DATABASE_NAME = "database.sqlite3"
STORAGE_PREFIX = "storage/"
_SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*\.zip$")


class BackupError(Exception):
    """A backup or restore problem with a plain-language message."""


def backup_dir() -> Path:
    configured = getattr(settings, "DOKU_BACKUP_DIR", "") or ""
    root = Path(configured) if configured else Path(settings.REPO_ROOT) / ".backups"
    root.mkdir(parents=True, exist_ok=True)
    return root


def _storage_root() -> Path:
    root = getattr(settings, "STORAGE_ROOT", None) or getattr(settings, "MEDIA_ROOT", None)
    if not root:
        raise BackupError("File storage is not configured.")
    path = Path(root)
    path.mkdir(parents=True, exist_ok=True)
    return path


def _database_path() -> Path:
    override = getattr(settings, "DOKU_BACKUP_DATABASE_PATH", "") or ""
    if override:
        return Path(override)
    database = settings.DATABASES["default"]
    engine = database.get("ENGINE", "")
    if engine != "django.db.backends.sqlite3":
        raise BackupError("Backup and restore are available for the local SQLite database only.")
    name = database.get("NAME")
    if not name or str(name) == ":memory:" or str(name).startswith("file:memorydb"):
        raise BackupError("The local database file is not available to back up.")
    return Path(name)


def _snapshot_database(source: Path, destination: Path) -> None:
    if not source.is_file():
        raise BackupError("The local database file could not be found.")
    try:
        src = sqlite3.connect(f"file:{source.as_posix()}?mode=ro", uri=True)
        dst = sqlite3.connect(str(destination))
        try:
            src.backup(dst)
        finally:
            dst.close()
            src.close()
    except sqlite3.Error as exc:
        raise BackupError("The database could not be read for backup.") from exc


def _safe_name(name: str) -> Path:
    if not name or not _SAFE_NAME.match(name):
        raise BackupError("Choose a valid backup file.")
    root = backup_dir().resolve()
    candidate = (root / name).resolve()
    if candidate.parent != root or not candidate.is_file():
        raise BackupError("The backup file could not be found.")
    return candidate


def backup_path(name: str) -> Path:
    """Resolve a backup file name inside the backup directory."""
    return _safe_name(name)


def create_backup(*, note: str = "", created_by: str = "") -> dict:
    """Create a verified zip backup and return its metadata."""
    source_db = _database_path()
    storage_root = _storage_root()
    root = backup_dir()
    timestamp = datetime.now(UTC)
    base = f"{BACKUP_PREFIX}{timestamp:%Y%m%d-%H%M%S}"
    name = f"{base}.zip"
    counter = 1
    while (root / name).exists():
        counter += 1
        name = f"{base}-{counter}.zip"
    final_path = root / name

    with tempfile.TemporaryDirectory() as tmp:
        snapshot = Path(tmp) / DATABASE_NAME
        _snapshot_database(source_db, snapshot)
        manifest = {
            "format": 1,
            "created_at": timestamp.isoformat(),
            "note": note.strip(),
            "created_by": created_by,
            "database": DATABASE_NAME,
            "storage_included": True,
        }
        temp_zip = Path(tmp) / "backup.zip"
        file_count = 0
        with zipfile.ZipFile(temp_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            archive.writestr(MANIFEST_NAME, json.dumps(manifest, indent=2))
            archive.write(snapshot, DATABASE_NAME)
            for path in sorted(storage_root.rglob("*")):
                if not path.is_file():
                    continue
                relative = path.relative_to(storage_root).as_posix()
                archive.write(path, f"{STORAGE_PREFIX}{relative}")
                file_count += 1
        # Verify the archive can be reopened before publishing it.
        with zipfile.ZipFile(temp_zip) as archive:
            if archive.testzip() is not None:
                raise BackupError("The backup archive failed its verification check.")
        shutil.move(str(temp_zip), final_path)

    return {
        "name": name,
        "path": final_path,
        "size_bytes": final_path.stat().st_size,
        "created_at": timestamp,
        "note": manifest["note"],
        "created_by": created_by,
        "file_count": file_count,
    }


def _manifest_for(path: Path) -> dict:
    try:
        with zipfile.ZipFile(path) as archive:
            raw = archive.read(MANIFEST_NAME)
        return json.loads(raw.decode("utf-8"))
    except (KeyError, ValueError, OSError, zipfile.BadZipFile):
        return {}


def list_backups() -> list[dict]:
    """Return known backups, newest first (by manifest timestamp, then mtime)."""
    root = backup_dir()
    rows = []
    for path in root.glob(f"{BACKUP_PREFIX}*.zip"):
        manifest = _manifest_for(path)
        modified = path.stat().st_mtime
        rows.append(
            {
                "name": path.name,
                "size_bytes": path.stat().st_size,
                "modified_at": datetime.fromtimestamp(modified, tz=UTC),
                "created_at": manifest.get("created_at", ""),
                "note": manifest.get("note", ""),
                "created_by": manifest.get("created_by", ""),
                "_sort": (manifest.get("created_at", ""), modified, path.name),
            }
        )
    rows.sort(key=lambda row: row["_sort"], reverse=True)
    for row in rows:
        row.pop("_sort", None)
    return rows


def _validated_members(archive: zipfile.ZipFile) -> list[str]:
    names = archive.namelist()
    if DATABASE_NAME not in names:
        raise BackupError("The archive does not contain a Doku database.")
    for name in names:
        if name in {MANIFEST_NAME, DATABASE_NAME}:
            continue
        if not name.startswith(STORAGE_PREFIX):
            raise BackupError("The archive contains unexpected files.")
        relative = name[len(STORAGE_PREFIX):]
        parts = Path(relative).parts
        if not relative or relative.startswith("/") or ".." in parts or "\\" in relative:
            raise BackupError("The archive contains an unsafe file path.")
    return names


def restore_backup(name: str) -> dict:
    """Validate and restore a backup, taking a safety backup first."""
    archive_path = _safe_name(name)
    database_path = _database_path()
    storage_root = _storage_root()
    root = backup_dir()

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        extracted_db = tmp_dir / DATABASE_NAME
        extract_dir = tmp_dir / "storage"
        extract_dir.mkdir()

        try:
            with zipfile.ZipFile(archive_path) as archive:
                _validated_members(archive)
                bad = archive.testzip()
                if bad is not None:
                    raise BackupError("The backup archive is damaged.")
                with archive.open(DATABASE_NAME) as src, open(extracted_db, "wb") as dst:
                    shutil.copyfileobj(src, dst)
                for member in archive.namelist():
                    if not member.startswith(STORAGE_PREFIX) or member.endswith("/"):
                        continue
                    relative = member[len(STORAGE_PREFIX):]
                    target = extract_dir / Path(relative)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with archive.open(member) as src, open(target, "wb") as dst:
                        shutil.copyfileobj(src, dst)
        except zipfile.BadZipFile as exc:
            raise BackupError("The backup archive is damaged.") from exc

        # Verify the extracted database before touching live data.
        try:
            check = sqlite3.connect(str(extracted_db))
            try:
                result = check.execute("PRAGMA integrity_check").fetchone()
            finally:
                check.close()
        except sqlite3.Error as exc:
            raise BackupError("The backup database could not be verified.") from exc
        if not result or result[0] != "ok":
            raise BackupError("The backup database failed its integrity check.")

        safety_name = None
        if database_path.is_file():
            safety = create_backup(
                note=f"Automatic safety backup before restoring {archive_path.name}",
                created_by="system",
            )
            safety_name = safety["name"]

        # Replace live state with the verified backup.
        from django.db import connections

        connections.close_all()
        try:
            database_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(extracted_db, database_path)
            # Remove current stored files, then copy the restored ones.
            for item in storage_root.iterdir():
                if item.is_dir():
                    shutil.rmtree(item)
                else:
                    item.unlink()
            for item in extract_dir.rglob("*"):
                if item.is_file():
                    relative = item.relative_to(extract_dir)
                    target = storage_root / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(item, target)
        except OSError as exc:
            raise BackupError(
                "The backup could not be restored; the automatic safety backup was kept."
            ) from exc

    return {
        "name": archive_path.name,
        "safety_backup": safety_name,
        "backup_dir": str(root),
    }


def delete_backup(name: str) -> None:
    path = _safe_name(name)
    path.unlink()
