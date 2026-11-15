from django.apps import AppConfig


class AuditConfig(AppConfig):
    name = "modules.audit"
    label = "audit"
    verbose_name = "Immutable business audit events"
    default_auto_field = "django.db.models.BigAutoField"
