"""Orders API views. Thin: parse, delegate, respond."""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.views import DokuViewSet
from modules.orders import selectors, services
from modules.orders.models import FulfilmentRecord, Order, OrderStatusHistory
from modules.orders.serializers import (
    FulfilmentCreateSerializer,
    FulfilmentSerializer,
    OrderCreateSerializer,
    OrderItemAddSerializer,
    OrderSerializer,
    OrderStatusHistorySerializer,
    OrderTransitionSerializer,
    OrderUpdateSerializer,
)


class OrderViewSet(DokuViewSet):
    serializer_class = OrderSerializer
    required_permission = "orders.view"
    permission_map = {
        "create": "orders.create",
        "update": "orders.update",
        "partial_update": "orders.update",
        "transition": "orders.update",
        "fulfilment_create": "orders.update",
        "items_add": "orders.update",
        "complete": "orders.update",
    }
    queryset = Order.objects.all()

    def get_queryset(self):
        params = self.request.query_params
        return selectors.orders_for(
            self.business,
            status=params.get("status"),
            order_type=params.get("order_type"),
            customer=params.get("customer"),
            branch=params.get("branch"),
            start_date=params.get("start_date"),
            end_date=params.get("end_date"),
            search=params.get("search"),
        )

    def retrieve(self, request, *args, **kwargs):
        order = selectors.get_order(self.business, kwargs["pk"])
        return Response(OrderSerializer(order).data)

    def create(self, request, *args, **kwargs):
        serializer = OrderCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = services.create_order(
            business=self.business, created_by=request.user, **serializer.validated_data
        )
        return Response(
            OrderSerializer(selectors.get_order(self.business, order.pk)).data,
            status=status.HTTP_201_CREATED,
        )

    def partial_update(self, request, *args, **kwargs):
        order = self.get_object()
        serializer = OrderUpdateSerializer(order, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        order = services.update_order(order, **serializer.validated_data)
        return Response(OrderSerializer(order).data)

    def update(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    @action(detail=True, methods=["post"])
    def transition(self, request, pk=None):
        order = self.get_object()
        serializer = OrderTransitionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = services.transition_order(
            order,
            serializer.validated_data["new_status"],
            actor=request.user,
            notes=serializer.validated_data.get("notes", ""),
        )
        return Response(OrderSerializer(order).data)

    @action(detail=True, methods=["get"])
    def history(self, request, pk=None):
        order = self.get_object()
        history = OrderStatusHistory.objects.filter(order=order).order_by("created_at")
        return Response(OrderStatusHistorySerializer(history, many=True).data)

    @action(detail=True, methods=["get", "post"], url_path="fulfilment")
    def fulfilment(self, request, pk=None):
        if request.method == "GET":
            records = FulfilmentRecord.objects.filter(order_id=pk).order_by("-created_at")
            return Response(FulfilmentSerializer(records, many=True).data)
        order = self.get_object()
        serializer = FulfilmentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        services.record_fulfilment(order, actor=request.user, **serializer.validated_data)
        return Response(
            FulfilmentSerializer(order.fulfilments.order_by("-created_at"), many=True).data,
            status=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["post"], url_path="items")
    def items_add(self, request, pk=None):
        order = self.get_object()
        serializer = OrderItemAddSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        services.add_order_item(order, **serializer.validated_data)
        return Response(
            OrderSerializer(selectors.get_order(self.business, order.pk)).data
        )

    @action(detail=True, methods=["post"], url_path=r"items/(?P<item_id>[0-9a-f-]+)")
    def items_delete(self, request, pk=None, item_id=None):
        order = self.get_object()
        services.remove_order_item(order, item_id)
        return Response(
            OrderSerializer(selectors.get_order(self.business, order.pk)).data
        )

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        order = self.get_object()
        order = services.complete_order(
            order,
            actor=request.user,
            fulfilment_type=request.data.get("fulfilment_type", "Collection"),
        )
        return Response(OrderSerializer(order).data)
