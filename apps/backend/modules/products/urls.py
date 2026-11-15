from django.urls import include, path
from rest_framework.routers import DefaultRouter

from modules.products.views import (
    ProductByBarcodeView,
    ProductCategoryViewSet,
    ProductViewSet,
)

router = DefaultRouter()
router.register("products", ProductViewSet, basename="product")
router.register("product-categories", ProductCategoryViewSet, basename="product-category")

urlpatterns = [
    path(
        "products/barcode/<str:barcode>/",
        ProductByBarcodeView.as_view(),
        name="product-by-barcode",
    ),
    path("", include(router.urls)),
]
