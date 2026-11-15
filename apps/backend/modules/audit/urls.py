from django.urls import include, path
from rest_framework.routers import DefaultRouter

from modules.audit.views import AuditEventViewSet

router = DefaultRouter()
router.register("audit/events", AuditEventViewSet, basename="audit-event")

urlpatterns = [path("", include(router.urls))]
