"""Finance module tests: chart of accounts, journals, reversals and reports."""

from datetime import date
from decimal import Decimal

import pytest
from django.utils import timezone

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from modules.finance import selectors, services
from modules.finance.models import Account, FinancialPeriod, Journal
from modules.organisation.models import Business


@pytest.fixture
def business(db):
    return Business.objects.create(name="Konedobu Stationery & Print")


def _journal_lines(debit_code="1000", credit_code="4000", amount="500.00"):
    return [
        {"account": debit_code, "debit": Decimal(amount), "description": "Test debit"},
        {"account": credit_code, "credit": Decimal(amount), "description": "Test credit"},
    ]


@pytest.mark.django_db
def test_default_chart_of_accounts_is_idempotent(business):
    services.ensure_default_chart_of_accounts(business=business)
    first_count = Account.objects.filter(business=business).count()
    services.ensure_default_chart_of_accounts(business=business)

    assert first_count == 20
    assert Account.objects.filter(business=business).count() == first_count
    assert Account.objects.filter(business=business, account_code="1000").count() == 1

    cash = services.account_by_code(business=business, code="1000")
    assert cash.account_name == "Cash on Hand"
    assert cash.account_type == Account.AccountType.ASSET
    assert Account.objects.get(business=business, account_code="1100").is_control_account is True
    assert Account.objects.get(business=business, account_code="2000").is_control_account is True


@pytest.mark.django_db
def test_unbalanced_journal_is_rejected(business):
    services.ensure_default_chart_of_accounts(business=business)

    with pytest.raises(DokuAPIError) as excinfo:
        services.post_journal(
            business=business,
            journal_type=Journal.JournalType.ADJUSTMENT,
            transaction_date=date(2026, 11, 13),
            description="Unbalanced entry",
            lines=[
                {"account": "1000", "debit": Decimal("100.00")},
                {"account": "4000", "credit": Decimal("90.00")},
            ],
        )

    error = excinfo.value
    assert error.api_code == ErrorCode.UNBALANCED_JOURNAL
    assert error.status_code == 409
    assert error.details["total_debit"] == "100.00"
    assert error.details["total_credit"] == "90.00"
    assert Journal.objects.filter(business=business).count() == 0


@pytest.mark.django_db
def test_balanced_journal_posts_and_is_immutable(business):
    services.ensure_default_chart_of_accounts(business=business)

    journal = services.post_journal(
        business=business,
        journal_type=Journal.JournalType.SALE,
        transaction_date=date(2026, 11, 13),
        description="Counter sale",
        lines=_journal_lines(),
    )

    assert journal.status == Journal.Status.POSTED
    assert journal.posted_at is not None
    assert journal.journal_number.startswith("JV-2026-")
    assert journal.lines.count() == 2
    assert journal.total_debit == Decimal("500.00")
    assert journal.total_credit == Decimal("500.00")

    # Posted journals expose no update, delete or edit path.
    from modules.finance.views import JournalViewSet

    assert "put" not in JournalViewSet.http_method_names
    assert "patch" not in JournalViewSet.http_method_names
    assert "delete" not in JournalViewSet.http_method_names


@pytest.mark.django_db
def test_reversing_creates_a_mirrored_journal(business):
    services.ensure_default_chart_of_accounts(business=business)
    journal = services.post_journal(
        business=business,
        journal_type=Journal.JournalType.SALE,
        transaction_date=date(2026, 11, 13),
        description="Sale to reverse",
        lines=_journal_lines(debit_code="1100", credit_code="4000", amount="240.00"),
    )

    reversal = services.reverse_journal(journal=journal, actor=None, reason="Wrong customer")

    assert reversal.journal_type == Journal.JournalType.REVERSAL
    assert reversal.source_type == "journal"
    assert reversal.source_id == journal.pk
    assert reversal.total_debit == Decimal("240.00")

    mirrored = {
        line.account.account_code: line for line in reversal.lines.select_related("account")
    }
    assert mirrored["4000"].debit_amount == Decimal("240.00")
    assert mirrored["4000"].credit_amount == Decimal("0.00")
    assert mirrored["1100"].credit_amount == Decimal("240.00")
    assert mirrored["1100"].debit_amount == Decimal("0.00")

    journal.refresh_from_db()
    assert journal.status == Journal.Status.REVERSED
    assert journal.reversed_by_id == reversal.pk

    # The original amounts are untouched, and the pair nets to zero.
    original = journal.lines.get(account__account_code="1100")
    assert original.debit_amount == Decimal("240.00")
    # Reversal is dated at post time (today); use a range that covers both entries.
    trial = selectors.trial_balance(business, date(2026, 11, 1), timezone.localdate())
    assert trial["total_debit"] == "480.00"
    assert trial["total_credit"] == "480.00"
    assert trial["is_balanced"] is True
    balances = {line["account_code"]: line["balance"] for line in trial["lines"]}
    assert balances["1100"] == "0.00"
    assert balances["4000"] == "0.00"


