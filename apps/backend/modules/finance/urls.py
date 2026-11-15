"""URL routes for the finance module, mounted under ``/api/v1/finance/``."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from modules.finance.views import (
    AccountViewSet,
    ExpenseViewSet,
    FinanceOverviewView,
    FinanceReportViewSet,
    JournalViewSet,
    PayableViewSet,
    ReceivableViewSet,
)

router = DefaultRouter()
router.register("accounts", AccountViewSet, basename="finance-account")
router.register("expenses", ExpenseViewSet, basename="finance-expense")
router.register("journals", JournalViewSet, basename="finance-journal")
router.register("receivables", ReceivableViewSet, basename="finance-receivable")
router.register("payables", PayableViewSet, basename="finance-payable")
router.register("reports", FinanceReportViewSet, basename="finance-report")
router.register("overview", FinanceOverviewView, basename="finance-overview")

urlpatterns = [path("finance/", include(router.urls))]
