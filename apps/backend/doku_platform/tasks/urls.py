from rest_framework.routers import DefaultRouter

from doku_platform.tasks.views import BackgroundTaskViewSet

router = DefaultRouter()
router.register("tasks", BackgroundTaskViewSet, basename="background-task")

urlpatterns = router.urls
