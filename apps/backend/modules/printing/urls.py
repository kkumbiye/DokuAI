"""URL routing for the printing module (mounted under /api/v1/printing/)."""

from rest_framework.routers import DefaultRouter

from modules.printing.views import PrintingJobViewSet, PrintingQuotationViewSet

router = DefaultRouter()
router.register("jobs", PrintingJobViewSet, basename="printing-job")
router.register("quotations", PrintingQuotationViewSet, basename="printing-quotation")

urlpatterns = router.urls
