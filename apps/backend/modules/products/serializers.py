"""Serializers for the product and service catalogue."""

from decimal import Decimal

from rest_framework import serializers

from modules.products.models import Product, ProductBarcode, ProductCategory, Service


class ProductCategorySerializer(serializers.ModelSerializer):
    full_path = serializers.CharField(read_only=True)

    class Meta:
        model = ProductCategory
        fields = [
            "id",
            "parent",
            "name",
            "description",
            "full_path",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.SerializerMethodField()
    purchase_cost = serializers.DecimalField(
        max_digits=18, decimal_places=2, min_value=Decimal("0.00"), required=False
    )
    selling_price = serializers.DecimalField(
        max_digits=18, decimal_places=2, min_value=Decimal("0.00"), required=False
    )
    reorder_level = serializers.DecimalField(
        max_digits=18, decimal_places=3, min_value=Decimal("0.000"), required=False
    )

    class Meta:
        model = Product
        fields = [
            "id",
            "category",
            "category_name",
            "sku",
            "barcode",
            "name",
            "description",
            "unit_of_measure",
            "purchase_cost",
            "selling_price",
            "currency_code",
            "track_inventory",
            "reorder_level",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def get_category_name(self, obj):
        return obj.category.name if obj.category_id else None


class ProductBarcodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductBarcode
        fields = [
            "id",
            "product",
            "barcode_value",
            "barcode_type",
            "is_primary",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class ServiceSerializer(serializers.ModelSerializer):
    category_name = serializers.SerializerMethodField()
    standard_price = serializers.DecimalField(
        max_digits=18, decimal_places=2, min_value=Decimal("0.00"), required=False
    )

    class Meta:
        model = Service
        fields = [
            "id",
            "category",
            "category_name",
            "service_code",
            "name",
            "description",
            "standard_price",
            "currency_code",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def get_category_name(self, obj):
        return obj.category.name if obj.category_id else None
