"""Serializers for the procurement module."""

from rest_framework import serializers

from modules.procurement.models import (
    GoodsReceipt,
    GoodsReceiptItem,
    PurchaseOrder,
    PurchaseOrderItem,
    PurchaseRequest,
)


class PurchaseOrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True, default=None)

    class Meta:
        model = PurchaseOrderItem
        fields = [
            "id", "product", "product_name", "description_snapshot", "quantity_ordered",
            "unit_cost", "line_total", "quantity_received", "created_at",
        ]
        read_only_fields = fields


class PurchaseOrderSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.name", read_only=True)
    supplier_name = serializers.CharField(source="supplier.name", read_only=True)
    created_by_name = serializers.CharField(source="created_by.get_full_name", read_only=True)
    approved_by_name = serializers.CharField(
        source="approved_by.get_full_name", read_only=True, default=None
    )
    items = PurchaseOrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = PurchaseOrder
        fields = [
            "id", "purchase_order_number", "branch", "branch_name", "supplier",
            "supplier_name", "order_date", "expected_delivery_date", "status", "subtotal",
            "tax_total", "grand_total", "currency_code", "created_by", "created_by_name",
            "approved_by", "approved_by_name", "notes", "items", "created_at",
        ]
        read_only_fields = fields


class PurchaseOrderLineInputSerializer(serializers.Serializer):
    product = serializers.UUIDField()
    quantity_ordered = serializers.DecimalField(max_digits=18, decimal_places=3)
    unit_cost = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, allow_null=True
    )
    description = serializers.CharField(required=False, allow_blank=True, max_length=255)


class PurchaseOrderCreateSerializer(serializers.Serializer):
    branch = serializers.UUIDField()
    supplier = serializers.UUIDField()
    order_date = serializers.DateField(required=False)
    expected_delivery_date = serializers.DateField(required=False, allow_null=True)
    tax_total = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, default="0.00"
    )
    notes = serializers.CharField(required=False, allow_blank=True)
    lines = PurchaseOrderLineInputSerializer(many=True)

    def validate_lines(self, value):
        if not value:
            raise serializers.ValidationError("A purchase order requires at least one line.")
        return value


class PurchaseOrderUpdateSerializer(serializers.Serializer):
    expected_delivery_date = serializers.DateField(required=False, allow_null=True)
    tax_total = serializers.DecimalField(max_digits=18, decimal_places=2, required=False)
    notes = serializers.CharField(required=False, allow_blank=True)


class PurchaseRequestSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.name", read_only=True)
    requested_by_name = serializers.CharField(source="requested_by.get_full_name", read_only=True)

    class Meta:
        model = PurchaseRequest
        fields = [
            "id", "request_number", "branch", "branch_name", "requested_by",
            "requested_by_name", "reason", "request_status", "created_at",
        ]
        read_only_fields = fields


class PurchaseRequestCreateSerializer(serializers.Serializer):
    branch = serializers.UUIDField()
    reason = serializers.CharField(required=False, allow_blank=True)


class GoodsReceiptItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = GoodsReceiptItem
        fields = [
            "id", "purchase_order_item", "quantity_received", "quantity_accepted",
            "quantity_rejected", "notes",
        ]
        read_only_fields = fields


class GoodsReceiptItemInputSerializer(serializers.Serializer):
    purchase_order_item = serializers.UUIDField()
    quantity_received = serializers.DecimalField(max_digits=18, decimal_places=3)
    quantity_accepted = serializers.DecimalField(
        max_digits=18, decimal_places=3, required=False
    )
    quantity_rejected = serializers.DecimalField(
        max_digits=18, decimal_places=3, required=False
    )
    notes = serializers.CharField(required=False, allow_blank=True)


class GoodsReceiptSerializer(serializers.ModelSerializer):
    purchase_order_number = serializers.CharField(
        source="purchase_order.purchase_order_number", read_only=True
    )
    received_by_name = serializers.CharField(
        source="received_by.get_full_name", read_only=True
    )
    items = GoodsReceiptItemSerializer(many=True, read_only=True)

    class Meta:
        model = GoodsReceipt
        fields = [
            "id", "purchase_order", "purchase_order_number", "receipt_number", "received_by",
            "received_by_name", "received_at", "status", "notes", "items",
        ]
        read_only_fields = fields


class GoodsReceiptCreateSerializer(serializers.Serializer):
    purchase_order = serializers.UUIDField()
    lines = GoodsReceiptItemInputSerializer(many=True)
    notes = serializers.CharField(required=False, allow_blank=True)

    def validate_lines(self, value):
        if not value:
            raise serializers.ValidationError("A goods receipt requires at least one line.")
        return value
