from django.urls import include, path
from rest_framework.routers import DefaultRouter

from modules.identity.views import (
    LoginView,
    LogoutView,
    MeView,
    MyBusinessesView,
    MyPermissionsView,
    PermissionCatalogueView,
    RefreshView,
    RoleViewSet,
    UserViewSet,
)

router = DefaultRouter()
router.register("users", UserViewSet, basename="user")
router.register("roles", RoleViewSet, basename="role")

urlpatterns = [
    path("auth/login/", LoginView.as_view(), name="auth-login"),
    path("auth/refresh/", RefreshView.as_view(), name="auth-refresh"),
    path("auth/logout/", LogoutView.as_view(), name="auth-logout"),
    path("identity/me/", MeView.as_view(), name="identity-me"),
    path("identity/me/businesses/", MyBusinessesView.as_view(), name="identity-businesses"),
    path("identity/me/permissions/", MyPermissionsView.as_view(), name="identity-permissions"),
    path("permissions/", PermissionCatalogueView.as_view(), name="permission-catalogue"),
    path("", include(router.urls)),
]
