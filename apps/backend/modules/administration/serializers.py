"""Serializers for the administration domain."""

from rest_framework import serializers

from modules.administration.models import Checklist, ChecklistItem, Task


class TaskSerializer(serializers.ModelSerializer):
    assigned_to_name = serializers.CharField(
        source="assigned_to.display_name", read_only=True, default=None
    )
    created_by_name = serializers.CharField(
        source="created_by.display_name", read_only=True, default=None
    )

    class Meta:
        model = Task
        fields = [
            "id",
            "business",
            "title",
            "description",
            "assigned_to",
            "assigned_to_name",
            "created_by",
            "created_by_name",
            "due_date",
            "priority",
            "status",
            "completed_at",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "business",
            "created_by",
            "completed_at",
            "created_at",
            "updated_at",
        ]


class TaskAssignSerializer(serializers.Serializer):
    assigned_to = serializers.UUIDField()

    def validate_assigned_to(self, value):
        from modules.identity.models import User

        if not User.objects.filter(pk=value, is_active=True).exists():
            raise serializers.ValidationError("The selected user does not exist.")
        return value


class ChecklistItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChecklistItem
        fields = [
            "id",
            "checklist",
            "title",
            "position",
            "is_required",
            "is_completed",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "checklist", "created_at", "updated_at"]


class ChecklistItemInputSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=200)
    position = serializers.IntegerField(required=False, min_value=0, default=0)
    is_required = serializers.BooleanField(required=False, default=True)


class ChecklistSerializer(serializers.ModelSerializer):
    items = ChecklistItemSerializer(many=True, read_only=True)
    item_count = serializers.SerializerMethodField()
    created_by_name = serializers.CharField(
        source="created_by.display_name", read_only=True, default=None
    )

    class Meta:
        model = Checklist
        fields = [
            "id",
            "business",
            "name",
            "description",
            "created_by",
            "created_by_name",
            "status",
            "items",
            "item_count",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "business", "created_by", "created_at", "updated_at"]

    def get_item_count(self, obj) -> int:
        return len(obj.items.all()) if obj.pk else 0


class ChecklistCreateSerializer(ChecklistSerializer):
    items = ChecklistItemInputSerializer(many=True, required=False, write_only=True)

    class Meta(ChecklistSerializer.Meta):
        fields = ChecklistSerializer.Meta.fields
