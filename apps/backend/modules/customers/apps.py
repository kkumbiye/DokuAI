from django.apps import AppConfig


class CustomersConfig(AppConfig):
    name = "modules.customers"
    label = "customers"
    verbose_name = "Customer records, contacts and credit accounts"
    default_auto_field = "django.db.models.BigAutoField"
