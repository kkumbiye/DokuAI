from django.apps import AppConfig


class WebConfig(AppConfig):
    """Local browser client (presentation only; backend stays authoritative)."""

    name = "web"
    verbose_name = "Doku Web Client"
