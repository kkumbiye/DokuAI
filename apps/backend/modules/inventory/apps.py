from django.apps import AppConfig


class InventoryConfig(AppConfig):
    name = "modules.inventory"
    label = "inventory"
    verbose_name = "Stock locations, balances, movements, adjustments and stocktakes"
    default_auto_field = "django.db.models.BigAutoField"
