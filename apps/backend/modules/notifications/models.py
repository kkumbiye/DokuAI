"""Notification domain: user-facing signals, not authoritative records."""

from django.db import models

from doku_platform.database.models import BusinessScopedModel


class Notification(BusinessScopedModel):
    """A signal for one user, or for everyone in the business when unaddressed."""

    class Type(models.TextChoices):
        SYSTEM = "system", "System"
        TASK = "task", "Task"
        APPROVAL = "approval", "Approval"
        LOW_STOCK = "low_stock", "Low stock"
        SALE = "sale", "Sale"
        PRINTING = "printing", "Printing"

    class Priority(models.TextChoices):
        LOW = "low", "Low"
        NORMAL = "normal", "Normal"
        HIGH = "high", "High"

    recipient_user = models.ForeignKey(
        "identity.User",
        on_delete=models.CASCADE,
        related_name="notifications",
        null=True,
        blank=True,
    )
    notification_type = models.CharField(
        max_length=32, choices=Type.choices, default=Type.SYSTEM, db_index=True
    )
    title = models.CharField(max_length=200)
    message = models.TextField(blank=True)
    source_type = models.CharField(max_length=64, blank=True)
    source_id = models.UUIDField(null=True, blank=True)
    priority = models.CharField(
        max_length=16, choices=Priority.choices, default=Priority.NORMAL
    )
    is_read = models.BooleanField(default=False)
    read_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "notifications"
        ordering = ["-created_at"]
        indexes = [
            models.Index(
                fields=["business", "recipient_user", "is_read"],
                name="notif_recipient_read_idx",
            )
        ]

    def __str__(self) -> str:
        return self.title
