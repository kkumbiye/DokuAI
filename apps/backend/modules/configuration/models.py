"""Configuration domain: business settings, preferences, integrations."""

from django.db import models

from doku_platform.database.models import (
    BusinessScopedModel,
    TimeStampedModel,
)


class BusinessSetting(TimeStampedModel):
    """One business-scoped setting addressed by a dotted key."""

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="settings"
    )
    setting_key = models.CharField(max_length=100)
    setting_value = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "business_settings"
        ordering = ["setting_key"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "setting_key"],
                name="unique_setting_per_business",
            )
        ]

    def __str__(self) -> str:
        return self.setting_key


class UserPreference(TimeStampedModel):
    """One personal preference, one row per key per user."""

    user = models.ForeignKey(
        "identity.User", on_delete=models.CASCADE, related_name="preferences"
    )
    preference_key = models.CharField(max_length=100)
    preference_value = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "user_preferences"
        ordering = ["preference_key"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "preference_key"],
                name="unique_preference_per_user",
            )
        ]

    def __str__(self) -> str:
        return self.preference_key


class IntegrationConfiguration(BusinessScopedModel):
    """Connection metadata for an external provider.

    ``configuration`` holds identifiers and non-secret parameters only; the
    secret itself lives in the platform secret store.
    """

    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        INACTIVE = "inactive", "Inactive"
        ERROR = "error", "Error"

    provider_code = models.CharField(max_length=64, db_index=True)
    display_name = models.CharField(max_length=200)
    status = models.CharField(
        max_length=32, choices=Status.choices, default=Status.ACTIVE, db_index=True
    )
    configuration = models.JSONField(default=dict, blank=True)
    last_checked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "integration_configurations"
        ordering = ["provider_code"]

    def __str__(self) -> str:
        return f"{self.provider_code} — {self.display_name}"
