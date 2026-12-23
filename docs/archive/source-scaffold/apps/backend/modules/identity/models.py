"""
Identity Models

User model and related identity models.
"""

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils import timezone


class User(AbstractUser):
    """
    Custom User model.

    Uses email as the unique identifier instead of username.
    """

    # Remove username field - we use email
    username = None

    email = models.EmailField(_("email address"), unique=True)
    first_name = models.CharField(_("first name"), max_length=150)
    last_name = models.CharField(_("last name"), max_length=150)

    # Business context (set via authentication)
    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="users",
        verbose_name=_("business"),
    )
    branch = models.ForeignKey(
        "organisation.Branch",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="users",
        verbose_name=_("branch"),
    )

    # Profile
    phone = models.CharField(_("phone"), max_length=50, blank=True)
    avatar = models.ImageField(_("avatar"), upload_to="avatars/", null=True, blank=True)
    timezone = models.CharField(_("timezone"), max_length=50, default="UTC")
    language = models.CharField(_("language"), max_length=10, default="en")

    # Status
    is_active = models.BooleanField(_("active"), default=True)
    is_staff = models.BooleanField(_("staff status"), default=False)
    last_login_ip = models.GenericIPAddressField(_("last login IP"), null=True, blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]

    class Meta:
        verbose_name = _("user")
        verbose_name_plural = _("users")
        ordering = ["-date_joined"]
        indexes = [
            models.Index(fields=["email"]),
            models.Index(fields=["business", "is_active"]),
        ]

    def __str__(self):
        return self.email

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def get_full_name(self):
        return self.full_name

    def get_short_name(self):
        return self.first_name


class UserSession(models.Model):
    """
    User session tracking.
    """

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="sessions",
    )
    session_key = models.CharField(max_length=40, unique=True)
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    last_activity = models.DateTimeField(auto_now=True)
    expired_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = _("user session")
        verbose_name_plural = _("user sessions")
        ordering = ["-last_activity"]
        indexes = [
            models.Index(fields=["user", "expired_at"]),
            models.Index(fields=["session_key"]),
        ]

    def __str__(self):
        return f"{self.user.email} - {self.session_key[:8]}"


class APIKey(models.Model):
    """
    API keys for programmatic access.
    """

    name = models.CharField(max_length=100)
    key_prefix = models.CharField(max_length=8)  # First 8 chars for identification
    key_hash = models.CharField(max_length=128)  # Hashed full key
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="api_keys",
    )
    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.CASCADE,
        related_name="api_keys",
    )
    scopes = models.JSONField(default=list)  # List of permission scopes
    is_active = models.BooleanField(default=True)
    last_used = models.DateTimeField(null=True, blank=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("API key")
        verbose_name_plural = _("API keys")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["key_prefix"]),
            models.Index(fields=["user", "is_active"]),
        ]

    def __str__(self):
        return f"{self.name} ({self.key_prefix}...)"