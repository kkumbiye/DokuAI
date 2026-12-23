"""Doku API routing.

Every namespace is mounted under ``/api/v1/`` (API spec §5.1). Namespaces with
no contract in the specification (``/system/``, ``/assistant/``) are not
exposed in V1.
"""

from django.conf import settings
from django.http import JsonResponse
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

API_PREFIX = settings.DOKU_API_PREFIX


def health(request):
    """Liveness/readiness probe for the desktop status bar.

    Reports whether the local service answers and whether its database is
    reachable, plus the running version. It never leaks configuration detail.
    """
    from django.db import connection
    from django.utils import timezone

    database_status = "ok"
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except Exception:  # noqa: BLE001 - readiness must never raise
        database_status = "unavailable"

    return JsonResponse(
        {
            "success": True,
            "data": {
                "status": "ok" if database_status == "ok" else "degraded",
                "service": "doku-api",
                "version": "1.0.0",
                "environment": settings.DOKU_ENVIRONMENT,
                "database": database_status,
                "server_time": timezone.now().isoformat(),
            },
        }
    )


urlpatterns = [
    path("health/", health, name="health"),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/schema/swagger-ui/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
]

_api_patterns = [
    path("", include("modules.identity.urls")),
    path("", include("modules.authority.urls")),
    path("organisation/", include("modules.organisation.urls")),
    path("", include("modules.customers.urls")),
    path("", include("modules.products.urls")),
    path("", include("modules.services_catalogue.urls")),
    path("", include("modules.suppliers.urls")),
    path("", include("modules.inventory.urls")),
    path("", include("modules.sales.urls")),
    path("", include("modules.payments.urls")),
    path("", include("modules.orders.urls")),
    path("printing/", include("modules.printing.urls")),
    path("", include("modules.procurement.urls")),
    path("", include("modules.finance.urls")),
    path("", include("modules.administration.urls")),
    path("", include("modules.notifications.urls")),
    path("", include("modules.documents.urls")),
    path("reports/", include("modules.reporting.urls")),
    path("", include("modules.audit.urls")),
    path("", include("modules.configuration.urls")),
    path("", include("doku_platform.tasks.urls")),
]

urlpatterns += [
    path(f"{API_PREFIX}/", include((_api_patterns, "api"), namespace="v1")),
    # Local browser client (session + CSRF). Mounted last so it never shadows
    # the API, schema or health routes.
    path("", include("web.urls")),
]
