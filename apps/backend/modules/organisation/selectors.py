"""Read-side queries for the organisation domain."""

from modules.organisation.models import Branch, Business, Department


def businesses_for_user(user):
    """Businesses the user may access, via an active membership."""
    return Business.objects.filter(
        memberships__user=user, memberships__status="active"
    ).distinct()


def get_business(business_id):
    return Business.objects.filter(pk=business_id).first()


def list_branches(business_id, include_inactive=False):
    queryset = Branch.objects.filter(business_id=business_id)
    if not include_inactive:
        queryset = queryset.filter(status="active")
    return queryset.order_by("branch_code")


def primary_branch(business_id):
    return (
        Branch.objects.filter(business_id=business_id, status="active")
        .order_by("-is_primary", "branch_code")
        .first()
    )


def branch_belongs_to(business_id, branch_id) -> bool:
    return Branch.objects.filter(pk=branch_id, business_id=business_id).exists()


def list_departments(business_id):
    return Department.objects.filter(business_id=business_id).order_by("name")
