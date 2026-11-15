from django.urls import include, path
from rest_framework.routers import DefaultRouter

from modules.administration.views import ChecklistViewSet, TaskViewSet

router = DefaultRouter()
router.register("administration/tasks", TaskViewSet, basename="administration-task")
router.register(
    "administration/checklists", ChecklistViewSet, basename="administration-checklist"
)

urlpatterns = [path("", include(router.urls))]
