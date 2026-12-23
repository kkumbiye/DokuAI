"""
JWT Authentication

JWT-based authentication for REST API.
"""

from rest_framework_simplejwt.authentication import JWTAuthentication as BaseJWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError
from rest_framework import exceptions
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _

User = get_user_model()


class JWTAuthentication(BaseJWTAuthentication):
    """
    Custom JWT authentication.

    Extends SimpleJWT to add custom token validation and user lookup.
    """

    def get_user(self, validated_token):
        """
        Get user from validated token.

        Args:
            validated_token: Validated token payload

        Returns:
            User instance
        """
        try:
            user_id = validated_token[self.user_id_claim]
        except KeyError:
            raise InvalidToken(_("Token contained no recognizable user identification"))

        try:
            user = User.objects.select_related("business", "branch").get(pk=user_id)
        except User.DoesNotExist:
            raise exceptions.AuthenticationFailed(_("User not found"), code="user_not_found")

        if not self.user_can_authenticate(user):
            raise exceptions.AuthenticationFailed(
                _("User account is disabled"), code="user_disabled"
            )

        # Attach business context
        user.auth_business = user.business
        user.auth_branch = user.branch

        return user

    def authenticate(self, request):
        """
        Authenticate request using JWT.

        Args:
            request: HTTP request

        Returns:
            Tuple of (user, validated_token) or None
        """
        header = self.get_header(request)
        if header is None:
            return None

        raw_token = self.get_raw_token(header)
        if raw_token is None:
            return None

        validated_token = self.get_validated_token(raw_token)
        user = self.get_user(validated_token)

        # Store token for potential refresh
        request.auth_token = raw_token
        request.validated_token = validated_token

        return (user, validated_token)