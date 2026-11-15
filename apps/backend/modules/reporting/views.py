"""Read-only report views: delegate to selectors, respond."""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from doku_platform.api.permissions import IsBusinessMember
from doku_platform.api.views import DokuMixin
from modules.reporting import selectors
from modules.reporting.serializers import ReportQuerySerializer


class BaseReportView(DokuMixin, APIView):
    required_permission = "reports.view"
    permission_classes = [IsBusinessMember]
    serializer_class = ReportQuerySerializer

    def _validated(self, request):
        serializer = self.serializer_class(data=request.query_params)
        serializer.is_valid(raise_exception=True)
        return serializer.validated_data


class DailySalesReportView(BaseReportView):
    def get(self, request):
        data = self._validated(request)
        branch_id = data.get("branch_id")
        rows = selectors.daily_sales(
            self.business,
            start_date=data.get("start_date"),
            end_date=data.get("end_date"),
            branch_id=branch_id,
        )
        breakdown = selectors.daily_sales_payment_breakdown(
            self.business,
            start_date=data.get("start_date"),
            end_date=data.get("end_date"),
            branch_id=branch_id,
        )
        return Response(
            {
                "success": True,
                "data": {"rows": rows, "payment_method_breakdown": breakdown},
                "meta": {"range": {
                    "start_date": data.get("start_date"),
                    "end_date": data.get("end_date"),
                }},
            },
            status=status.HTTP_200_OK,
        )


class InventorySummaryReportView(BaseReportView):
    def get(self, request):
        data = self._validated(request)
        summary = selectors.inventory_summary(
            self.business, branch_id=data.get("branch_id")
        )
        return Response(
            {"success": True, "data": summary}, status=status.HTTP_200_OK
        )


class PrintingJobsReportView(BaseReportView):
    def get(self, request):
        data = self._validated(request)
        summary = selectors.printing_jobs_report(
            self.business,
            start_date=data.get("start_date"),
            end_date=data.get("end_date"),
        )
        return Response(
            {"success": True, "data": summary}, status=status.HTTP_200_OK
        )


class CashSummaryReportView(BaseReportView):
    def get(self, request):
        data = self._validated(request)
        summary = selectors.cash_summary(
            self.business,
            start_date=data.get("start_date"),
            end_date=data.get("end_date"),
            branch_id=data.get("branch_id"),
        )
        return Response(
            {"success": True, "data": summary}, status=status.HTTP_200_OK
        )


class CustomerBalancesReportView(BaseReportView):
    def get(self, request):
        data = self._validated(request)
        rows = selectors.customer_balances(self.business, branch_id=data.get("branch_id"))
        return Response(
            {"success": True, "data": {"customers": rows}},
            status=status.HTTP_200_OK,
        )


class SalesSummaryReportView(BaseReportView):
    def get(self, request):
        data = self._validated(request)
        summary = selectors.sales_summary(
            self.business,
            start_date=data.get("start_date"),
            end_date=data.get("end_date"),
        )
        return Response(
            {"success": True, "data": summary}, status=status.HTTP_200_OK
        )
