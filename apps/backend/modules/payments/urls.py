"""URL routing for the payments module (mounted under /api/v1/payments/)."""

from rest_framework.routers import DefaultRouter

from modules.payments.views import CashSessionViewSet, PaymentViewSet

router = DefaultRouter()
router.register("payments", PaymentViewSet, basename="payment")
router.register("cash-sessions", CashSessionViewSet, basename="cash-session")

urlpatterns = router.urls
