"""Audit API serializers."""

from rest_framework import serializers

from modules.audit.models import AuditEvent


class AuditEventSerializer(serializers.ModelSerializer):
    actor_name = serializers.CharField(
        source="actor.display_name", read_only=True, default=None
    )

    class Meta:
        model = AuditEvent
        fields = [
            "id",
            "business",
            "actor_type",
            "actor_id",
            "actor",
            "actor_name",
            "action_code",
            "entity_type",
            "entity_id",
            "outcome",
            "event_timestamp",
            "correlation_id",
            "metadata",
            "created_at",
        ]
        read_only_fields = fields


class AuditEventFilterSerializer(serializers.Serializer):
    action_code = serializers.CharField(required=False, allow_blank=True)
    entity_type = serializers.CharField(required=False, allow_blank=True)
    entity_id = serializers.UUIDField(required=False, allow_null=True)
    actor_type = serializers.ChoiceField(
        choices=AuditEvent.ActorType.choices, required=False, allow_blank=True
    )
    outcome = serializers.ChoiceField(
        choices=AuditEvent.Outcome.choices, required=False, allow_blank=True
    )
    start_date = serializers.DateField(required=False, allow_null=True)
    end_date = serializers.DateField(required=False, allow_null=True)
