"""
Identity Event Handlers

Event handlers for identity module events.
"""

import logging
from django.dispatch import receiver
from django.db.models.signals import post_save, pre_delete

from ..models import User, UserSession, APIKey

logger = logging.getLogger(__name__)


# User signals
@receiver(post_save, sender=User)
def user_created(sender, instance, created, **kwargs):
    """Handle user creation."""
    if created:
        logger.info(f"User created: {instance.email} (ID: {instance.id})")
        # TODO: Send welcome email, create default preferences, etc.


@receiver(post_save, sender=User)
def user_updated(sender, instance, created, **kwargs):
    """Handle user update."""
    if not created:
        logger.info(f"User updated: {instance.email} (ID: {instance.id})")


@receiver(pre_delete, sender=User)
def user_deleted(sender, instance, **kwargs):
    """Handle user deletion."""
    logger.warning(f"User deleted: {instance.email} (ID: {instance.id})")


# Session signals
@receiver(post_save, sender=UserSession)
def session_created(sender, instance, created, **kwargs):
    """Handle session creation."""
    if created:
        logger.debug(f"Session created: {instance.session_key[:8]} for user {instance.user_id}")


@receiver(post_save, sender=UserSession)
def session_expired(sender, instance, **kwargs):
    """Handle session expiration."""
    if instance.expired_at and not getattr(instance, '_expired_notified', False):
        logger.debug(f"Session expired: {instance.session_key[:8]} for user {instance.user_id}")
        instance._expired_notified = True


# API Key signals
@receiver(post_save, sender=APIKey)
def api_key_created(sender, instance, created, **kwargs):
    """Handle API key creation."""
    if created:
        logger.info(f"API key created: {instance.name} ({instance.key_prefix}) for business {instance.business_id}")


@receiver(post_save, sender=APIKey)
def api_key_revoked(sender, instance, **kwargs):
    """Handle API key revocation."""
    if not instance.is_active and getattr(instance, '_was_active', True):
        logger.info(f"API key revoked: {instance.name} ({instance.key_prefix})")


# Set flag for revocation detection
@receiver(pre_delete, sender=APIKey)
def api_key_deleted(sender, instance, **kwargs):
    """Handle API key deletion."""
    logger.warning(f"API key deleted: {instance.name} ({instance.key_prefix})")