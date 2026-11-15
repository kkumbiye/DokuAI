"""Read-side queries and financial reports for the finance domain.

Every figure is derived from posted (or reversed) journal lines. Drafts never
affect a report. Money is returned as two-decimal strings so the API stays
lossless (ADR-014).
"""

from decimal import Decimal

from django.db.models import Count, Sum
from django.utils import timezone

from doku_platform.core.money import ZERO, money
from modules.finance.models import Account, Journal, JournalLine, Payable, Receivable

#: Reversed journals stay in the ledger: the reversal journal offsets them.
LEDGER_STATUSES = (Journal.Status.POSTED, Journal.Status.REVERSED)

CASH_ACCOUNT_CODES = ("1000", "1010")
RECEIVABLE_ACCOUNT_CODE = "1100"
PAYABLE_ACCOUNT_CODE = "2000"


def _as_str(value) -> str:
    return format(money(value), "f")


def _ledger_rows(business, start=None, end=None, account_types=None, account_codes=None):
    queryset = JournalLine.objects.filter(
        journal__business=business, journal__status__in=LEDGER_STATUSES
    )
    if start is not None:
        queryset = queryset.filter(journal__transaction_date__gte=start)
    if end is not None:
        queryset = queryset.filter(journal__transaction_date__lte=end)
    if account_types is not None:
        queryset = queryset.filter(account__account_type__in=account_types)
    if account_codes is not None:
        queryset = queryset.filter(account__account_code__in=account_codes)
    return (
        queryset.values(
            "account_id",
            "account__account_code",
            "account__account_name",
            "account__account_type",
        )
        .annotate(total_debit=Sum("debit_amount"), total_credit=Sum("credit_amount"))
        .order_by("account__account_code")
    )


def _row_values(row):
    debit = money(row["total_debit"] or ZERO)
    credit = money(row["total_credit"] or ZERO)
    return debit, credit


def _period(start, end) -> dict:
    return {
        "start_date": start.isoformat() if start else None,
        "end_date": end.isoformat() if end else None,
    }


def trial_balance(business, start=None, end=None) -> dict:
    """Debit/credit totals per account for the period."""
    lines = []
    total_debit = ZERO
    total_credit = ZERO
    for row in _ledger_rows(business, start, end):
        debit, credit = _row_values(row)
        total_debit += debit
        total_credit += credit
        lines.append(
            {
                "account_id": str(row["account_id"]),
                "account_code": row["account__account_code"],
                "account_name": row["account__account_name"],
                "account_type": row["account__account_type"],
                "debit": _as_str(debit),
                "credit": _as_str(credit),
                "balance": _as_str(debit - credit),
            }
        )
    total_debit = money(total_debit)
    total_credit = money(total_credit)
    return {
        **_period(start, end),
        "lines": lines,
        "total_debit": _as_str(total_debit),
        "total_credit": _as_str(total_credit),
        "is_balanced": total_debit == total_credit,
    }


def profit_and_loss(business, start=None, end=None) -> dict:
    """Revenue and expense activity, netted into profit for the period."""
    revenue_lines = []
    expense_lines = []
    revenue_total = ZERO
    expense_total = ZERO

    for row in _ledger_rows(
        business,
        start,
        end,
        account_types=[Account.AccountType.REVENUE, Account.AccountType.EXPENSE],
    ):
        debit, credit = _row_values(row)
        if row["account__account_type"] == Account.AccountType.REVENUE:
            balance = money(credit - debit)
            revenue_total += balance
            bucket = revenue_lines
        else:
            balance = money(debit - credit)
            expense_total += balance
            bucket = expense_lines
        bucket.append(
            {
                "account_id": str(row["account_id"]),
                "account_code": row["account__account_code"],
                "account_name": row["account__account_name"],
                "amount": _as_str(balance),
            }
        )

    revenue_total = money(revenue_total)
    expense_total = money(expense_total)
    return {
        **_period(start, end),
        "revenue": revenue_lines,
        "expense": expense_lines,
        "revenue_total": _as_str(revenue_total),
        "expense_total": _as_str(expense_total),
        "net_profit": _as_str(revenue_total - expense_total),
    }


