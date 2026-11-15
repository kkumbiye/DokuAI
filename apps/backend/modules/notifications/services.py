"""Notification services. Notifications are created here, never in views."""

from django.db import transaction
from django.utils import timezone

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from modules.notifications.models import Notification


def _business_id(business):
    return getattr(business, "id", business)


def _validate_type(notification_type: str) -> str:
    allowed = {choice for choice, _ in Notification.Type.choices}
    if notification_type not in allowed:
        raise DokuAPIError(
            "Invalid notification type.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"notification_type": notification_type, "allowed": sorted(allowed)},
        )
    return notification_type


def _validate_priority(priority: str) -> str:
    allowed = {choice for choice, _ in Notification.Priority.choices}
    if priority not in allowed:
        raise DokuAPIError(
            "Invalid notification priority.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"priority": priority, "allowed": sorted(allowed)},
        )
    return priority


@transaction.atomic
def notify(
    *,
    business,
    title,
    message,
    notification_type="system",
    recipient=None,
    source_type="",
    source_id=None,
    priority="normal",
) -> Notification:
    """Create a notification for one user, or for the whole business."""
    title = (title or "").strip()
    if not title:
        raise DokuAPIError(
            "A notification title is required.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    _validate_type(notification_type)
    _validate_priority(priority)
    return Notification.objects.create(
        business_id=_business_id(business),
        recipient_user=recipient,
        notification_type=notification_type,
        title=title,
        message=message or "",
        source_type=source_type or "",
        source_id=source_id,
        priority=priority,
    )


def notify_low_stock(business, product, available, recipient=None) -> Notification:
    """Tell the business that a product has fallen below its reorder level."""
    name = getattr(product, "name", None) or str(product)
    return notify(
        business=business,
        title=f"Low stock: {name}",
        message=f"{name} has only {available} available.",
        notification_type=Notification.Type.LOW_STOCK,
        recipient=recipient,
        source_type="product",
        source_id=getattr(product, "id", None),
        priority=Notification.Priority.HIGH,
    )


@transaction.atomic
def mark_read(notification) -> Notification:
    if not notification.is_read:
        notification.is_read = True
        notification.read_at = timezone.now()
        notification.save(update_fields=["is_read", "read_at", "updated_at"])
    return notification


@transaction.atomic
def mark_all_read(business, user) -> int:
    """Mark every unread notification visible to the user as read."""
    from modules.notifications import selectors

    now = timezone.now()
    return selectors.notifications_for_user(
        _business_id(business), user, is_read=False
    ).update(is_read=True, read_at=now, updated_at=now)
