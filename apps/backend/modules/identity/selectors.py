"""Read-side queries for identity and access."""

from modules.identity.models import (
    BusinessMembership,
    Permission,
    Role,
    UserRoleAssignment,
)
from modules.organisation.models import Branch, Business


def active_membership(business_id, user):
    return (
        BusinessMembership.objects.select_related("business")
        .filter(business_id=business_id, user=user, status="active")
        .first()
    )


def memberships_for_user(user):
    return (
        BusinessMembership.objects.select_related("business")
        .filter(user=user, status="active")
        .order_by("business__name")
    )


def effective_permission_codes(membership, branch_id=None) -> set[str]:
    """Union of permissions granted by active role assignments.

    A role assigned to a specific branch only applies while that branch is the
    active context. An assignment without a branch applies business-wide.
    """
    assignments = UserRoleAssignment.objects.filter(
        business_membership=membership, status="active"
    ).select_related("role")

    role_ids = []
    for assignment in assignments:
        if assignment.branch_id and branch_id and assignment.branch_id != branch_id:
            continue
        if assignment.branch_id and not branch_id:
            # Branch-limited role, but no branch chosen: it does not apply.
            continue
        role = assignment.role
        if role.status != "active":
            continue
        if role.business_id is not None and role.business_id != membership.business_id:
            continue
        role_ids.append(role.id)

    if not role_ids:
        return set()
    return set(
        Permission.objects.filter(role_permissions__role_id__in=role_ids).values_list(
            "code", flat=True
        )
    )


def roles_for_business(business_id):
    from django.db.models import Q

    return Role.objects.filter(Q(business_id=business_id) | Q(business__isnull=True)).order_by(
        "-is_system_role", "name"
    )


def users_for_business(business_id):
    from modules.identity.models import User

    return User.objects.filter(
        memberships__business_id=business_id, memberships__status="active"
    ).distinct()


def branch_choices(business_id):
    return Branch.objects.filter(business_id=business_id, status="active").order_by(
        "branch_code"
    )


def list_permissions():
    return Permission.objects.all().order_by("module", "code")


def businesses_for_user(user):
    return Business.objects.filter(memberships__user=user, memberships__status="active").distinct()
