from django.apps import AppConfig


class ProductsConfig(AppConfig):
    name = "modules.products"
    label = "products"
    verbose_name = "Product catalogue and categories"
    default_auto_field = "django.db.models.BigAutoField"