def balance_sheet(business, as_of=None) -> dict:
    """Assets, liabilities and equity as at a date, including current earnings."""
    assets = []
    liabilities = []
    equity = []
    totals = {
        Account.AccountType.ASSET: ZERO,
        Account.AccountType.LIABILITY: ZERO,
        Account.AccountType.EQUITY: ZERO,
    }
    revenue_total = ZERO
    expense_total = ZERO

    for row in _ledger_rows(
        business,
        end=as_of,
        account_types=[
            Account.AccountType.ASSET,
            Account.AccountType.LIABILITY,
            Account.AccountType.EQUITY,
            Account.AccountType.REVENUE,
            Account.AccountType.EXPENSE,
        ],
    ):
        debit, credit = _row_values(row)
        account_type = row["account__account_type"]
        if account_type == Account.AccountType.ASSET:
            balance = money(debit - credit)
            assets.append(_sheet_line(row, balance))
            totals[Account.AccountType.ASSET] += balance
        elif account_type == Account.AccountType.LIABILITY:
            balance = money(credit - debit)
            liabilities.append(_sheet_line(row, balance))
            totals[Account.AccountType.LIABILITY] += balance
        elif account_type == Account.AccountType.EQUITY:
            balance = money(credit - debit)
            equity.append(_sheet_line(row, balance))
            totals[Account.AccountType.EQUITY] += balance
        elif account_type == Account.AccountType.REVENUE:
            revenue_total += money(credit - debit)
        else:
            expense_total += money(debit - credit)

    earnings = money(revenue_total - expense_total)
    equity.append(
        {
            "account_id": None,
            "account_code": "3990",
            "account_name": "Current Period Earnings",
            "account_type": Account.AccountType.EQUITY,
            "balance": _as_str(earnings),
        }
    )
    totals[Account.AccountType.EQUITY] += earnings

    total_assets = money(totals[Account.AccountType.ASSET])
    total_liabilities = money(totals[Account.AccountType.LIABILITY])
    total_equity = money(totals[Account.AccountType.EQUITY])
    difference = money(total_assets - (total_liabilities + total_equity))
    return {
        "as_of": as_of.isoformat() if as_of else None,
        "assets": assets,
        "liabilities": liabilities,
        "equity": equity,
        "total_assets": _as_str(total_assets),
        "total_liabilities": _as_str(total_liabilities),
        "total_equity": _as_str(total_equity),
        "total_liabilities_and_equity": _as_str(total_liabilities + total_equity),
        "difference": _as_str(difference),
        "is_balanced": difference == ZERO,
    }


def _sheet_line(row, balance: Decimal) -> dict:
    return {
        "account_id": str(row["account_id"]),
        "account_code": row["account__account_code"],
        "account_name": row["account__account_name"],
        "account_type": row["account__account_type"],
        "balance": _as_str(balance),
    }


def cash_summary(business, start=None, end=None) -> dict:
    """Receipts and payments across cash-on-hand and bank accounts."""
    opening_rows = {}
    if start is not None:
        for row in _ledger_rows(business, end=None, account_codes=CASH_ACCOUNT_CODES).filter(
            journal__transaction_date__lt=start
        ):
            opening_rows[row["account_id"]] = money(row["total_debit"] - row["total_credit"])

    accounts = {
        account.account_code: {
            "account_id": str(account.pk),
            "account_code": account.account_code,
            "account_name": account.account_name,
            "opening_balance": _as_str(opening_rows.get(account.pk, ZERO)),
            "receipts": _as_str(ZERO),
            "payments": _as_str(ZERO),
            "net_change": _as_str(ZERO),
            "closing_balance": _as_str(opening_rows.get(account.pk, ZERO)),
        }
        for account in Account.objects.filter(
            business=business, account_code__in=CASH_ACCOUNT_CODES
        ).order_by("account_code")
    }

    receipts_total = ZERO
    payments_total = ZERO
    for row in _ledger_rows(business, start, end, account_codes=CASH_ACCOUNT_CODES):
        debit, credit = _row_values(row)
        receipts = money(debit)
        payments = money(credit)
        net = money(receipts - payments)
        entry = accounts.setdefault(
            row["account__account_code"],
            {
                "account_id": str(row["account_id"]),
                "account_code": row["account__account_code"],
                "account_name": row["account__account_name"],
                "opening_balance": _as_str(ZERO),
                "receipts": _as_str(ZERO),
                "payments": _as_str(ZERO),
                "net_change": _as_str(ZERO),
                "closing_balance": _as_str(ZERO),
            },
        )
        opening = money(entry["opening_balance"])
        entry["receipts"] = _as_str(receipts)
        entry["payments"] = _as_str(payments)
        entry["net_change"] = _as_str(net)
        entry["closing_balance"] = _as_str(opening + net)
        receipts_total += receipts
        payments_total += payments

    closing_total = ZERO
    for entry in accounts.values():
        closing_total += money(entry["closing_balance"])

    return {
        **_period(start, end),
        "accounts": sorted(accounts.values(), key=lambda item: item["account_code"]),
        "receipts_total": _as_str(receipts_total),
        "payments_total": _as_str(payments_total),
        "net_change": _as_str(receipts_total - payments_total),
        "closing_balance": _as_str(closing_total),
    }


def receivables_summary(business) -> dict:
    """Outstanding customer debt and its overdue portion."""
    today = timezone.localdate()
    queryset = Receivable.objects.filter(business=business)
    totals = queryset.aggregate(
        original=Sum("original_amount"), outstanding=Sum("outstanding_amount")
    )
    overdue = queryset.filter(outstanding_amount__gt=0, due_date__lt=today)
    overdue_totals = overdue.aggregate(outstanding=Sum("outstanding_amount"))
    by_status = [
        {
            "status": row["status"],
            "count": row["count"],
            "outstanding": _as_str(row["outstanding"] or ZERO),
        }
        for row in queryset.values("status")
        .annotate(count=Count("id"), outstanding=Sum("outstanding_amount"))
        .order_by("status")
    ]
    return {
        "total_original": _as_str(totals["original"] or ZERO),
        "total_outstanding": _as_str(totals["outstanding"] or ZERO),
        "open_count": queryset.filter(
            status__in=[Receivable.Status.OPEN, Receivable.Status.PARTIAL]
        ).count(),
        "overdue_amount": _as_str(overdue_totals["outstanding"] or ZERO),
        "overdue_count": overdue.count(),
        "by_status": by_status,
    }


