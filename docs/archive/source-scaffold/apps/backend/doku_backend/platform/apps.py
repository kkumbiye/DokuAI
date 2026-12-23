"""
Platform App Configuration
"""

from django.apps import AppConfig


class PlatformConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "doku_backend.platform"
    verbose_name = "Doku Platform"

    def ready(self):
        # Import signals
        try:
            from . import signals  # noqa: F401
        except ImportError:
            pass