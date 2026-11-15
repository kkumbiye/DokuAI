from django.apps import AppConfig


class ServicesCatalogueConfig(AppConfig):
    name = "modules.services_catalogue"
    label = "services_catalogue"
    verbose_name = "Priced services (photocopy, printing, scanning, design)"
    default_auto_field = "django.db.models.BigAutoField"
