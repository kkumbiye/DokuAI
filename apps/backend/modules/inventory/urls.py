"""URL routes for the inventory module, mounted under /api/v1/."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from modules.inventory.views import (
    InventoryValuationView,
    StockAdjustmentViewSet,
    StockBalanceViewSet,
    StockLocationViewSet,
    StockMovementViewSet,
    StocktakeViewSet,
)

router = DefaultRouter()
router.register("stock-locations", StockLocationViewSet, basename="stock-location")
router.register("stock-balances", StockBalanceViewSet, basename="stock-balance")
router.register("stock-movements", StockMovementViewSet, basename="stock-movement")
router.register("adjustments", StockAdjustmentViewSet, basename="stock-adjustment")
router.register("stocktakes", StocktakeViewSet, basename="stocktake")

urlpatterns = [
    path("inventory/valuation/", InventoryValuationView.as_view(), name="inventory-valuation"),
    path("inventory/", include(router.urls)),
]
