from django.apps import AppConfig


class NotificationsConfig(AppConfig):
    name = "modules.notifications"
    label = "notifications"
    verbose_name = "Operational notifications"
    default_auto_field = "django.db.models.BigAutoField"
