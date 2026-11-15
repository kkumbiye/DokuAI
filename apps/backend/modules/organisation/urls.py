from django.urls import include, path
from rest_framework.routers import DefaultRouter

from modules.organisation.views import BranchViewSet, BusinessViewSet, DepartmentViewSet

router = DefaultRouter()
router.register("businesses", BusinessViewSet, basename="business")
router.register("branches", BranchViewSet, basename="branch")
router.register("departments", DepartmentViewSet, basename="department")

urlpatterns = [path("", include(router.urls))]
