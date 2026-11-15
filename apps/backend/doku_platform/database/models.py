"""Reusable model foundations.

Every Doku business record uses a UUID primary key, timezone-aware
timestamps, and (for business-owned records) an explicit business scope.
"""

import uuid

from django.db import models


class UUIDModel(models.Model):
    """UUID primary key for major business entities (ADR-013)."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract = True


class TimeStampedModel(UUIDModel):
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class BusinessScopedModel(TimeStampedModel):
    """A record owned by exactly one business.

    Business isolation is enforced server-side on every query (ADR-029).
    """

    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.PROTECT,
        related_name="+",
        db_index=True,
    )

    class Meta:
        abstract = True


class StatusModel(models.Model):
    """Records are archived/deactivated, never silently deleted."""

    STATUS_ACTIVE = "active"
    STATUS_INACTIVE = "inactive"
    STATUS_ARCHIVED = "archived"

    status = models.CharField(max_length=32, default=STATUS_ACTIVE, db_index=True)

    class Meta:
        abstract = True


class Sequence(UUIDModel):
    """Reference-number allocator, one row per (business, key, year).

    Business references are human readable and independent of UUID primary
    keys (``SALE-2026-000123``). Allocation locks the row so concurrent
    requests cannot receive the same number.
    """

    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.CASCADE,
        related_name="sequences",
    )
    key = models.CharField(max_length=64, help_text="Reference family, e.g. 'sale'.")
    prefix = models.CharField(max_length=16)
    year = models.PositiveIntegerField()
    last_value = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "sequences"
        constraints = [
            models.UniqueConstraint(
                fields=["business", "key", "year"],
                name="unique_sequence_per_business_key_year",
            )
        ]

    def __str__(self) -> str:
        return f"{self.prefix}-{self.year}-{self.last_value:06d}"


class BackgroundTask(UUIDModel):
    """Durable state for long-running work (API spec ``/tasks/``).

    V1 has no broker. Work is claimed from this table by a worker command, so
    task state survives a crash and the desktop can poll it.
    """

    STATUS_PENDING = "pending"
    STATUS_RUNNING = "running"
    STATUS_SUCCEEDED = "succeeded"
    STATUS_FAILED = "failed"
    STATUS_CANCELLED = "cancelled"

    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.CASCADE,
        related_name="background_tasks",
        null=True,
        blank=True,
    )
    task_type = models.CharField(max_length=64)
    task_status = models.CharField(max_length=16, default=STATUS_PENDING, db_index=True)
    payload = models.JSONField(default=dict, blank=True)
    retry_count = models.PositiveIntegerField(default=0)
    max_retries = models.PositiveIntegerField(default=3)
    requested_by = models.ForeignKey(
        "identity.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
    )
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    error_message = models.TextField(blank=True, default="")

    class Meta:
        db_table = "background_tasks"
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["task_status", "created_at"])]

    def __str__(self) -> str:
        return f"{self.task_type} ({self.task_status})"
