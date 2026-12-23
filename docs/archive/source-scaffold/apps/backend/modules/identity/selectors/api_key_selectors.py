"""
API Key Selectors

Query logic for APIKey model.
"""

from typing import Optional, List
from django.db.models import QuerySet
from django.utils import timezone

from ..models import APIKey


def api_key_get_by_prefix(key_prefix: str) -> Optional[APIKey]:
    """Get API key by prefix (for verification)."""
    try:
        return APIKey.objects.select_related("user", "business").get(
            key_prefix=key_prefix,
            is_active=True,
        )
    except APIKey.DoesNotExist:
        return None


def api_key_get_by_id(key_id: int) -> Optional[APIKey]:
    """Get API key by ID."""
    try:
        return APIKey.objects.select_related("user", "business").get(pk=key_id)
    except APIKey.DoesNotExist:
        return None


def api_key_list_for_business(
    business,
    *,
    is_active: bool = None,
    search: str = None,
    ordering: str = "-created_at",
) -> QuerySet:
    """List API keys for a business."""
    queryset = APIKey.objects.filter(business=business).select_related("user")

    if is_active is not None:
        queryset = queryset.filter(is_active=is_active)

    if search:
        queryset = queryset.filter(name__icontains=search)

    if ordering:
        queryset = queryset.order_by(ordering)

    return queryset


def api_key_get_active_count(business) -> int:
    """Get count of active API keys for a business."""
    return APIKey.objects.filter(business=business, is_active=True).count()


def api_key_get_expiring_soon(days: int = 30) -> QuerySet:
    """Get API keys expiring within specified days."""
    cutoff = timezone.now() + timezone.timedelta(days=days)
    return APIKey.objects.filter(
        expires_at__isnull=False,
        expires_at__lte=cutoff,
        is_active=True,
    )