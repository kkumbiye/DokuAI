"""Restore a local backup archive after typed confirmation."""

from django.core.management.base import BaseCommand, CommandError

from doku_platform.database.backups import BackupError, restore_backup


class Command(BaseCommand):
    help = "Restore the database and stored files from a backup archive."

    def add_arguments(self, parser):
        parser.add_argument("name", help="Backup file name, for example doku-backup-20261223-120000.zip")
        parser.add_argument(
            "--confirm",
            default="",
            help='Type "RESTORE" to confirm replacing the current database and files.',
        )

    def handle(self, *args, **options):
        if options["confirm"] != "RESTORE":
            raise CommandError('Restore cancelled. Pass --confirm RESTORE to replace current data.')
        try:
            result = restore_backup(options["name"])
        except BackupError as exc:
            raise CommandError(str(exc)) from exc
        self.stdout.write(
            self.style.SUCCESS(
                f"Restored {result['name']}. Safety backup: {result['safety_backup'] or 'none (no existing database)'}"
            )
        )
