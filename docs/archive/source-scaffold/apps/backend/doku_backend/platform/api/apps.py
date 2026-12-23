"""
Platform API App Configuration
"""

from django.apps import AppConfig


class ApiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "doku_backend.platform.api"
    verbose_name = "Doku Platform API"