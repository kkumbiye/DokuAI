"""Inventory API views. Thin: parse, delegate to services/selectors, respond."""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from doku_platform.api.exceptions import ConflictingState, ErrorCode
from doku_platform.api.views import DokuMixin, DokuReadOnlyViewSet, DokuViewSet
from modules.inventory import selectors, services
from modules.inventory.models import (
    StockAdjustment,
    StockBalance,
    StockLocation,
    StockMovement,
    Stocktake,
)
from modules.inventory.serializers import (
    StockAdjustmentCreateSerializer,
    StockAdjustmentSerializer,
    StockAdjustmentUpdateSerializer,
    StockBalanceSerializer,
    StockLocationSerializer,
    StockMovementCreateSerializer,
    StockMovementSerializer,
    StocktakeCompleteSerializer,
    StocktakeCreateSerializer,
    StocktakeSerializer,
)

TRUTHY = {"1", "true", "yes", "on"}


def _param(params, *names):
    for name in names:
        value = params.get(name)
        if value not in (None, ""):
            return value
    return None


class StockLocationViewSet(DokuViewSet):
    serializer_class = StockLocationSerializer
    required_permission = "inventory.view"
    permission_map = {
        "create": "inventory.adjust",
        "update": "inventory.adjust",
        "partial_update": "inventory.adjust",
        "destroy": "inventory.adjust",
    }
    queryset = StockLocation.objects.all()

    def get_queryset(self):
        return selectors.stock_locations_for(
            self.business,
            branch=_param(self.request.query_params, "branch", "branch_id"),
            include_inactive=True,
        )

    def perform_create(self, serializer):
        serializer.instance = services.create_stock_location(
            business=self.business, **serializer.validated_data
        )

    def perform_update(self, serializer):
        serializer.instance = services.update_stock_location(
            serializer.instance, **serializer.validated_data
        )

    def destroy(self, request, *args, **kwargs):
        services.delete_stock_location(self.get_object())
        return Response(status=status.HTTP_204_NO_CONTENT)


class StockBalanceViewSet(DokuReadOnlyViewSet):
    """Derived quantities only. There is deliberately no write path."""

    serializer_class = StockBalanceSerializer
    required_permission = "inventory.view"
    queryset = StockBalance.objects.all()

    def get_queryset(self):
        params = self.request.query_params
        return selectors.stock_balances_for(
            self.business,
            location=_param(params, "location", "stock_location", "stock_location_id"),
            product=_param(params, "product", "product_id"),
            search=params.get("search"),
            low_stock=(params.get("low_stock") or "").lower() in TRUTHY,
        )


class StockMovementViewSet(DokuViewSet):
    """The ledger. Append-only: update and delete are not routed."""

    serializer_class = StockMovementSerializer
    required_permission = "inventory.view"
    permission_map = {"create": "inventory.adjust"}
    http_method_names = ["get", "post", "head", "options"]
    queryset = StockMovement.objects.all()

    def get_queryset(self):
        params = self.request.query_params
        return selectors.movements_for(
            self.business,
            product=_param(params, "product", "product_id"),
            location=_param(params, "location", "stock_location", "stock_location_id"),
            movement_type=params.get("movement_type"),
            start_date=params.get("start_date"),
            end_date=params.get("end_date"),
            search=params.get("search"),
        )

    def create(self, request, *args, **kwargs):
        serializer = StockMovementCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        movement = services.record_receipt(
            business=self.business,
            performed_by=request.user,
            **serializer.validated_data,
        )
        return Response(
            StockMovementSerializer(movement).data, status=status.HTTP_201_CREATED
        )


class StockAdjustmentViewSet(DokuViewSet):
    serializer_class = StockAdjustmentSerializer
    required_permission = "inventory.view"
    permission_map = {
        "create": "inventory.adjust",
        "update": "inventory.adjust",
        "partial_update": "inventory.adjust",
        "destroy": "inventory.adjust",
        "approve": "inventory.adjust",
    }
    queryset = StockAdjustment.objects.all()

    def get_queryset(self):
        params = self.request.query_params
        return selectors.adjustments_for(
            self.business,
            location=_param(params, "location", "stock_location", "stock_location_id"),
            status=params.get("status"),
        )

    def create(self, request, *args, **kwargs):
        serializer = StockAdjustmentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        adjustment = services.create_adjustment(
            business=self.business,
            requested_by=request.user,
            **serializer.validated_data,
        )
        return Response(
            StockAdjustmentSerializer(adjustment).data, status=status.HTTP_201_CREATED
        )

    def partial_update(self, request, *args, **kwargs):
        adjustment = self.get_object()
        serializer = StockAdjustmentUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        adjustment = services.update_adjustment(adjustment, **serializer.validated_data)
        return Response(StockAdjustmentSerializer(adjustment).data)

    def update(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        services.delete_adjustment(self.get_object())
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        adjustment = services.approve_adjustment(self.get_object(), actor=request.user)
        return Response(StockAdjustmentSerializer(adjustment).data)


class StocktakeViewSet(DokuViewSet):
    serializer_class = StocktakeSerializer
    required_permission = "inventory.view"
    permission_map = {
        "create": "inventory.stocktake",
        "update": "inventory.stocktake",
        "partial_update": "inventory.stocktake",
        "destroy": "inventory.stocktake",
        "complete": "inventory.stocktake",
    }
    queryset = Stocktake.objects.all()

    def get_queryset(self):
        params = self.request.query_params
        return selectors.stocktakes_for(
            self.business,
            location=_param(params, "location", "stock_location", "stock_location_id"),
            status=params.get("status"),
        )

    def create(self, request, *args, **kwargs):
        serializer = StocktakeCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        stocktake = services.start_stocktake(
            self.business,
            serializer.validated_data["stock_location"],
            actor=request.user,
        )
        return Response(StocktakeSerializer(stocktake).data, status=status.HTTP_201_CREATED)

    def partial_update(self, request, *args, **kwargs):
        stocktake = self.get_object()
        if request.data.get("status") != "cancelled":
            raise ConflictingState(
                "A stocktake is changed by counting and completing it, not by editing it.",
                code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
                details={"current_status": stocktake.status},
            )
        stocktake = services.cancel_stocktake(stocktake, actor=request.user)
        return Response(StocktakeSerializer(stocktake).data)

    def update(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        services.cancel_stocktake(self.get_object(), actor=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        serializer = StocktakeCompleteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        stocktake = services.complete_stocktake(
            self.get_object(),
            actor=request.user,
            items=serializer.validated_data["items"],
        )
        return Response(StocktakeSerializer(stocktake).data)


class InventoryValuationView(DokuMixin, APIView):
    required_permission = "inventory.view"

    def get(self, request):
        return Response(selectors.valuation_summary(self.business))
