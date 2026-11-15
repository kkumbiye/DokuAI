"""Serializers for the inventory domain.

Serializers validate shape only. Every rule and every write lives in
``modules.inventory.services``.
"""

from rest_framework import serializers

from modules.inventory.models import (
    StockAdjustment,
    StockAdjustmentItem,
    StockBalance,
    StockLocation,
    StockMovement,
    Stocktake,
    StocktakeItem,
)


class StockLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockLocation
        fields = [
            "id",
            "branch",
            "name",
            "location_code",
            "description",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class StockBalanceSerializer(serializers.ModelSerializer):
    """Read-only: balances are derived from the movement ledger."""

    product_name = serializers.CharField(source="product.name", read_only=True)
    stock_location_name = serializers.CharField(source="stock_location.name", read_only=True)
    location_code = serializers.CharField(source="stock_location.location_code", read_only=True)

    class Meta:
        model = StockBalance
        fields = [
            "id",
            "product",
            "product_name",
            "stock_location",
            "stock_location_name",
            "location_code",
            "quantity_on_hand",
            "quantity_reserved",
            "quantity_available",
            "updated_at",
        ]
        read_only_fields = fields


class StockMovementSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    stock_location_name = serializers.CharField(source="stock_location.name", read_only=True)
    movement_type_label = serializers.CharField(
        source="get_movement_type_display", read_only=True
    )
    performed_by_name = serializers.CharField(source="performed_by.display_name", read_only=True)

    class Meta:
        model = StockMovement
        fields = [
            "id",
            "product",
            "product_name",
            "stock_location",
            "stock_location_name",
            "movement_type",
            "movement_type_label",
            "quantity",
            "unit_cost",
            "source_type",
            "source_id",
            "reason",
            "performed_by",
            "performed_by_name",
            "created_at",
        ]
        read_only_fields = fields


class _ProductLocationAliasMixin:
    """Accept both the short API keys and the ``*_id`` aliases."""

    def _resolve_aliases(self, attrs, *, product_key="product", location_key="stock_location"):
        product = attrs.pop(product_key, None)
        product_alias = attrs.pop(f"{product_key}_id", None)
        location = attrs.pop(location_key, None)
        location_alias = attrs.pop(f"{location_key}_id", None)
        product = product or product_alias
        location = location or location_alias
        if product is None:
            raise serializers.ValidationError({product_key: "This field is required."})
        if location is None:
            raise serializers.ValidationError({location_key: "This field is required."})
        attrs[product_key] = product
        attrs[location_key] = location
        return attrs


class StockMovementCreateSerializer(_ProductLocationAliasMixin, serializers.Serializer):
    """Records a receipt through the inventory service."""

    product = serializers.UUIDField(required=False)
    product_id = serializers.UUIDField(required=False, write_only=True)
    location = serializers.UUIDField(required=False)
    stock_location_id = serializers.UUIDField(required=False, write_only=True)
    quantity = serializers.DecimalField(max_digits=18, decimal_places=3)
    unit_cost = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, allow_null=True
    )
    reason = serializers.CharField(required=False, allow_blank=True, default="")

    def validate(self, attrs):
        attrs = self._resolve_aliases(attrs, product_key="product", location_key="location")
        if attrs["quantity"] <= 0:
            raise serializers.ValidationError({"quantity": "Quantity must be greater than zero."})
        return attrs


class StockAdjustmentItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = StockAdjustmentItem
        fields = [
            "id",
            "product",
            "product_name",
            "expected_quantity",
            "counted_quantity",
            "variance",
        ]
        read_only_fields = fields


