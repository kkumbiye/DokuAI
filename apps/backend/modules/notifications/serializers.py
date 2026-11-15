"""Notification API serializers."""

from rest_framework import serializers

from modules.notifications.models import Notification


class NotificationSerializer(serializers.ModelSerializer):
    recipient_name = serializers.CharField(
        source="recipient_user.display_name", read_only=True, default=None
    )

    class Meta:
        model = Notification
        fields = [
            "id",
            "business",
            "recipient_user",
            "recipient_name",
            "notification_type",
            "title",
            "message",
            "source_type",
            "source_id",
            "priority",
            "is_read",
            "read_at",
            "created_at",
        ]
        read_only_fields = fields
