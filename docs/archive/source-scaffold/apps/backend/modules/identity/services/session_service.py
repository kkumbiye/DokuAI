"""
Session Service

Business logic for user session management.
"""

from typing import Optional, List
from django.utils import timezone
from django.db import transaction

from ..models import UserSession


class SessionService:
    """
    User session management service.
    """

    @staticmethod
    def create_session(user, session_key: str, ip_address: str, user_agent: str) -> UserSession:
        """Create a new user session."""
        session = UserSession.objects.create(
            user=user,
            session_key=session_key,
            ip_address=ip_address,
            user_agent=user_agent,
        )
        return session

    @staticmethod
    def get_session(session_key: str) -> Optional[UserSession]:
        """Get session by key."""
        try:
            return UserSession.objects.select_related("user").get(session_key=session_key)
        except UserSession.DoesNotExist:
            return None

    @staticmethod
    def update_activity(session_key: str) -> bool:
        """Update session last activity."""
        updated = UserSession.objects.filter(
            session_key=session_key,
            expired_at__isnull=True,
        ).update(last_activity=timezone.now())
        return updated > 0

    @staticmethod
    def expire_session(session_key: str) -> bool:
        """Expire a session."""
        updated = UserSession.objects.filter(
            session_key=session_key,
            expired_at__isnull=True,
        ).update(expired_at=timezone.now())
        return updated > 0

    @staticmethod
    def expire_all_user_sessions(user_id: int, except_session: str = None) -> int:
        """Expire all sessions for a user."""
        queryset = UserSession.objects.filter(
            user_id=user_id,
            expired_at__isnull=True,
        )
        if except_session:
            queryset = queryset.exclude(session_key=except_session)
        return queryset.update(expired_at=timezone.now())

    @staticmethod
    def cleanup_expired_sessions(days: int = 30) -> int:
        """Clean up old expired sessions."""
        cutoff = timezone.now() - timezone.timedelta(days=days)
        deleted, _ = UserSession.objects.filter(
            expired_at__lt=cutoff
        ).delete()
        return deleted

    @staticmethod
    def get_active_sessions(user_id: int) -> List[UserSession]:
        """Get active sessions for a user."""
        return list(UserSession.objects.filter(
            user_id=user_id,
            expired_at__isnull=True,
        ).order_by("-last_activity"))