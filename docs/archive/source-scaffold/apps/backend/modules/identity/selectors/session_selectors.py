"""
Session Selectors

Query logic for UserSession model.
"""

from typing import Optional, List
from django.db.models import QuerySet
from django.utils import timezone

from ..models import UserSession


def session_get_active(session_key: str) -> Optional[UserSession]:
    """Get active session by key."""
    try:
        return UserSession.objects.select_related("user").get(
            session_key=session_key,
            expired_at__isnull=True,
        )
    except UserSession.DoesNotExist:
        return None


def session_list_for_user(
    user_id: int,
    *,
    active_only: bool = True,
    ordering: str = "-last_activity",
) -> QuerySet:
    """List sessions for a user."""
    queryset = UserSession.objects.filter(user_id=user_id)

    if active_only:
        queryset = queryset.filter(expired_at__isnull=True)

    if ordering:
        queryset = queryset.order_by(ordering)

    return queryset


def session_get_user_active_count(user_id: int) -> int:
    """Get count of active sessions for a user."""
    return UserSession.objects.filter(
        user_id=user_id,
        expired_at__isnull=True,
    ).count()


def session_get_expired_before(date) -> QuerySet:
    """Get sessions expired before a date."""
    return UserSession.objects.filter(expired_at__lt=date)