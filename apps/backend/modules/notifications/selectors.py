"""Read-side queries for notifications."""

from django.db.models import Q

from modules.notifications.models import Notification


def notifications_for_user(business_id, user, *, is_read=None):
    """Notifications addressed to the user plus business-wide ones."""
    queryset = Notification.objects.filter(business_id=business_id).filter(
        Q(recipient_user_id=getattr(user, "id", user)) | Q(recipient_user__isnull=True)
    )
    if is_read is not None:
        queryset = queryset.filter(is_read=is_read)
    return queryset.order_by("-created_at")


def unread_count(business_id, user) -> int:
    return notifications_for_user(business_id, user, is_read=False).count()


def get_notification(business_id, notification_id):
    return Notification.objects.filter(
        business_id=business_id, pk=notification_id
    ).first()
