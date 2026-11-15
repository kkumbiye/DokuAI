from django.apps import AppConfig


class PrintingConfig(AppConfig):
    name = "modules.printing"
    label = "printing"
    verbose_name = "Printing jobs, specifications, quotations and production records"
    default_auto_field = "django.db.models.BigAutoField"
