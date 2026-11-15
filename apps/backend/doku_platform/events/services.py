"""Emit and dispatch domain events."""

import logging

from django.utils import timezone

from doku_platform.events.handlers import get_handlers
from doku_platform.events.models import EventOutbox, EventStatus
from doku_platform.monitoring.context import get_request_id

logger = logging.getLogger("doku.events")


def emit(
    event_type: str, aggregate_type: str, aggregate_id, payload: dict | None = None, *, business=None
) -> EventOutbox:
    """Record an event in the caller's transaction.

    Never call this outside a transaction that also writes the business
    change, or the outbox guarantee is lost.
    """
    correlation = get_request_id()
    return EventOutbox.objects.create(
        business_id=getattr(business, "id", business),
        event_type=event_type,
        aggregate_type=aggregate_type,
        aggregate_id=aggregate_id,
        event_payload=payload or {},
        correlation_id=str(correlation) if correlation else "",
    )


def dispatch_pending(limit: int = 100) -> dict:
    """Process pending events. Safe to re-run; handlers must be idempotent."""
    results = {"processed": 0, "failed": 0}
    pending = EventOutbox.objects.filter(processing_status=EventStatus.PENDING).order_by("created_at")[:limit]

    for event in pending:
        handlers = get_handlers(event.event_type)
        try:
            for handler in handlers:
                handler(event)
            event.processing_status = EventStatus.PROCESSED
            event.processed_at = timezone.now()
            event.last_error = ""
            results["processed"] += 1
        except Exception as exc:  # pragma: no cover - defensive
            event.attempts += 1
            event.last_error = str(exc)[:2000]
            if event.attempts >= 5:
                event.processing_status = EventStatus.FAILED
            results["failed"] += 1
            logger.exception("event dispatch failed: %s", event.event_type)
        event.save(update_fields=["processing_status", "processed_at", "attempts", "last_error"])
    return results
