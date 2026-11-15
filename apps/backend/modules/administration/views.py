"""Administration API views: tasks and checklists."""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.views import DokuViewSet
from modules.administration import services
from modules.administration.models import Checklist, Task
from modules.administration.serializers import (
    ChecklistCreateSerializer,
    ChecklistSerializer,
    TaskAssignSerializer,
    TaskSerializer,
)


class TaskViewSet(DokuViewSet):
    serializer_class = TaskSerializer
    required_permission = "administration.view"
    permission_map = {
        "create": "administration.create",
        "update": "administration.update",
        "partial_update": "administration.update",
        "destroy": "administration.update",
        "assign": "administration.update",
        "complete": "administration.update",
    }
    queryset = Task.objects.all()

    def get_queryset(self):
        queryset = super().get_queryset()
        status_filter = self.request.query_params.get("status")
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        assigned_to = self.request.query_params.get("assigned_to")
        if assigned_to:
            queryset = queryset.filter(assigned_to_id=assigned_to)
        return queryset.select_related("assigned_to", "created_by")

    def perform_create(self, serializer):
        serializer.instance = services.create_task(
            business=self.business,
            created_by=self.request.user,
            **serializer.validated_data,
        )

    def perform_update(self, serializer):
        services.update_task(serializer.instance, **serializer.validated_data)

    @action(detail=True, methods=["post"])
    def assign(self, request, pk=None):
        task = self.get_object()
        serializer = TaskAssignSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = services.assign_task(
            task, serializer.validated_data["assigned_to"], actor=request.user
        )
        return Response(self.get_serializer(task).data)

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        task = services.complete_task(self.get_object(), actor=request.user)
        return Response(self.get_serializer(task).data)


class ChecklistViewSet(DokuViewSet):
    serializer_class = ChecklistSerializer
    required_permission = "administration.view"
    permission_map = {
        "create": "administration.create",
        "update": "administration.update",
        "partial_update": "administration.update",
        "destroy": "administration.update",
    }
    queryset = Checklist.objects.all()

    def get_queryset(self):
        return super().get_queryset().prefetch_related("items")

    def create(self, request, *args, **kwargs):
        serializer = ChecklistCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        items = data.pop("items", [])
        checklist = services.create_checklist(
            business=self.business, created_by=request.user, **data
        )
        for item in items:
            services.add_checklist_item(checklist=checklist, **item)
        checklist.refresh_from_db()
        return Response(
            ChecklistSerializer(checklist).data, status=status.HTTP_201_CREATED
        )

    def perform_update(self, serializer):
        serializer.instance = services.update_checklist(
            serializer.instance, **serializer.validated_data
        )