class StockAdjustmentSerializer(serializers.ModelSerializer):
    stock_location_name = serializers.CharField(source="stock_location.name", read_only=True)
    status_label = serializers.CharField(source="get_status_display", read_only=True)
    requested_by_name = serializers.CharField(source="requested_by.display_name", read_only=True)
    approved_by_name = serializers.CharField(source="approved_by.display_name", read_only=True)
    items = StockAdjustmentItemSerializer(many=True, read_only=True)

    class Meta:
        model = StockAdjustment
        fields = [
            "id",
            "adjustment_number",
            "branch",
            "stock_location",
            "stock_location_name",
            "reason",
            "status",
            "status_label",
            "requested_by",
            "requested_by_name",
            "approved_by",
            "approved_by_name",
            "approved_at",
            "items",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class StockAdjustmentItemInputSerializer(serializers.Serializer):
    product = serializers.UUIDField(required=False)
    product_id = serializers.UUIDField(required=False, write_only=True)
    expected_quantity = serializers.DecimalField(
        max_digits=18, decimal_places=3, required=False, allow_null=True
    )
    counted_quantity = serializers.DecimalField(max_digits=18, decimal_places=3)

    def validate(self, attrs):
        product = attrs.pop("product", None)
        product_alias = attrs.pop("product_id", None)
        product = product or product_alias
        if product is None:
            raise serializers.ValidationError({"product": "This field is required."})
        attrs["product"] = product
        return attrs


class StockAdjustmentCreateSerializer(serializers.Serializer):
    stock_location = serializers.UUIDField(required=False)
    stock_location_id = serializers.UUIDField(required=False, write_only=True)
    branch = serializers.UUIDField(required=False, allow_null=True)
    reason = serializers.CharField(required=False, allow_blank=True, default="")
    items = StockAdjustmentItemInputSerializer(many=True, required=False, default=list)

    def validate(self, attrs):
        location = attrs.pop("stock_location", None)
        location_alias = attrs.pop("stock_location_id", None)
        location = location or location_alias
        if location is None:
            raise serializers.ValidationError(
                {"stock_location": "This field is required."}
            )
        attrs["stock_location"] = location
        return attrs


class StockAdjustmentUpdateSerializer(serializers.Serializer):
    stock_location = serializers.UUIDField(required=False)
    branch = serializers.UUIDField(required=False, allow_null=True)
    reason = serializers.CharField(required=False, allow_blank=True)


class StocktakeItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = StocktakeItem
        fields = [
            "id",
            "product",
            "product_name",
            "expected_quantity",
            "counted_quantity",
            "variance",
        ]
        read_only_fields = fields


class StocktakeSerializer(serializers.ModelSerializer):
    stock_location_name = serializers.CharField(source="stock_location.name", read_only=True)
    status_label = serializers.CharField(source="get_status_display", read_only=True)
    started_by_name = serializers.CharField(source="started_by.display_name", read_only=True)
    completed_by_name = serializers.CharField(source="completed_by.display_name", read_only=True)
    items = StocktakeItemSerializer(many=True, read_only=True)

    class Meta:
        model = Stocktake
        fields = [
            "id",
            "stocktake_number",
            "branch",
            "stock_location",
            "stock_location_name",
            "status",
            "status_label",
            "started_by",
            "started_by_name",
            "completed_by",
            "completed_by_name",
            "started_at",
            "completed_at",
            "items",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class StocktakeCreateSerializer(serializers.Serializer):
    stock_location = serializers.UUIDField(required=False)
    stock_location_id = serializers.UUIDField(required=False, write_only=True)

    def validate(self, attrs):
        location = attrs.pop("stock_location", None)
        location_alias = attrs.pop("stock_location_id", None)
        location = location or location_alias
        if location is None:
            raise serializers.ValidationError(
                {"stock_location": "This field is required."}
            )
        attrs["stock_location"] = location
        return attrs


class StocktakeCountSerializer(serializers.Serializer):
    product = serializers.UUIDField(required=False)
    product_id = serializers.UUIDField(required=False, write_only=True)
    counted_quantity = serializers.DecimalField(max_digits=18, decimal_places=3)

    def validate(self, attrs):
        product = attrs.pop("product", None)
        product_alias = attrs.pop("product_id", None)
        product = product or product_alias
        if product is None:
            raise serializers.ValidationError({"product": "This field is required."})
        attrs["product"] = product
        return attrs


class StocktakeCompleteSerializer(serializers.Serializer):
    items = StocktakeCountSerializer(many=True, allow_empty=False)
