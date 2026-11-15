from django.apps import AppConfig


class OrdersConfig(AppConfig):
    name = "modules.orders"
    label = "orders"
    verbose_name = "Customer orders, status history and fulfilment"
    default_auto_field = "django.db.models.BigAutoField"
