"""
Platform API Views

Core API views including health check and API root.
"""

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.db import connection
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


@require_http_methods(["GET"])
def health_check(request):
    """
    Health check endpoint.

    Returns:
        JSON response with health status.
    """
    checks = {
        "database": False,
        "cache": False,
    }

    # Check database
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            checks["database"] = True
    except Exception as e:
        logger.error(f"Health check: database failed: {e}")

    # Check cache
    try:
        from django.core.cache import cache
        cache.set("health_check", "ok", 10)
        if cache.get("health_check") == "ok":
            checks["cache"] = True
    except Exception as e:
        logger.error(f"Health check: cache failed: {e}")

    healthy = all(checks.values())

    return JsonResponse({
        "status": "healthy" if healthy else "unhealthy",
        "checks": checks,
        "version": getattr(settings, "VERSION", "1.0.0-dev"),
        "environment": getattr(settings, "ENVIRONMENT", "development"),
    }, status=200 if healthy else 503)


@require_http_methods(["GET"])
def api_root(request):
    """
    API root endpoint.

    Returns:
        JSON response with API entry points.
    """
    return JsonResponse({
        "name": "DokuAI API",
        "version": "1.0.0-dev",
        "description": "API for DokuAI business platform",
        "endpoints": {
            "auth": request.build_absolute_uri("/api/v1/auth/"),
            "identity": request.build_absolute_uri("/api/v1/identity/"),
            "organisation": request.build_absolute_uri("/api/v1/organisation/"),
            "customers": request.build_absolute_uri("/api/v1/customers/"),
            "products": request.build_absolute_uri("/api/v1/products/"),
            "inventory": request.build_absolute_uri("/api/v1/inventory/"),
            "sales": request.build_absolute_uri("/api/v1/sales/"),
            "finance": request.build_absolute_uri("/api/v1/finance/"),
            "reports": request.build_absolute_uri("/api/v1/reports/"),
        },
        "documentation": {
            "swagger": request.build_absolute_uri("/api/docs/"),
            "redoc": request.build_absolute_uri("/api/redoc/"),
            "schema": request.build_absolute_uri("/api/schema/"),
        },
        "health": request.build_absolute_uri("/health/"),
    })