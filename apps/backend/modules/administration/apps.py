from django.apps import AppConfig


class AdministrationConfig(AppConfig):
    name = "modules.administration"
    label = "administration"
    verbose_name = "Tasks and checklists"
    default_auto_field = "django.db.models.BigAutoField"
