"""Identity API serializers."""

from rest_framework import serializers

from modules.identity.models import (
    ApprovalRecord,
    BusinessMembership,
    Permission,
    Role,
    User,
    UserRoleAssignment,
)


class UserSerializer(serializers.ModelSerializer):
    display_name = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "phone_number",
            "first_name",
            "last_name",
            "display_name",
            "is_active",
            "is_staff",
            "date_joined",
            "last_login",
        ]
        read_only_fields = ["id", "date_joined", "last_login", "is_staff"]


class UserCreateSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True, min_length=8)
    first_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    last_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    phone_number = serializers.CharField(max_length=40, required=False, allow_blank=True)
    roles = serializers.ListField(child=serializers.CharField(), required=False)


class MembershipSerializer(serializers.ModelSerializer):
    business_name = serializers.CharField(source="business.name", read_only=True)
    roles = serializers.SerializerMethodField()

    class Meta:
        model = BusinessMembership
        fields = ["id", "business", "business_name", "status", "joined_at", "roles"]
        read_only_fields = fields

    def get_roles(self, obj):
        return [
            assignment.role.name
            for assignment in obj.role_assignments.filter(status="active").select_related("role")
        ]


class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ["id", "code", "name", "description", "module"]
        read_only_fields = fields


class RoleSerializer(serializers.ModelSerializer):
    permission_codes = serializers.SerializerMethodField()
    permissions = PermissionSerializer(source="role_permissions", many=True, read_only=True)

    class Meta:
        model = Role
        fields = [
            "id",
            "name",
            "description",
            "is_system_role",
            "status",
            "permission_codes",
            "permissions",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "is_system_role", "created_at", "updated_at"]

    def get_permission_codes(self, obj):
        return sorted(
            obj.role_permissions.select_related("permission").values_list(
                "permission__code", flat=True
            )
        )


class RolePermissionUpdateSerializer(serializers.Serializer):
    permissions = serializers.ListField(child=serializers.CharField(), allow_empty=True)


class RoleAssignmentSerializer(serializers.ModelSerializer):
    role_name = serializers.CharField(source="role.name", read_only=True)

    class Meta:
        model = UserRoleAssignment
        fields = ["id", "role", "role_name", "branch", "department", "status", "assigned_at"]
        read_only_fields = ["id", "assigned_at"]


class ApprovalRecordSerializer(serializers.ModelSerializer):
    requested_by_name = serializers.CharField(source="requested_by.display_name", read_only=True)
    approved_by_name = serializers.CharField(source="approved_by.display_name", read_only=True)

    class Meta:
        model = ApprovalRecord
        fields = [
            "id",
            "action_code",
            "entity_type",
            "entity_id",
            "requested_by",
            "requested_by_name",
            "approved_by",
            "approved_by_name",
            "decision",
            "comments",
            "requested_at",
            "decided_at",
        ]
        read_only_fields = fields


class ApprovalDecisionSerializer(serializers.Serializer):
    decision = serializers.ChoiceField(choices=["approved", "rejected"])
    comments = serializers.CharField(required=False, allow_blank=True)
