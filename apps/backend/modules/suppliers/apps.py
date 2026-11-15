from django.apps import AppConfig


class SuppliersConfig(AppConfig):
    name = "modules.suppliers"
    label = "suppliers"
    verbose_name = "Supplier records and contacts"
    default_auto_field = "django.db.models.BigAutoField"
