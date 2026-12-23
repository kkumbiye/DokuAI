"""Create a verified local backup of the Doku database and file store."""

from django.core.management.base import BaseCommand, CommandError

from doku_platform.database.backups import BackupError, create_backup


class Command(BaseCommand):
    help = "Create a backup archive of the local database and stored files."

    def add_arguments(self, parser):
        parser.add_argument("--note", default="", help="Optional note stored in the backup manifest.")

    def handle(self, *args, **options):
        try:
            result = create_backup(note=options["note"], created_by="management-command")
        except BackupError as exc:
            raise CommandError(str(exc)) from exc
        self.stdout.write(
            self.style.SUCCESS(
                f"Backup created: {result['name']} ({result['size_bytes']} bytes, "
                f"{result['file_count']} stored files)"
            )
        )
