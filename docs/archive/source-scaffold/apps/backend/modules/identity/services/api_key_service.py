"""
API Key Service

Business logic for API key management.
"""

import secrets
import hashlib
from typing import Optional, List
from django.utils import timezone
from django.db import transaction

from ..models import APIKey


class APIKeyService:
    """
    API key management service.
    """

    @staticmethod
    def generate_key() -> tuple[str, str, str]:
        """
        Generate a new API key.

        Returns:
            Tuple of (full_key, key_prefix, key_hash)
        """
        full_key = f"doku_{secrets.token_urlsafe(32)}"
        key_prefix = full_key[:8]
        key_hash = hashlib.sha256(full_key.encode()).hexdigest()
        return full_key, key_prefix, key_hash

    @staticmethod
    def create_key(
        name: str,
        user,
        business,
        scopes: List[str] = None,
        expires_at = None,
    ) -> APIKey:
        """Create a new API key."""
        full_key, key_prefix, key_hash = APIKeyService.generate_key()

        with transaction.atomic():
            api_key = APIKey.objects.create(
                name=name,
                key_prefix=key_prefix,
                key_hash=key_hash,
                user=user,
                business=business,
                scopes=scopes or [],
                expires_at=expires_at,
            )

        # Attach full key for response (not saved to DB)
        api_key.full_key = full_key
        return api_key

    @staticmethod
    def verify_key(full_key: str) -> Optional[APIKey]:
        """Verify an API key and return the key instance."""
        key_prefix = full_key[:8]
        key_hash = hashlib.sha256(full_key.encode()).hexdigest()

        try:
            api_key = APIKey.objects.select_related("user", "business").get(
                key_prefix=key_prefix,
                key_hash=key_hash,
                is_active=True,
            )
        except APIKey.DoesNotExist:
            return None

        # Check expiration
        if api_key.expires_at and api_key.expires_at < timezone.now():
            return None

        return api_key

    @staticmethod
    def update_last_used(api_key: APIKey) -> APIKey:
        """Update last used timestamp."""
        api_key.last_used = timezone.now()
        api_key.save(update_fields=["last_used"])
        return api_key

    @staticmethod
    def revoke_key(api_key: APIKey) -> APIKey:
        """Revoke an API key."""
        api_key.is_active = False
        api_key.save(update_fields=["is_active"])
        return api_key

    @staticmethod
    def regenerate_key(api_key: APIKey) -> tuple[APIKey, str]:
        """Regenerate an API key."""
        full_key, key_prefix, key_hash = APIKeyService.generate_key()

        with transaction.atomic():
            api_key.key_prefix = key_prefix
            api_key.key_hash = key_hash
            api_key.save(update_fields=["key_prefix", "key_hash"])

        api_key.full_key = full_key
        return api_key, full_key

    @staticmethod
    def get_keys_for_business(business, include_inactive: bool = False) -> List[APIKey]:
        """Get all API keys for a business."""
        queryset = APIKey.objects.filter(business=business)
        if not include_inactive:
            queryset = queryset.filter(is_active=True)
        return list(queryset.select_related("user").order_by("-created_at"))

    @staticmethod
    def cleanup_expired_keys() -> int:
        """Clean up expired API keys."""
        expired = APIKey.objects.filter(
            expires_at__lt=timezone.now(),
            is_active=True,
        ).update(is_active=False)
        return expired