from django.urls import include, path
from rest_framework.routers import DefaultRouter

from modules.services_catalogue.views import ServiceViewSet

router = DefaultRouter()
router.register("services", ServiceViewSet, basename="service")

urlpatterns = [path("", include(router.urls))]
