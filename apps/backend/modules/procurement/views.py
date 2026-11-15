"""Procurement API views. Thin: parse, delegate, respond."""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.views import DokuViewSet
from modules.procurement import selectors, services
from modules.procurement.models import (
    GoodsReceipt,
    PurchaseOrder,
    PurchaseRequest,
)
from modules.procurement.serializers import (
    GoodsReceiptCreateSerializer,
    GoodsReceiptSerializer,
    PurchaseOrderCreateSerializer,
    PurchaseOrderSerializer,
    PurchaseOrderUpdateSerializer,
    PurchaseRequestCreateSerializer,
    PurchaseRequestSerializer,
)


class PurchaseRequestViewSet(DokuViewSet):
    serializer_class = PurchaseRequestSerializer
    required_permission = "procurement.view"
    permission_map = {"create": "procurement.create"}
    queryset = PurchaseRequest.objects.all()
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.purchase_requests_for(
            self.business,
            status=params.get("status"),
            branch=params.get("branch"),
            search=params.get("search"),
        )

    def create(self, request, *args, **kwargs):
        serializer = PurchaseRequestCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        from modules.organisation.models import Branch

        branch = Branch.objects.get(
            pk=serializer.validated_data["branch"], business=self.business
        )
        pr = services.create_purchase_request(
            business=self.business,
            branch=branch,
            requested_by=request.user,
            reason=serializer.validated_data.get("reason", ""),
        )
        return Response(
            PurchaseRequestSerializer(pr).data, status=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=["post"], url_path="submit")
    def submit(self, request, pk=None):
        pr = self.get_object()
        pr = services.submit_purchase_request(pr, actor=request.user)
        return Response(PurchaseRequestSerializer(pr).data)

    @action(detail=True, methods=["post"], url_path="decide")
    def decide(self, request, pk=None):
        pr = self.get_object()
        decision = request.data.get("decision")
        if decision not in {"Approved", "Rejected", "Cancelled"}:
            return Response(
                {"detail": "decision must be Approved, Rejected or Cancelled."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        pr = services.decide_purchase_request(pr, decision=decision, actor=request.user)
        return Response(PurchaseRequestSerializer(pr).data)


class PurchaseOrderViewSet(DokuViewSet):
    serializer_class = PurchaseOrderSerializer
    required_permission = "procurement.view"
    permission_map = {
        "create": "procurement.create",
        "update": "procurement.update",
        "partial_update": "procurement.update",
        "submit": "procurement.update",
        "approve": "procurement.update",
        "close": "procurement.update",
    }
    queryset = PurchaseOrder.objects.all()

    def get_queryset(self):
        params = self.request.query_params
        return selectors.purchase_orders_for(
            self.business,
            status=params.get("status"),
            supplier=params.get("supplier"),
            branch=params.get("branch"),
            start_date=params.get("start_date"),
            end_date=params.get("end_date"),
            search=params.get("search"),
        )

    def retrieve(self, request, *args, **kwargs):
        order = selectors.get_purchase_order(self.business, kwargs["pk"])
        return Response(PurchaseOrderSerializer(order).data)

    def create(self, request, *args, **kwargs):
        serializer = PurchaseOrderCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = services.create_purchase_order(
            business=self.business, created_by=request.user,
            **serializer.validated_data,
        )
        return Response(
            PurchaseOrderSerializer(selectors.get_purchase_order(self.business, order.pk)).data,
            status=status.HTTP_201_CREATED,
        )

    def partial_update(self, request, *args, **kwargs):
        order = self.get_object()
        serializer = PurchaseOrderUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        order = services.update_draft_purchase_order(order, **serializer.validated_data)
        return Response(PurchaseOrderSerializer(order).data)

    def update(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    @action(detail=True, methods=["post"])
    def submit(self, request, pk=None):
        order = self.get_object()
        order = services.submit_purchase_order(order, actor=request.user)
        return Response(PurchaseOrderSerializer(order).data)

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        order = self.get_object()
        order = services.approve_purchase_order(order, actor=request.user)
        return Response(PurchaseOrderSerializer(order).data)

    @action(detail=True, methods=["post"])
    def close(self, request, pk=None):
        order = self.get_object()
        order = services.close_purchase_order(order, actor=request.user)
        return Response(PurchaseOrderSerializer(order).data)


class GoodsReceiptViewSet(DokuViewSet):
    serializer_class = GoodsReceiptSerializer
    required_permission = "procurement.view"
    permission_map = {
        "create": "procurement.receive",
        "update": "procurement.receive",
        "partial_update": "procurement.receive",
    }
    queryset = GoodsReceipt.objects.all()
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.goods_receipts_for(
            self.business,
            purchase_order=params.get("purchase_order"),
            status=params.get("status"),
        )

    def create(self, request, *args, **kwargs):
        serializer = GoodsReceiptCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        purchase_order = data.pop("purchase_order")
        from modules.procurement.selectors import get_purchase_order

        order = get_purchase_order(self.business, str(purchase_order))
        receipt = services.create_goods_receipt(
            order,
            lines=data["lines"],
            actor=request.user,
            notes=data.get("notes", ""),
        )
        return Response(GoodsReceiptSerializer(receipt).data, status=status.HTTP_201_CREATED)
