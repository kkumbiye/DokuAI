from django.apps import AppConfig


class ProcurementConfig(AppConfig):
    name = "modules.procurement"
    label = "procurement"
    verbose_name = "Purchase requests, purchase orders and goods receipts"
    default_auto_field = "django.db.models.BigAutoField"