def payables_summary(business) -> dict:
    """Outstanding supplier debt and its overdue portion."""
    today = timezone.localdate()
    queryset = Payable.objects.filter(business=business)
    totals = queryset.aggregate(
        original=Sum("original_amount"), outstanding=Sum("outstanding_amount")
    )
    overdue = queryset.filter(outstanding_amount__gt=0, due_date__lt=today)
    overdue_totals = overdue.aggregate(outstanding=Sum("outstanding_amount"))
    by_status = [
        {
            "status": row["status"],
            "count": row["count"],
            "outstanding": _as_str(row["outstanding"] or ZERO),
        }
        for row in queryset.values("status")
        .annotate(count=Count("id"), outstanding=Sum("outstanding_amount"))
        .order_by("status")
    ]
    return {
        "total_original": _as_str(totals["original"] or ZERO),
        "total_outstanding": _as_str(totals["outstanding"] or ZERO),
        "open_count": queryset.filter(
            status__in=[Payable.Status.OPEN, Payable.Status.PARTIAL]
        ).count(),
        "overdue_amount": _as_str(overdue_totals["outstanding"] or ZERO),
        "overdue_count": overdue.count(),
        "by_status": by_status,
    }


def _cash_position(business, as_of=None) -> Decimal:
    position = ZERO
    for row in _ledger_rows(business, end=as_of, account_codes=CASH_ACCOUNT_CODES):
        debit, credit = _row_values(row)
        position += money(debit - credit)
    return money(position)


def _pending_finance_approvals(business) -> int:
    """Count pending approvals for finance actions, when identity is present."""
    try:
        from modules.identity.models import ApprovalRecord

        return ApprovalRecord.objects.filter(
            business_id=getattr(business, "pk", business),
            decision=ApprovalRecord.DECISION_PENDING,
            action_code__startswith="finance.",
        ).count()
    except Exception:  # pragma: no cover - identity tables are always installed
        return 0


def finance_overview(business) -> dict:
    """A compact financial position for the dashboard."""
    today = timezone.localdate()
    month_start = today.replace(day=1)
    month = profit_and_loss(business, month_start, today)
    receivables = receivables_summary(business)
    payables = payables_summary(business)
    return {
        "currency_code": business.default_currency,
        "as_of": today.isoformat(),
        "cash_position": _as_str(_cash_position(business, today)),
        "receivables_total": receivables["total_outstanding"],
        "payables_total": payables["total_outstanding"],
        "overdue_receivables": receivables["overdue_amount"],
        "overdue_payables": payables["overdue_amount"],
        "month_revenue": month["revenue_total"],
        "month_expenses": month["expense_total"],
        "month_profit": month["net_profit"],
        "pending_approvals": _pending_finance_approvals(business),
    }


# ---------------------------------------------------------------------------
# List queries for views
# ---------------------------------------------------------------------------


def list_journals(
    business_id,
    *,
    status=None,
    journal_type=None,
    start_date=None,
    end_date=None,
    source_type=None,
):
    queryset = Journal.objects.filter(business_id=business_id)
    if status:
        queryset = queryset.filter(status=status)
    if journal_type:
        queryset = queryset.filter(journal_type=journal_type)
    if start_date:
        queryset = queryset.filter(transaction_date__gte=start_date)
    if end_date:
        queryset = queryset.filter(transaction_date__lte=end_date)
    if source_type:
        queryset = queryset.filter(source_type=source_type)
    return queryset.select_related("branch", "posted_by", "reversed_by").prefetch_related(
        "lines__account"
    )


def list_expenses(business_id, *, status=None, payment_status=None):
    from modules.finance.models import Expense

    queryset = Expense.objects.filter(business_id=business_id).select_related(
        "category_account", "supplier", "branch", "journal"
    )
    if status:
        queryset = queryset.filter(status=status)
    if payment_status:
        queryset = queryset.filter(payment_status=payment_status)
    return queryset


def list_receivables(business_id, *, status=None, customer_id=None):
    queryset = Receivable.objects.filter(business_id=business_id).select_related("customer")
    if status:
        queryset = queryset.filter(status=status)
    if customer_id:
        queryset = queryset.filter(customer_id=customer_id)
    return queryset.order_by("due_date", "created_at")


def list_payables(business_id, *, status=None, supplier_id=None):
    queryset = Payable.objects.filter(business_id=business_id).select_related("supplier")
    if status:
        queryset = queryset.filter(status=status)
    if supplier_id:
        queryset = queryset.filter(supplier_id=supplier_id)
    return queryset.order_by("due_date", "created_at")
