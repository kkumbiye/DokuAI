"""Notification API views."""

from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.api.views import DokuViewSet
from modules.notifications import selectors, services
from modules.notifications.models import Notification
from modules.notifications.serializers import NotificationSerializer


class NotificationViewSet(DokuViewSet):
    serializer_class = NotificationSerializer
    required_permission = "notifications.view"
    queryset = Notification.objects.all()
    http_method_names = ["get", "post", "head", "options"]

    def create(self, request, *args, **kwargs):
        raise DokuAPIError(
            "Notifications are created by the system.",
            code=ErrorCode.METHOD_NOT_ALLOWED,
            status_code=405,
        )

    def get_queryset(self):
        is_read = self.request.query_params.get("is_read")
        parsed = None
        if is_read is not None and is_read != "":
            parsed = is_read.strip().lower() in {"1", "true", "yes"}
        return selectors.notifications_for_user(
            self.business, self.request.user, is_read=parsed
        )

    @action(detail=True, methods=["post"])
    def read(self, request, pk=None):
        notification = services.mark_read(self.get_object())
        return Response(self.get_serializer(notification).data)

    @action(detail=False, methods=["post"], url_path="read-all")
    def read_all(self, request):
        updated = services.mark_all_read(self.business, request.user)
        return Response({"marked_read": updated})

    @action(detail=False, methods=["get"], url_path="unread-count")
    def unread_count(self, request):
        count = selectors.unread_count(self.business, self.request.user)
        return Response({"unread": count})
