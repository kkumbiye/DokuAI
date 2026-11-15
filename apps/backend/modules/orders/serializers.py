"""Serializers for the orders module."""

from rest_framework import serializers

from modules.orders.models import FulfilmentRecord, Order, OrderItem, OrderStatusHistory


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True, default=None)
    service_name = serializers.CharField(source="service.name", read_only=True, default=None)

    class Meta:
        model = OrderItem
        fields = [
            "id", "product", "product_name", "service", "service_name",
            "description_snapshot", "quantity", "unit_price", "discount_amount",
            "tax_amount", "line_total", "line_number",
        ]
        read_only_fields = fields


class OrderSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.name", read_only=True)
    customer_name = serializers.CharField(source="customer.display_name", read_only=True)
    created_by_name = serializers.CharField(source="created_by.get_full_name", read_only=True)
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            "id", "order_number", "branch", "branch_name", "customer", "customer_name",
            "order_type", "order_status", "order_date", "required_date", "subtotal",
            "discount_total", "tax_total", "grand_total", "currency_code", "created_by",
            "created_by_name", "notes", "items", "created_at",
        ]
        read_only_fields = fields


class OrderLineInputSerializer(serializers.Serializer):
    product = serializers.UUIDField(required=False, allow_null=True)
    service = serializers.UUIDField(required=False, allow_null=True)
    quantity = serializers.DecimalField(max_digits=18, decimal_places=3)
    unit_price = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, allow_null=True
    )
    discount_amount = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, default="0.00"
    )
    tax_amount = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, default="0.00"
    )
    description = serializers.CharField(required=False, allow_blank=True, max_length=255)


class OrderCreateSerializer(serializers.ModelSerializer):
    lines = OrderLineInputSerializer(many=True)

    class Meta:
        model = Order
        fields = ["branch", "customer", "order_type", "order_date", "required_date", "notes", "lines"]

    def validate_lines(self, value):
        if not value:
            raise serializers.ValidationError("An order requires at least one line.")
        return value


class OrderUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["required_date", "notes", "order_type"]


class OrderTransitionSerializer(serializers.Serializer):
    new_status = serializers.ChoiceField(
        choices=["Draft", "Confirmed", "In Progress", "Ready", "Fulfilled", "Cancelled"]
    )
    notes = serializers.CharField(required=False, allow_blank=True)


class OrderItemAddSerializer(serializers.Serializer):
    product = serializers.UUIDField(required=False, allow_null=True)
    service = serializers.UUIDField(required=False, allow_null=True)
    quantity = serializers.DecimalField(max_digits=18, decimal_places=3)
    unit_price = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, allow_null=True
    )


class OrderStatusHistorySerializer(serializers.ModelSerializer):
    changed_by_name = serializers.CharField(source="changed_by.get_full_name", read_only=True)

    class Meta:
        model = OrderStatusHistory
        fields = ["id", "previous_status", "new_status", "changed_by", "changed_by_name",
                  "notes", "created_at"]
        read_only_fields = fields


class FulfilmentSerializer(serializers.ModelSerializer):
    completed_by_name = serializers.CharField(
        source="completed_by.get_full_name", read_only=True, default=None
    )

    class Meta:
        model = FulfilmentRecord
        fields = [
            "id", "fulfilment_type", "status", "completed_by", "completed_by_name",
            "completed_at", "notes", "created_at",
        ]
        read_only_fields = fields


class FulfilmentCreateSerializer(serializers.Serializer):
    fulfilment_type = serializers.ChoiceField(choices=["Collection", "Delivery", "Partial"])
    notes = serializers.CharField(required=False, allow_blank=True)
