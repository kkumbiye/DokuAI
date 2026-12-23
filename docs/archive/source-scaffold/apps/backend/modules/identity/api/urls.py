"""
Identity URLs

URL routing for identity endpoints.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, UserSessionViewSet, APIKeyViewSet

router = DefaultRouter()
router.register(r"users", UserViewSet, basename="user")
router.register(r"sessions", UserSessionViewSet, basename="session")
router.register(r"api-keys", APIKeyViewSet, basename="api-key")

urlpatterns = [
    path("", include(router.urls)),
]