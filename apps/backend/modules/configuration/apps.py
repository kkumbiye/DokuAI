from django.apps import AppConfig


class ConfigurationConfig(AppConfig):
    name = "modules.configuration"
    label = "configuration"
    verbose_name = "Business, POS, printing and user configuration"
    default_auto_field = "django.db.models.BigAutoField"
