"""Configuration API serializers."""

from rest_framework import serializers

from modules.configuration.models import BusinessSetting, IntegrationConfiguration, UserPreference


class SettingValuesSerializer(serializers.Serializer):
    """The PATCH body is itself a mapping of key to JSON value."""

    def to_internal_value(self, data):
        if not isinstance(data, dict):
            raise serializers.ValidationError(
                "Expected an object of setting keys and values."
            )
        values = {}
        for key, value in data.items():
            if not isinstance(key, str) or not key.strip():
                raise serializers.ValidationError("Setting keys must be non-empty strings.")
            if len(key) > 100:
                raise serializers.ValidationError(
                    "Setting keys must be 100 characters or fewer."
                )
            values[key] = value
        return {"values": values}


class BusinessSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessSetting
        fields = ["id", "setting_key", "setting_value", "updated_at"]
        read_only_fields = fields


class UserPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPreference
        fields = ["id", "preference_key", "preference_value", "updated_at"]
        read_only_fields = fields


class IntegrationConfigurationSerializer(serializers.ModelSerializer):
    class Meta:
        model = IntegrationConfiguration
        fields = [
            "id",
            "provider_code",
            "display_name",
            "status",
            "configuration",
            "last_checked_at",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]
