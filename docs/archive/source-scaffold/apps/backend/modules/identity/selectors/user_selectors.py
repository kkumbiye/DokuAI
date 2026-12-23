"""
User Selectors

Query logic for User model.
"""

from typing import Optional, List
from django.db.models import QuerySet, Q
from django.contrib.auth import get_user_model

User = get_user_model()


def user_get_by_id(user_id: int) -> Optional[User]:
    """Get user by ID."""
    try:
        return User.objects.select_related("business", "branch").get(pk=user_id)
    except User.DoesNotExist:
        return None


def user_get_by_email(email: str) -> Optional[User]:
    """Get user by email (case-insensitive)."""
    try:
        return User.objects.select_related("business", "branch").get(email__iexact=email)
    except User.DoesNotExist:
        return None


def user_list(
    *,
    business=None,
    branch=None,
    is_active: bool = None,
    is_staff: bool = None,
    search: str = None,
    ordering: str = "-date_joined",
) -> QuerySet:
    """
    List users with filters.

    Args:
        business: Filter by business
        branch: Filter by branch
        is_active: Filter by active status
        is_staff: Filter by staff status
        search: Search in email, first_name, last_name, phone
        ordering: Ordering field(s)

    Returns:
        QuerySet of users
    """
    queryset = User.objects.select_related("business", "branch")

    if business:
        queryset = queryset.filter(business=business)

    if branch:
        queryset = queryset.filter(branch=branch)

    if is_active is not None:
        queryset = queryset.filter(is_active=is_active)

    if is_staff is not None:
        queryset = queryset.filter(is_staff=is_staff)

    if search:
        queryset = queryset.filter(
            Q(email__icontains=search) |
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(phone__icontains=search)
        )

    if ordering:
        queryset = queryset.order_by(ordering)

    return queryset


def user_count(business=None) -> int:
    """Count users for a business."""
    queryset = User.objects.all()
    if business:
        queryset = queryset.filter(business=business)
    return queryset.count()


def user_get_active_count(business) -> int:
    """Count active users for a business."""
    return User.objects.filter(business=business, is_active=True).count()