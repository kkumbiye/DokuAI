"""
Authentication Backends

Custom authentication backends for Doku.
"""

from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

User = get_user_model()


class EmailBackend(ModelBackend):
    """
    Email-based authentication backend.

    Allows users to authenticate with email instead of username.
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None:
            username = kwargs.get("email")

        if username is None or password is None:
            return None

        # Try to find user by email
        try:
            user = User.objects.get(email__iexact=username)
        except User.DoesNotExist:
            # Run default password hasher to prevent timing attacks
            User().set_password(password)
            return None
        except User.MultipleObjectsReturned:
            # Handle case where email is not unique (shouldn't happen with proper constraints)
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user

        return None