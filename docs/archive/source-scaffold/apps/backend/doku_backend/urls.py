"""
Doku Backend URL Configuration

Root URL configuration for the Django project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

from doku_backend.platform.api.views import health_check, api_root

urlpatterns = [
    # Admin
    path(settings.ADMIN_URL, admin.site.urls),

    # API Root
    path("api/", api_root, name="api-root"),
    path("api/v1/", include("doku_backend.platform.api.urls", namespace="api-v1")),

    # Authentication
    path("api/v1/auth/", include("doku_backend.platform.authentication.urls", namespace="auth")),

    # Health Check
    path("health/", health_check, name="health-check"),

    # API Documentation
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),

    # Frontend catch-all (for SPA if needed)
    # path("", TemplateView.as_view(template_name="index.html")),
]

# Serve static and media files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Custom error handlers
handler400 = "doku_backend.platform.api.exceptions.bad_request"
handler403 = "doku_backend.platform.api.exceptions.permission_denied"
handler404 = "doku_backend.platform.api.exceptions.not_found"
handler500 = "doku_backend.platform.api.exceptions.server_error"