"""Supplier API views."""

from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.views import DokuViewSet
from modules.suppliers import selectors, services
from modules.suppliers.models import Supplier
from modules.suppliers.serializers import SupplierSerializer


class SupplierViewSet(DokuViewSet):
    serializer_class = SupplierSerializer
    required_permission = "suppliers.view"
    permission_map = {
        "create": "suppliers.create",
        "partial_update": "suppliers.update",
        "update": "suppliers.update",
    }
    queryset = Supplier.objects.all()
    http_method_names = ["get", "post", "patch", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.list_suppliers(
            self.business,
            search=params.get("search"),
            status=params.get("status"),
        )

    def perform_create(self, serializer):
        serializer.instance = services.create_supplier(
            business=self.business, **serializer.validated_data
        )

    def perform_update(self, serializer):
        serializer.instance = services.update_supplier(
            serializer.instance, **serializer.validated_data
        )

    @action(detail=True, methods=["get"], url_path="transactions")
    def transactions(self, request, pk=None):
        supplier = self.get_object()
        return Response(selectors.supplier_transactions(supplier))

    @action(detail=True, methods=["get"], url_path="purchase-orders")
    def purchase_orders(self, request, pk=None):
        supplier = self.get_object()
        return Response(selectors.supplier_purchase_orders(supplier))
