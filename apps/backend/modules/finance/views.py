"""Finance API views. Views stay thin: validate input, delegate, respond."""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.api.views import DokuReadOnlyViewSet, DokuViewSet
from modules.finance import selectors, services
from modules.finance.models import Account, Expense, Journal, Payable, Receivable
from modules.finance.serializers import (
    AccountSerializer,
    AsOfQuerySerializer,
    DateRangeQuerySerializer,
    ExpensePaymentSerializer,
    ExpenseSerializer,
    JournalCreateSerializer,
    JournalFilterSerializer,
    JournalSerializer,
    PayableSerializer,
    ReceivableSerializer,
)


def _business(view):
    """Resolve the active business header into a Business instance."""
    from modules.organisation.selectors import get_business

    business = get_business(view.business_context.business_id)
    if business is None:
        raise DokuAPIError(
            "The active business was not found.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
        )
    return business


class AccountViewSet(DokuViewSet):
    """Chart of accounts. Accounts are archived by status, never deleted."""

    serializer_class = AccountSerializer
    required_permission = "finance.view"
    permission_map = {
        "create": "finance.manage_accounts",
        "update": "finance.manage_accounts",
        "partial_update": "finance.manage_accounts",
        "destroy": "finance.manage_accounts",
    }
    queryset = Account.objects.all()

    def get_queryset(self):
        queryset = Account.objects.filter(
            business_id=self.business_context.business_id
        ).select_related("parent_account")
        status_filter = self.request.query_params.get("status")
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        return queryset.order_by("account_code")

    def perform_create(self, serializer):
        serializer.instance = services.create_account(
            business=_business(self), **serializer.validated_data
        )

    def perform_update(self, serializer):
        services.update_account(account=serializer.instance, **serializer.validated_data)

    def destroy(self, request, *args, **kwargs):
        raise DokuAPIError(
            "Accounts are archived by status and cannot be deleted.",
            code=ErrorCode.METHOD_NOT_ALLOWED,
            status_code=405,
        )


class ExpenseViewSet(DokuViewSet):
    """Expenses: create, edit drafts, submit, take payment and post."""

    serializer_class = ExpenseSerializer
    required_permission = "finance.view"
    permission_map = {
        "create": "finance.record_expense",
        "update": "finance.record_expense",
        "partial_update": "finance.record_expense",
        "submit": "finance.record_expense",
        "pay": "finance.post",
        "destroy": "finance.record_expense",
    }
    queryset = Expense.objects.all()

    def get_queryset(self):
        return selectors.list_expenses(
            self.business_context.business_id,
            status=self.request.query_params.get("status"),
            payment_status=self.request.query_params.get("payment_status"),
        )

    def perform_create(self, serializer):
        serializer.instance = services.create_expense(
            business=_business(self),
            recorded_by=self.request.user,
            **serializer.validated_data,
        )

    def perform_update(self, serializer):
        services.update_expense(expense=serializer.instance, **serializer.validated_data)

    def destroy(self, request, *args, **kwargs):
        services.delete_expense(expense=self.get_object())
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=["post"])
    def submit(self, request, pk=None):
        expense = services.submit_expense(expense=self.get_object(), actor=request.user)
        return Response(self.get_serializer(expense).data)

    @action(detail=True, methods=["post"])
    def pay(self, request, pk=None):
        payload = ExpensePaymentSerializer(data=request.data)
        payload.is_valid(raise_exception=True)
        expense = services.pay_expense(
            expense=self.get_object(),
            actor=request.user,
            payment_reference=payload.validated_data.get("payment_reference", ""),
        )
        return Response(self.get_serializer(expense).data)


class JournalViewSet(DokuViewSet):
    """Journals are append-only: list, create a draft, and post it."""

    serializer_class = JournalSerializer
    required_permission = "finance.view"
    permission_map = {
        "create": "finance.post_journal",
        "post": "finance.post",
    }
    queryset = Journal.objects.all()
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        filters = JournalFilterSerializer(data=self.request.query_params)
        filters.is_valid(raise_exception=True)
        return selectors.list_journals(
            self.business_context.business_id, **filters.validated_data
        )

    def create(self, request, *args, **kwargs):
        payload = JournalCreateSerializer(data=request.data)
        payload.is_valid(raise_exception=True)
        journal = services.create_draft_journal(
            business=_business(self), **payload.validated_data
        )
        return Response(
            JournalSerializer(journal, context=self.get_serializer_context()).data,
            status=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["post"])
    def post(self, request, pk=None):
        journal = services.post_draft_journal(journal=self.get_object(), actor=request.user)
        return Response(self.get_serializer(journal).data)


class ReceivableViewSet(DokuReadOnlyViewSet):
    serializer_class = ReceivableSerializer
    required_permission = "finance.view"
    queryset = Receivable.objects.all()

    def get_queryset(self):
        return selectors.list_receivables(
            self.business_context.business_id,
            status=self.request.query_params.get("status"),
            customer_id=self.request.query_params.get("customer"),
        )


class PayableViewSet(DokuReadOnlyViewSet):
    serializer_class = PayableSerializer
    required_permission = "finance.view"
    queryset = Payable.objects.all()

    def get_queryset(self):
        return selectors.list_payables(
            self.business_context.business_id,
            status=self.request.query_params.get("status"),
            supplier_id=self.request.query_params.get("supplier"),
        )


class FinanceOverviewView(DokuViewSet):
    """Single dashboard aggregate for the finance home screen."""

    serializer_class = AccountSerializer
    required_permission = "finance.view"
    queryset = Account.objects.none()

    def list(self, request, *args, **kwargs):
        return Response(selectors.finance_overview(_business(self)))


class FinanceReportViewSet(DokuViewSet):
    """Read-only financial reports over posted records."""

    serializer_class = DateRangeQuerySerializer
    required_permission = "finance.view_reports"
    queryset = Account.objects.none()

    @action(detail=False, methods=["get"], url_path="profit-and-loss")
    def profit_and_loss(self, request):
        query = DateRangeQuerySerializer(data=request.query_params)
        query.is_valid(raise_exception=True)
        return Response(
            selectors.profit_and_loss(
                _business(self),
                query.validated_data["start_date"],
                query.validated_data["end_date"],
            )
        )

    @action(detail=False, methods=["get"], url_path="balance-sheet")
    def balance_sheet(self, request):
        query = AsOfQuerySerializer(data=request.query_params)
        query.is_valid(raise_exception=True)
        return Response(selectors.balance_sheet(_business(self), **query.validated_data))

    @action(detail=False, methods=["get"], url_path="cash-summary")
    def cash_summary(self, request):
        query = DateRangeQuerySerializer(data=request.query_params)
        query.is_valid(raise_exception=True)
        return Response(
            selectors.cash_summary(
                _business(self),
                query.validated_data["start_date"],
                query.validated_data["end_date"],
            )
        )
