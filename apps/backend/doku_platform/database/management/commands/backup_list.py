"""List available local backup archives."""

from django.core.management.base import BaseCommand, CommandError

from doku_platform.database.backups import BackupError, list_backups


class Command(BaseCommand):
    help = "List local Doku backup archives, newest first."

    def handle(self, *args, **options):
        try:
            rows = list_backups()
        except BackupError as exc:
            raise CommandError(str(exc)) from exc
        if not rows:
            self.stdout.write("No backups found.")
            return
        for row in rows:
            self.stdout.write(
                f"{row['name']}  {row['size_bytes']} bytes  {row['created_at'] or row['modified_at']}  {row['note']}"
            )
