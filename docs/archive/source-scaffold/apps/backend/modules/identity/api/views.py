"""
Identity Views

Views for identity models.
"""

from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from ..models import User, UserSession, APIKey
from .serializers import (
    UserSerializer,
    UserCreateSerializer,
    UserUpdateSerializer,
    UserSessionSerializer,
    APIKeySerializer,
)


class UserViewSet(viewsets.ModelViewSet):
    """
    User viewset.

    Provides CRUD operations for users.
    """
    queryset = User.objects.select_related("business", "branch").all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["is_active", "is_staff", "business", "branch"]
    search_fields = ["email", "first_name", "last_name", "phone"]
    ordering_fields = ["email", "first_name", "last_name", "date_joined", "last_login"]
    ordering = ["-date_joined"]

    def get_serializer_class(self):
        if self.action == "create":
            return UserCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return UserUpdateSerializer
        return UserSerializer

    def get_queryset(self):
        # Users can only see users in their business
        user = self.request.user
        if user.is_staff:
            return self.queryset
        if user.business:
            return self.queryset.filter(business=user.business)
        return User.objects.none()

    @action(detail=False, methods=["get"])
    def me(self, request):
        """Get current user profile."""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)

    @action(detail=False, methods=["put", "patch"])
    def update_me(self, request):
        """Update current user profile."""
        serializer = UserUpdateSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(UserSerializer(request.user).data)

    @action(detail=True, methods=["post"])
    def deactivate(self, request, pk=None):
        """Deactivate a user."""
        user = self.get_object()
        user.is_active = False
        user.save()
        return Response({"detail": "User deactivated"})

    @action(detail=True, methods=["post"])
    def activate(self, request, pk=None):
        """Activate a user."""
        user = self.get_object()
        user.is_active = True
        user.save()
        return Response({"detail": "User activated"})


class UserSessionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    User session viewset.

    Read-only access to user sessions.
    """
    queryset = UserSession.objects.select_related("user").all()
    serializer_class = UserSessionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ["user", "expired_at"]
    ordering_fields = ["created_at", "last_activity"]
    ordering = ["-last_activity"]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return self.queryset
        return self.queryset.filter(user=user)


class APIKeyViewSet(viewsets.ModelViewSet):
    """
    API key viewset.

    Manage API keys for programmatic access.
    """
    queryset = APIKey.objects.select_related("user", "business").all()
    serializer_class = APIKeySerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["is_active", "business"]
    search_fields = ["name"]
    ordering_fields = ["name", "created_at", "last_used"]
    ordering = ["-created_at"]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return self.queryset
        if user.business:
            return self.queryset.filter(business=user.business)
        return APIKey.objects.none()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, business=self.request.user.business)

    @action(detail=True, methods=["post"])
    def revoke(self, request, pk=None):
        """Revoke an API key."""
        api_key = self.get_object()
        api_key.is_active = False
        api_key.save()
        return Response({"detail": "API key revoked"})

    @action(detail=True, methods=["post"])
    def regenerate(self, request, pk=None):
        """Regenerate an API key."""
        api_key = self.get_object()
        import secrets
        import hashlib

        full_key = f"doku_{secrets.token_urlsafe(32)}"
        api_key.key_prefix = full_key[:8]
        api_key.key_hash = hashlib.sha256(full_key.encode()).hexdigest()
        api_key.save()

        # Return new key
        api_key.full_key = full_key
        serializer = self.get_serializer(api_key)
        return Response(serializer.data)