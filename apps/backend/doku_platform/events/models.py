"""Transactional outbox (ADR-026).

A business change and its event record commit in the same transaction. A
controlled worker dispatches events afterwards; no broker is required in V1.
"""

from django.db import models

from doku_platform.database.models import UUIDModel


class EventStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    PROCESSED = "processed", "Processed"
    FAILED = "failed", "Failed"


class EventOutbox(UUIDModel):
    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="+",
    )
    event_type = models.CharField(max_length=100, db_index=True)
    aggregate_type = models.CharField(max_length=100)
    aggregate_id = models.UUIDField(db_index=True)
    event_payload = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    processing_status = models.CharField(
        max_length=20, choices=EventStatus.choices, default=EventStatus.PENDING, db_index=True
    )
    attempts = models.PositiveIntegerField(default=0)
    last_error = models.TextField(blank=True, default="")
    correlation_id = models.CharField(max_length=64, blank=True, default="")

    class Meta:
        db_table = "event_outbox"
        ordering = ["created_at"]
        indexes = [models.Index(fields=["processing_status", "created_at"])]

    def __str__(self) -> str:
        return f"{self.event_type} ({self.processing_status})"
