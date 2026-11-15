from django.apps import AppConfig


class SalesConfig(AppConfig):
    name = "modules.sales"
    label = "sales"
    verbose_name = "Sales, sale items, receipts and refunds"
    default_auto_field = "django.db.models.BigAutoField"
