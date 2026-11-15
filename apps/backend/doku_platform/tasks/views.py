from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.views import DokuViewSet
from doku_platform.tasks import services
from doku_platform.tasks.serializers import (
    BackgroundTaskCreateSerializer,
    BackgroundTaskSerializer,
)


class BackgroundTaskViewSet(DokuViewSet):
    """Submit and poll durable background work (API spec ``/tasks/``)."""

    serializer_class = BackgroundTaskSerializer
    required_permission = None
    permission_map = {"cancel": None}
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        from doku_platform.database.models import BackgroundTask

        return (
            BackgroundTask.objects.filter(business_id=self.business)
            .select_related(None)
            .order_by("-created_at")
        )

    def create(self, request, *args, **kwargs):
        serializer = BackgroundTaskCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = services.submit(
            business_id=self.business,
            actor=request.user,
            **serializer.validated_data,
        )
        return Response(
            BackgroundTaskSerializer(task).data,
            status=status.HTTP_202_ACCEPTED,
        )

    @action(detail=True, methods=["post"])
    def cancel(self, request, pk=None):
        task = services.cancel(self.get_object(), actor=request.user)
        return Response(BackgroundTaskSerializer(task).data)
