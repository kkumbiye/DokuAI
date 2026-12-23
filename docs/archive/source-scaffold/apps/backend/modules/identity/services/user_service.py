"""
User Service

Business logic for user management.
"""

from typing import Optional, List
from django.db import transaction
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.utils import timezone

from ..models import User

User = get_user_model()


class UserService:
    """
    User management service.
    """

    @staticmethod
    def create_user(
        email: str,
        password: str,
        first_name: str,
        last_name: str,
        business,
        branch,
        phone: str = "",
        timezone: str = "UTC",
        language: str = "en",
    ) -> User:
        """
        Create a new user.

        Args:
            email: User email
            password: User password
            first_name: First name
            last_name: Last name
            business: Business instance
            branch: Branch instance
            phone: Phone number
            timezone: User timezone
            language: User language

        Returns:
            Created User instance
        """
        email = email.lower().strip()

        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("A user with this email already exists")

        with transaction.atomic():
            user = User.objects.create_user(
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                phone=phone,
                timezone=timezone,
                language=language,
                business=business,
                branch=branch,
            )

        return user

    @staticmethod
    def update_user(user: User, **kwargs) -> User:
        """
        Update user profile.

        Args:
            user: User instance
            **kwargs: Fields to update

        Returns:
            Updated User instance
        """
        allowed_fields = ["first_name", "last_name", "phone", "avatar", "timezone", "language"]
        for field, value in kwargs.items():
            if field in allowed_fields:
                setattr(user, field, value)

        user.save(update_fields=list(kwargs.keys()))
        return user

    @staticmethod
    def change_password(user: User, current_password: str, new_password: str) -> bool:
        """
        Change user password.

        Args:
            user: User instance
            current_password: Current password
            new_password: New password

        Returns:
            True if successful
        """
        if not user.check_password(current_password):
            raise ValidationError("Current password is incorrect")

        user.set_password(new_password)
        user.save(update_fields=["password"])
        return True

    @staticmethod
    def deactivate_user(user: User) -> User:
        """Deactivate a user."""
        user.is_active = False
        user.save(update_fields=["is_active"])
        return user

    @staticmethod
    def activate_user(user: User) -> User:
        """Activate a user."""
        user.is_active = True
        user.save(update_fields=["is_active"])
        return user

    @staticmethod
    def get_users_for_business(business, include_inactive: bool = False) -> List[User]:
        """Get all users for a business."""
        queryset = User.objects.filter(business=business)
        if not include_inactive:
            queryset = queryset.filter(is_active=True)
        return list(queryset.select_related("branch"))

    @staticmethod
    def get_user_by_email(email: str) -> Optional[User]:
        """Get user by email (case-insensitive)."""
        try:
            return User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            return None

    @staticmethod
    def record_login(user: User, ip_address: str = None) -> User:
        """Record user login."""
        user.last_login = timezone.now()
        if ip_address:
            user.last_login_ip = ip_address
        user.save(update_fields=["last_login", "last_login_ip"])
        return User