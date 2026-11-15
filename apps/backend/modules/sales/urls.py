"""URL routing for the sales module (mounted under /api/v1/sales/ and /api/v1/refunds/)."""

from rest_framework.routers import DefaultRouter

from modules.sales.views import RefundViewSet, SaleViewSet

router = DefaultRouter()
router.register("sales", SaleViewSet, basename="sale")
router.register("refunds", RefundViewSet, basename="refund")

urlpatterns = router.urls
