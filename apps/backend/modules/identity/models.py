import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models

from doku_platform.database.models import StatusModel, TimeStampedModel, UUIDModel


class User(AbstractUser):
    """Doku user. Custom from day one so the identifier is stable (UUID)."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    phone_number = models.CharField(max_length=40, blank=True)
    email = models.EmailField(unique=True)

    class Meta:
        db_table = "users"

    @property
    def display_name(self) -> str:
        full = f"{self.first_name} {self.last_name}".strip()
        return full or self.username


class BusinessMembership(TimeStampedModel, StatusModel):
    """Associates a user with a business. Required for any business access."""

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="memberships"
    )
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name="memberships")
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "business_memberships"
        constraints = [
            models.UniqueConstraint(
                fields=["business", "user"], name="unique_membership_per_business"
            )
        ]

    def __str__(self):
        return f"{self.user} @ {self.business}"


class Permission(UUIDModel):
    """Atomic permission, addressed by a ``module.action`` code."""

    code = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    module = models.CharField(max_length=40, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "permissions"
        ordering = ["module", "code"]

    def __str__(self):
        return self.code


class Role(TimeStampedModel, StatusModel):
    """A role. ``business`` null means a system role shared by all businesses."""

    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.CASCADE,
        related_name="roles",
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_system_role = models.BooleanField(default=False)

    class Meta:
        db_table = "roles"
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "name"], name="unique_role_name_per_business"
            )
        ]

    def __str__(self):
        return self.name


class RolePermission(UUIDModel):
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="role_permissions")
    permission = models.ForeignKey(
        Permission, on_delete=models.CASCADE, related_name="role_permissions"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "role_permissions"
        constraints = [
            models.UniqueConstraint(
                fields=["role", "permission"], name="unique_permission_per_role"
            )
        ]


class UserRoleAssignment(UUIDModel):
    """Assignment of a role to a membership, optionally limited to a branch."""

    business_membership = models.ForeignKey(
        BusinessMembership, on_delete=models.CASCADE, related_name="role_assignments"
    )
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name="assignments")
    branch = models.ForeignKey(
        "organisation.Branch",
        on_delete=models.PROTECT,
        related_name="role_assignments",
        null=True,
        blank=True,
    )
    department = models.ForeignKey(
        "organisation.Department",
        on_delete=models.PROTECT,
        related_name="role_assignments",
        null=True,
        blank=True,
    )
    assigned_by = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name="role_assignments_made"
    )
    assigned_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=32, default="active", db_index=True)

    class Meta:
        db_table = "user_role_assignments"


class ApprovalRule(TimeStampedModel):
    """Threshold rule deciding whether an action needs approval."""

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.CASCADE, related_name="approval_rules"
    )
    action_code = models.CharField(max_length=100, db_index=True)
    minimum_amount = models.DecimalField(max_digits=18, decimal_places=2, null=True, blank=True)
    maximum_amount = models.DecimalField(max_digits=18, decimal_places=2, null=True, blank=True)
    required_permission = models.CharField(max_length=100)
    required_approvals = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=32, default="active")

    class Meta:
        db_table = "approval_rules"
        ordering = ["action_code"]


class ApprovalRecord(UUIDModel):
    """An approval request and its decision. Auditable, never overwritten."""

    DECISION_PENDING = "pending"
    DECISION_APPROVED = "approved"
    DECISION_REJECTED = "rejected"

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.CASCADE, related_name="approval_records"
    )
    action_code = models.CharField(max_length=100, db_index=True)
    entity_type = models.CharField(max_length=64)
    entity_id = models.UUIDField(db_index=True)
    requested_by = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name="approvals_requested"
    )
    approved_by = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name="approvals_decided", null=True, blank=True
    )
    decision = models.CharField(max_length=20, default=DECISION_PENDING, db_index=True)
    comments = models.TextField(blank=True)
    requested_at = models.DateTimeField(auto_now_add=True)
    decided_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "approval_records"
        ordering = ["-requested_at"]
