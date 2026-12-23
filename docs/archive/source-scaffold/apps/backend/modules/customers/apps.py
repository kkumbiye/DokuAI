"""
Customers App Configuration
"""

from django.apps import AppConfig


class CustomersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "doku_backend.modules.customers"
    verbose_name = "Customer Management"