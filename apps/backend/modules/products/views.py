"""Product catalogue API views."""

import uuid

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from doku_platform.api.exceptions import BusinessContextRequired, DokuAPIError, ErrorCode
from doku_platform.api.permissions import HasPermissionCode
from doku_platform.api.views import DokuViewSet
from modules.products import selectors, services
from modules.products.models import Product, ProductCategory
from modules.products.serializers import (
    ProductCategorySerializer,
    ProductSerializer,
)


def _parse_uuid(value):
    try:
        return uuid.UUID(str(value))
    except (TypeError, ValueError):
        return None


class ProductViewSet(DokuViewSet):
    serializer_class = ProductSerializer
    required_permission = "products.view"
    permission_map = {
        "create": "products.create",
        "partial_update": "products.update",
        "update": "products.update",
    }
    queryset = Product.objects.all()
    http_method_names = ["get", "post", "patch", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        category_id = None
        if params.get("category"):
            category_id = _parse_uuid(params["category"])
            if category_id is None:
                raise DokuAPIError(
                    "The category filter must be a valid identifier.",
                    code=ErrorCode.VALIDATION_ERROR,
                    status_code=400,
                )
        low_stock = str(params.get("low_stock", "")).strip().lower() in {
            "1",
            "true",
            "yes",
        }
        return selectors.list_products(
            self.business,
            search=params.get("search"),
            category_id=category_id,
            status=params.get("status"),
            low_stock=low_stock,
        )

    def perform_create(self, serializer):
        serializer.instance = services.create_product(
            business=self.business, **serializer.validated_data
        )

    def perform_update(self, serializer):
        serializer.instance = services.update_product(
            serializer.instance, **serializer.validated_data
        )


class ProductCategoryViewSet(DokuViewSet):
    serializer_class = ProductCategorySerializer
    required_permission = "products.view"
    permission_map = {
        "create": "products.create",
        "partial_update": "products.update",
        "update": "products.update",
    }
    queryset = ProductCategory.objects.all()
    http_method_names = ["get", "post", "patch", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.list_categories(
            self.business,
            search=params.get("search"),
            status=params.get("status"),
        )

    def perform_create(self, serializer):
        serializer.instance = services.create_category(
            business=self.business, **serializer.validated_data
        )

    def perform_update(self, serializer):
        serializer.instance = services.update_category(
            serializer.instance, **serializer.validated_data
        )


class ProductByBarcodeView(APIView):
    """Resolve a product by barcode without knowing its identifier."""

    permission_classes = [IsAuthenticated, HasPermissionCode]
    required_permission = "products.view"

    def get(self, request, barcode):
        context = getattr(request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()
        product = services.find_by_barcode(context.business_id, barcode)
        if product is None:
            raise DokuAPIError(
                "No product matches this barcode.",
                code=ErrorCode.NOT_FOUND,
                status_code=404,
                details={"barcode": barcode},
            )
        return Response(ProductSerializer(product).data, status=status.HTTP_200_OK)
