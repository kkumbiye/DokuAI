"""Sales API views. Thin: parse, delegate to services/selectors, respond."""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.exceptions import PermissionCodeDenied
from doku_platform.api.views import DokuViewSet
from modules.sales import selectors, services
from modules.sales.models import Refund, Sale
from modules.sales.serializers import (
    ReceiptSerializer,
    RefundCreateSerializer,
    RefundDecisionSerializer,
    RefundSerializer,
    SaleCompleteSerializer,
    SaleCreateSerializer,
    SaleSerializer,
    SaleUpdateSerializer,
)


class SaleViewSet(DokuViewSet):
    serializer_class = SaleSerializer
    required_permission = "sales.view"
    permission_map = {
        "create": "sales.create",
        "update": "sales.create",
        "partial_update": "sales.create",
        "complete": "sales.create",
        "cancel": "sales.create",
        "refunds_create": "sales.refund",
    }
    queryset = Sale.objects.all()

    def get_queryset(self):
        params = self.request.query_params
        return selectors.sales_for(
            self.business,
            status=params.get("status"),
            payment_status=params.get("payment_status"),
            customer=params.get("customer"),
            branch=params.get("branch"),
            cashier=params.get("cashier"),
            start_date=params.get("start_date"),
            end_date=params.get("end_date"),
            search=params.get("search"),
        )

    def retrieve(self, request, *args, **kwargs):
        sale = selectors.get_sale(self.business, kwargs["pk"])
        return Response(SaleSerializer(sale).data)

    def create(self, request, *args, **kwargs):
        serializer = SaleCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        discount_total = data.pop("discount_total", None) or 0
        if discount_total and not request.doku_context.can("sales.discount"):
            raise PermissionCodeDenied(
                "You do not have permission to discount sales.",
                required_permission="sales.discount",
            )
        sale = services.create_sale(
            business=self.business,
            cashier=request.user,
            **data,
            discount_total=discount_total,
        )
        return Response(
            SaleSerializer(selectors.get_sale(self.business, sale.pk)).data,
            status=status.HTTP_201_CREATED,
        )

    def partial_update(self, request, *args, **kwargs):
        sale = self.get_object()
        serializer = SaleUpdateSerializer(sale, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        sale = services.update_draft_sale(sale, **serializer.validated_data)
        return Response(SaleSerializer(sale).data)

    def update(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        sale = self.get_object()
        serializer = SaleCompleteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        sale = services.complete_sale(
            sale, actor=request.user, payments=serializer.validated_data.get("payments")
        )
        return Response(SaleSerializer(sale).data)

    @action(detail=True, methods=["post"])
    def cancel(self, request, pk=None):
        sale = self.get_object()
        sale = services.cancel_sale(sale, actor=request.user, reason=request.data.get("reason", ""))
        return Response(SaleSerializer(sale).data)

    @action(detail=True, methods=["get"])
    def receipt(self, request, pk=None):
        sale = self.get_object()
        receipt = getattr(sale, "receipt", None)
        if receipt is None:
            return Response({"detail": "No receipt has been issued for this sale."},
                            status=status.HTTP_404_NOT_FOUND)
        return Response(ReceiptSerializer(receipt).data)

    @action(detail=True, methods=["get", "post"], url_path="refunds")
    def refunds(self, request, pk=None):
        if request.method == "GET":
            refunds = selectors.refunds_for(self.business, sale=pk)
            return Response(RefundSerializer(refunds, many=True).data)
        self._require("sales.refund")
        sale = self.get_object()
        serializer = RefundCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        data.pop("sale", None)
        refund = services.create_refund(sale, actor=request.user, **data)
        return Response(RefundSerializer(refund).data, status=status.HTTP_201_CREATED)

    def _require(self, code: str) -> None:
        if not request_context_can(self.request, code):
            raise PermissionCodeDenied(
                "You do not have permission to manage refunds.",
                required_permission=code,
            )


def request_context_can(request, code: str) -> bool:
    context = getattr(request, "doku_context", None)
    return bool(context and context.can(code))


class RefundViewSet(DokuViewSet):
    serializer_class = RefundSerializer
    required_permission = "sales.view"
    permission_map = {
        "create": "sales.refund",
        "approve": "sales.refund",
        "complete": "sales.refund",
    }
    queryset = Refund.objects.all()
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.refunds_for(
            self.business,
            sale=params.get("sale"),
            status=params.get("status"),
        )

    def create(self, request, *args, **kwargs):
        serializer = RefundCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = dict(serializer.validated_data)
        sale = data.pop("sale")
        refund = services.create_refund(sale, actor=request.user, **data)
        return Response(RefundSerializer(refund).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        refund = self.get_object()
        serializer = RefundDecisionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        refund = services.approve_refund(
            refund, actor=request.user, decision=serializer.validated_data["decision"]
        )
        return Response(RefundSerializer(refund).data)

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        refund = self.get_object()
        refund = services.complete_refund(refund, actor=request.user)
        return Response(RefundSerializer(refund).data)
