"""
Platform API URLs

Core API URL routing.
"""

from django.urls import path, include
from . import views

urlpatterns = [
    # Health check
    path("health/", views.health_check, name="health-check"),

    # API modules (to be added by each module)
    # path("identity/", include("doku_backend.modules.identity.urls")),
    # path("organisation/", include("doku_backend.modules.organisation.urls")),
    # etc.
]