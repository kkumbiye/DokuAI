"""URL routing for the reporting module (mounted under /api/v1/reports/).

Endpoints are flat read-only aggregates, not CRUD viewsets.
"""

from django.urls import path

from modules.reporting.views import (
    CashSummaryReportView,
    CustomerBalancesReportView,
    DailySalesReportView,
    InventorySummaryReportView,
    PrintingJobsReportView,
    SalesSummaryReportView,
)

urlpatterns = [
    path(
        "daily-sales/",
        DailySalesReportView.as_view(),
        name="report-daily-sales",
    ),
    path(
        "inventory-summary/",
        InventorySummaryReportView.as_view(),
        name="report-inventory-summary",
    ),
    path(
        "printing-jobs/",
        PrintingJobsReportView.as_view(),
        name="report-printing-jobs",
    ),
    path(
        "cash-summary/",
        CashSummaryReportView.as_view(),
        name="report-cash-summary",
    ),
    path(
        "customer-balances/",
        CustomerBalancesReportView.as_view(),
        name="report-customer-balances",
    ),
    path(
        "sales-summary/",
        SalesSummaryReportView.as_view(),
        name="report-sales-summary",
    ),
]