@pytest.mark.django_db
def test_profit_and_loss_nets_to_expected_figure(business):
    services.ensure_default_chart_of_accounts(business=business)

    services.post_journal(
        business=business,
        journal_type=Journal.JournalType.SALE,
        transaction_date=date(2026, 11, 10),
        description="Sale",
        lines=_journal_lines(debit_code="1000", credit_code="4000", amount="500.00"),
    )
    services.post_journal(
        business=business,
        journal_type=Journal.JournalType.EXPENSE,
        transaction_date=date(2026, 11, 12),
        description="Rent",
        lines=_journal_lines(debit_code="5100", credit_code="1000", amount="200.00"),
    )

    report = selectors.profit_and_loss(business, date(2026, 11, 1), date(2026, 11, 30))

    assert report["revenue_total"] == "500.00"
    assert report["expense_total"] == "200.00"
    assert report["net_profit"] == "300.00"
    assert [line["account_code"] for line in report["revenue"]] == ["4000"]
    assert [line["account_code"] for line in report["expense"]] == ["5100"]

    sheet = selectors.balance_sheet(business, date(2026, 11, 30))
    assert sheet["total_assets"] == "300.00"
    assert sheet["total_equity"] == "300.00"
    assert sheet["is_balanced"] is True

    cash = selectors.cash_summary(business, date(2026, 11, 1), date(2026, 11, 30))
    assert cash["receipts_total"] == "500.00"
    assert cash["payments_total"] == "200.00"
    assert cash["net_change"] == "300.00"
    assert cash["closing_balance"] == "300.00"


@pytest.mark.django_db
def test_posting_into_a_closed_period_is_rejected(business):
    services.ensure_default_chart_of_accounts(business=business)
    FinancialPeriod.objects.create(
        business=business,
        period_name="November 2026",
        start_date=date(2026, 11, 1),
        end_date=date(2026, 11, 30),
        status=FinancialPeriod.Status.CLOSED,
    )

    with pytest.raises(DokuAPIError) as excinfo:
        services.post_journal(
            business=business,
            journal_type=Journal.JournalType.ADJUSTMENT,
            transaction_date=date(2026, 11, 13),
            description="Closed period entry",
            lines=_journal_lines(),
        )

    assert excinfo.value.api_code == ErrorCode.FINANCIAL_PERIOD_CLOSED
    assert excinfo.value.status_code == 409
    assert Journal.objects.filter(business=business).count() == 0


@pytest.mark.django_db
def test_expense_posting_and_money_serialisation(business):
    from modules.finance.models import Expense
    from modules.finance.serializers import ExpenseSerializer, JournalSerializer

    services.ensure_default_chart_of_accounts(business=business)
    category = services.account_by_code(business=business, code="5100")
    expense = services.create_expense(
        business=business,
        category_account=category,
        description="Monthly rent",
        amount=Decimal("1200.00"),
        expense_date=date(2026, 11, 5),
    )

    journal = services.post_expense(business=business, expense=expense)
    expense.refresh_from_db()

    assert expense.status == Expense.Status.POSTED
    assert expense.journal_id == journal.pk
    assert journal.total_debit == Decimal("1200.00")

    payload = ExpenseSerializer(expense).data
    assert payload["amount"] == "1200.00"
    assert payload["journal_number"] == journal.journal_number
    assert payload["status"] == "posted"

    journal_payload = JournalSerializer(journal).data
    assert journal_payload["lines"][0]["debit_amount"] == "1200.00"
    assert journal_payload["lines"][1]["credit_amount"] == "1200.00"


@pytest.mark.django_db
def test_api_journal_draft_post_and_overview(business):
    from rest_framework.test import APIClient

    from modules.identity.models import BusinessMembership, User

    user = User.objects.create_superuser(
        username="finance-owner", email="finance-owner@example.com", password="secret12345"
    )
    BusinessMembership.objects.create(business=business, user=user)
    services.ensure_default_chart_of_accounts(business=business)

    client = APIClient()
    client.force_login(user)
    headers = {"HTTP_X_DOKU_BUSINESS_ID": str(business.id)}

    overview = client.get("/api/v1/finance/overview/", **headers)
    assert overview.status_code == 200
    assert overview.data["currency_code"] == "PGK"
    assert overview.data["cash_position"] == "0.00"

    created = client.post(
        "/api/v1/finance/journals/",
        {
            "journal_type": "adjustment",
            "transaction_date": "2026-11-13",
            "description": "API draft entry",
            "lines": [
                {"account": "1000", "debit": "25.00"},
                {"account": "4000", "credit": "25.00"},
            ],
        },
        format="json",
        **headers,
    )
    assert created.status_code == 201
    assert created.data["status"] == Journal.Status.DRAFT

    posted = client.post(f"/api/v1/finance/journals/{created.data['id']}/post/", **headers)
    assert posted.status_code == 200
    assert posted.data["status"] == Journal.Status.POSTED

    forbidden_delete = client.delete(f"/api/v1/finance/journals/{created.data['id']}/", **headers)
    assert forbidden_delete.status_code == 405

    report = client.get(
        "/api/v1/finance/reports/profit-and-loss/?start_date=2026-11-01&end_date=2026-11-30",
        **headers,
    )
    assert report.status_code == 200
    assert report.data["net_profit"] == "25.00"
