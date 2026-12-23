"""
Identity Service Tests

Tests for identity services.
"""

import pytest
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

from doku_backend.modules.identity.services import UserService, SessionService, APIKeyService
from doku_backend.modules.identity.models import UserSession, APIKey

User = get_user_model()


@pytest.mark.django_db
class TestUserService:
    """Tests for UserService."""

    def test_create_user(self, business, branch):
        """Test create user."""
        user = UserService.create_user(
            email="test@example.com",
            password="testpass123",
            first_name="Test",
            last_name="User",
            business=business,
            branch=branch,
        )
        assert user.email == "test@example.com"
        assert user.first_name == "Test"
        assert user.last_name == "User"
        assert user.business == business
        assert user.branch == branch

    def test_create_user_duplicate_email(self, business, branch, user):
        """Test create user with duplicate email."""
        with pytest.raises(ValidationError):
            UserService.create_user(
                email=user.email,
                password="testpass123",
                first_name="Test",
                last_name="User",
                business=business,
                branch=branch,
            )

    def test_update_user(self, user):
        """Test update user."""
        updated = UserService.update_user(user, first_name="Updated", phone="123456")
        assert updated.first_name == "Updated"
        assert updated.phone == "123456"

    def test_change_password(self, user):
        """Test change password."""
        result = UserService.change_password(user, "testpass123", "newpass123")
        assert result is True
        assert user.check_password("newpass123")

    def test_change_password_wrong_current(self, user):
        """Test change password with wrong current password."""
        with pytest.raises(ValidationError):
            UserService.change_password(user, "wrongpass", "newpass123")

    def test_deactivate_activate_user(self, user):
        """Test deactivate and activate user."""
        UserService.deactivate_user(user)
        user.refresh_from_db()
        assert user.is_active is False

        UserService.activate_user(user)
        user.refresh_from_db()
        assert user.is_active is True


@pytest.mark.django_db
class TestSessionService:
    """Tests for SessionService."""

    def test_create_session(self, user):
        """Test create session."""
        session = SessionService.create_session(
            user=user,
            session_key="abc123",
            ip_address="127.0.0.1",
            user_agent="Test Agent",
        )
        assert session.user == user
        assert session.session_key == "abc123"

    def test_get_session(self, user):
        """Test get session."""
        SessionService.create_session(
            user=user,
            session_key="abc123",
            ip_address="127.0.0.1",
            user_agent="Test Agent",
        )
        session = SessionService.get_session("abc123")
        assert session is not None
        assert session.user == user

    def test_expire_session(self, user):
        """Test expire session."""
        SessionService.create_session(
            user=user,
            session_key="abc123",
            ip_address="127.0.0.1",
            user_agent="Test Agent",
        )
        result = SessionService.expire_session("abc123")
        assert result is True

        session = SessionService.get_session("abc123")
        assert session is None  # Expired sessions not returned by get_session

    def test_expire_all_user_sessions(self, user):
        """Test expire all user sessions."""
        SessionService.create_session(user, "key1", "127.0.0.1", "Agent")
        SessionService.create_session(user, "key2", "127.0.0.1", "Agent")
        SessionService.create_session(user, "key3", "127.0.0.1", "Agent")

        count = SessionService.expire_all_user_sessions(user.id, except_session="key2")
        assert count == 2  # key1 and key3 expired

        active = SessionService.get_active_sessions(user.id)
        assert len(active) == 1
        assert active[0].session_key == "key2"


@pytest.mark.django_db
class TestAPIKeyService:
    """Tests for APIKeyService."""

    def test_generate_key(self):
        """Test generate key."""
        full_key, key_prefix, key_hash = APIKeyService.generate_key()
        assert full_key.startswith("doku_")
        assert len(key_prefix) == 8
        assert len(key_hash) == 64  # SHA256 hex

    def test_create_key(self, user, business):
        """Test create API key."""
        api_key = APIKeyService.create_key(
            name="Test Key",
            user=user,
            business=business,
            scopes=["read", "write"],
        )
        assert api_key.name == "Test Key"
        assert api_key.scopes == ["read", "write"]
        assert hasattr(api_key, "full_key")
        assert api_key.full_key.startswith("doku_")

    def test_verify_key(self, user, business):
        """Test verify API key."""
        api_key = APIKeyService.create_key(
            name="Test Key",
            user=user,
            business=business,
        )
        full_key = api_key.full_key

        verified = APIKeyService.verify_key(full_key)
        assert verified is not None
        assert verified.id == api_key.id

    def test_verify_invalid_key(self):
        """Test verify invalid key."""
        verified = APIKeyService.verify_key("doku_invalidkey")
        assert verified is None

    def test_revoke_key(self, user, business):
        """Test revoke API key."""
        api_key = APIKeyService.create_key(
            name="Test Key",
            user=user,
            business=business,
        )
        revoked = APIKeyService.revoke_key(api_key)
        assert revoked.is_active is False

        # Verify revoked key doesn't work
        verified = APIKeyService.verify_key(api_key.full_key)
        assert verified is None

    def test_regenerate_key(self, user, business):
        """Test regenerate API key."""
        api_key = APIKeyService.create_key(
            name="Test Key",
            user=user,
            business=business,
        )
        old_key = api_key.full_key

        regenerated, new_key = APIKeyService.regenerate_key(api_key)
        assert regenerated.id == api_key.id
        assert new_key != old_key
        assert new_key.startswith("doku_")

        # Old key should not work
        assert APIKeyService.verify_key(old_key) is None
        # New key should work
        assert APIKeyService.verify_key(new_key) is not None