from django.apps import AppConfig


class DocumentsConfig(AppConfig):
    name = "modules.documents"
    label = "documents"
    verbose_name = "File references and business documents"
    default_auto_field = "django.db.models.BigAutoField"
