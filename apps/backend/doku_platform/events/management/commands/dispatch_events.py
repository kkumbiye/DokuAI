"""Dispatch pending outbox events. Run periodically or after write bursts."""

from django.core.management.base import BaseCommand

from doku_platform.events.services import dispatch_pending


class Command(BaseCommand):
    help = "Process pending transactional outbox events."

    def add_arguments(self, parser):
        parser.add_argument("--limit", type=int, default=100)

    def handle(self, *args, **options):
        results = dispatch_pending(limit=options["limit"])
        self.stdout.write(
            self.style.SUCCESS(f"processed={results['processed']} failed={results['failed']}")
        )
