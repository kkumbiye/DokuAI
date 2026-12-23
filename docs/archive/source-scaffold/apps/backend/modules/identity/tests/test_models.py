"""
Identity Model Tests

Tests for identity models.
"""

import pytest
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError

from doku_backend.modules.identity.models import User, UserSession, APIKey

User = get_user_model()


@pytest.mark.django_db
class TestUserModel:
    """Tests for User model."""

    def test_create_user(self):
        """Test user creation."""
        user = User.objects.create_user(
            email="test@example.com",
            password="testpass123",
            first_name="Test",
            last_name="User",
        )
        assert user.email == "test@example.com"
        assert user.first_name == "Test"
        assert user.last_name == "User"
        assert user.check_password("testpass123")
        assert user.is_active is True
        assert user.is_staff is False

    def test_create_user_email_lowercase(self):
        """Test email is stored lowercase."""
        user = User.objects.create_user(
            email="TEST@EXAMPLE.COM",
            password="testpass123",
            first_name="Test",
            last_name="User",
        )
        assert user.email == "test@example.com"

    def test_user_unique_email(self):
        """Test email uniqueness."""
        User.objects.create_user(
            email="test@example.com",
            password="testpass123",
            first_name="Test",
            last_name="User",
        )
        with pytest.raises(IntegrityError):
            User.objects.create_user(
                email="test@example.com",
                password="testpass123",
                first_name="Test2",
                last_name="User2",
            )

    def test_full_name_property(self):
        """Test full_name property."""
        user = User.objects.create_user(
            email="test@example.com",
            password="testpass123",
            first_name="John",
            last_name="Doe",
        )
        assert user.full_name == "John Doe"

    def test_full_name_partial(self):
        """Test full_name with only first name."""
        user = User.objects.create_user(
            email="test@example.com",
            password="testpass123",
            first_name="John",
            last_name="",
        )
        assert user.full_name == "John"


@pytest.mark.django_db
class TestUserSessionModel:
    """Tests for UserSession model."""

    def test_create_session(self, user):
        """Test session creation."""
        session = UserSession.objects.create(
            user=user,
            session_key="abc123",
            ip_address="127.0.0.1",
            user_agent="Test Agent",
        )
        assert session.user == user
        assert session.session_key == "abc123"
        assert session.ip_address == "127.0.0.1"
        assert session.expired_at is None

    def test_session_unique_key(self, user):
        """Test session key uniqueness."""
        UserSession.objects.create(
            user=user,
            session_key="abc123",
            ip_address="127.0.0.1",
            user_agent="Test Agent",
        )
        with pytest.raises(IntegrityError):
            UserSession.objects.create(
                user=user,
                session_key="abc123",
                ip_address="127.0.0.1",
                user_agent="Test Agent",
            )


@pytest.mark.django_db
class TestAPIKeyModel:
    """Tests for APIKey model."""

    def test_create_api_key(self, user, business):
        """Test API key creation."""
        import hashlib
        full_key = "doku_testkey123"
        key_prefix = full_key[:8]
        key_hash = hashlib.sha256(full_key.encode()).hexdigest()

        api_key = APIKey.objects.create(
            name="Test Key",
            key_prefix=key_prefix,
            key_hash=key_hash,
            user=user,
            business=business,
        )
        assert api_key.name == "Test Key"
        assert api_key.key_prefix == key_prefix
        assert api_key.key_hash == key_hash
        assert api_key.is_active is True
        assert api_key.scopes == []

    def test_api_key_str(self, user, business):
        """Test API key string representation."""
        import hashlib
        full_key = "doku_testkey123"
        key_prefix = full_key[:8]
        key_hash = hashlib.sha256(full_key.encode()).hexdigest()

        api_key = APIKey.objects.create(
            name="Test Key",
            key_prefix=key_prefix,
            key_hash=key_hash,
            user=user,
            business=business,
        )
        assert str(api_key) == "Test Key (doku_test...)"