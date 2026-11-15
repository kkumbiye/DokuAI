from rest_framework import serializers

from doku_platform.database.models import BackgroundTask


class BackgroundTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = BackgroundTask
        fields = [
            "id",
            "task_type",
            "task_status",
            "payload",
            "retry_count",
            "max_retries",
            "created_at",
            "started_at",
            "completed_at",
            "error_message",
        ]
        read_only_fields = fields


class BackgroundTaskCreateSerializer(serializers.Serializer):
    task_type = serializers.CharField(max_length=64)
    payload = serializers.JSONField(required=False, default=dict)
    max_retries = serializers.IntegerField(required=False, min_value=0, max_value=10, default=3)
