from django.apps import AppConfig


class ReportingConfig(AppConfig):
    name = "modules.reporting"
    label = "reporting"
    verbose_name = "Read-only reporting and dashboard aggregates"
    default_auto_field = "django.db.models.BigAutoField"
