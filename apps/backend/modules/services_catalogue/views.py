"""Services catalogue API views."""

from doku_platform.api.views import DokuViewSet
from modules.services_catalogue import selectors, services
from modules.services_catalogue.models import Service
from modules.services_catalogue.serializers import ServiceSerializer


class ServiceViewSet(DokuViewSet):
    serializer_class = ServiceSerializer
    required_permission = "services.view"
    permission_map = {
        "create": "services.create",
        "partial_update": "services.update",
        "update": "services.update",
    }
    queryset = Service.objects.all()
    http_method_names = ["get", "post", "patch", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.list_services(
            self.business,
            search=params.get("search"),
            status=params.get("status"),
        )

    def perform_create(self, serializer):
        serializer.instance = services.create_service(
            business=self.business, **serializer.validated_data
        )

    def perform_update(self, serializer):
        serializer.instance = services.update_service(
            serializer.instance, **serializer.validated_data
        )
