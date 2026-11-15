"""Finance domain services. Every ledger write goes through here.

Rules enforced in one place:

* a journal needs at least two single-sided lines;
* total debits must equal total credits;
* accounts must belong to the business;
* the transaction date must fall in an open financial period;
* posted journals are never updated in place - corrections are reversals.
"""

import datetime as dt
import logging
from decimal import Decimal, InvalidOperation
from uuid import UUID

from django.db import transaction
from django.utils import timezone

from doku_platform.api.exceptions import (
    ConflictingState,
    DokuAPIError,
    ErrorCode,
)
from doku_platform.core.money import ZERO, money
from doku_platform.database.sequences import next_reference
from doku_platform.events.services import emit
from doku_platform.workflow import ensure_transition
from modules.finance.models import (
    Account,
    Expense,
    FinancialPeriod,
    Journal,
    JournalLine,
    Receivable,
)

logger = logging.getLogger("doku.finance")

JOURNAL_PREFIX = "JV"
EXPENSE_PREFIX = "EXP"

#: Expense workflow. Paying is the final transition; approval may happen first.
EXPENSE_TRANSITIONS = {
    Expense.Status.DRAFT: {Expense.Status.SUBMITTED},
    Expense.Status.SUBMITTED: {Expense.Status.APPROVED, Expense.Status.REJECTED},
    Expense.Status.APPROVED: {Expense.Status.POSTED},
    Expense.Status.REJECTED: set(),
    Expense.Status.POSTED: set(),
    Expense.Status.REVERSED: set(),
}

#: The default PNG chart for a stationery and printing business.
#: (code, name, type, control account)
DEFAULT_CHART_OF_ACCOUNTS = (
    ("1000", "Cash on Hand", Account.AccountType.ASSET, False),
    ("1010", "Bank", Account.AccountType.ASSET, False),
    ("1100", "Accounts Receivable", Account.AccountType.ASSET, True),
    ("1200", "Inventory", Account.AccountType.ASSET, True),
    ("1500", "Equipment", Account.AccountType.ASSET, False),
    ("2000", "Accounts Payable", Account.AccountType.LIABILITY, True),
    ("2100", "GST Payable", Account.AccountType.LIABILITY, False),
    ("3000", "Owner's Equity", Account.AccountType.EQUITY, False),
    ("3100", "Retained Earnings", Account.AccountType.EQUITY, False),
    ("4000", "Sales Revenue", Account.AccountType.REVENUE, False),
    ("4010", "Printing Services Revenue", Account.AccountType.REVENUE, False),
    ("4020", "Service Revenue", Account.AccountType.REVENUE, False),
    ("5000", "Cost of Goods Sold", Account.AccountType.EXPENSE, False),
    ("5100", "Rent", Account.AccountType.EXPENSE, False),
    ("5200", "Utilities", Account.AccountType.EXPENSE, False),
    ("5300", "Wages", Account.AccountType.EXPENSE, False),
    ("5400", "Printing Consumables", Account.AccountType.EXPENSE, False),
    ("5500", "Transport", Account.AccountType.EXPENSE, False),
    ("5600", "Office Supplies", Account.AccountType.EXPENSE, False),
    ("5900", "General Expenses", Account.AccountType.EXPENSE, False),
)


# ---------------------------------------------------------------------------
# Small internal helpers
# ---------------------------------------------------------------------------


def _money_field(value, field: str) -> Decimal:
    """Convert an untrusted value to money, reporting floats as API errors."""
    if value in (None, ""):
        value = ZERO
    try:
        return money(value)
    except (TypeError, InvalidOperation, ValueError) as exc:
        raise DokuAPIError(
            "Monetary values must be decimal, not floating point.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"field": field},
        ) from exc


def _actor_user(actor):
    """Only real user instances may populate a user foreign key."""
    if actor is None or not hasattr(actor, "_meta"):
        return None
    return actor


def _as_date(value):
    if value is None:
        return timezone.localdate()
    if isinstance(value, dt.datetime):
        return timezone.localtime(value).date() if timezone.is_aware(value) else value.date()
    if isinstance(value, dt.date):
        return value
    raise DokuAPIError(
        "A valid transaction date is required.",
        code=ErrorCode.VALIDATION_ERROR,
        status_code=400,
        details={"value": str(value)},
    )


def _resolve_account(business, reference) -> Account:
    if isinstance(reference, Account):
        account = reference
    elif isinstance(reference, UUID):
        account = Account.objects.filter(business=business, pk=reference).first()
    elif isinstance(reference, str) and reference.strip():
        raw = reference.strip()
        try:
            account = Account.objects.filter(business=business, pk=UUID(raw)).first()
        except ValueError:
            account = Account.objects.filter(business=business, account_code=raw).first()
    else:
        account = None

    if account is None:
        raise DokuAPIError(
            "The referenced account was not found for this business.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
            details={"account": str(reference)},
        )
    if account.business_id != business.pk:
        raise DokuAPIError(
            "The account does not belong to this business.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"account": account.account_code},
        )
    return account


def _normalise_lines(*, business, lines) -> list[dict]:
    """Validate journal line structure and return canonical line dicts."""
    if not isinstance(lines, (list, tuple)) or len(lines) < 2:
        count = len(lines) if isinstance(lines, (list, tuple)) else 0
        raise DokuAPIError(
            "A journal entry requires at least two lines.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"line_count": count},
        )

    normalised = []
    for index, raw in enumerate(lines, start=1):
        if not isinstance(raw, dict):
            raise DokuAPIError(
                "Each journal line must be an object.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"line_number": index},
            )
        account = _resolve_account(business, raw.get("account"))
        debit = _money_field(raw.get("debit", raw.get("debit_amount")), f"lines[{index}].debit")
        credit = _money_field(raw.get("credit", raw.get("credit_amount")), f"lines[{index}].credit")

        if debit < 0 or credit < 0:
            raise DokuAPIError(
                "Debit and credit amounts must not be negative.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"line_number": index},
            )
        if (debit > 0) == (credit > 0):
            raise DokuAPIError(
                "Each journal line needs exactly one non-zero debit or credit amount.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"line_number": index, "debit": str(debit), "credit": str(credit)},
            )

        normalised.append(
            {
                "account": account,
                "debit_amount": debit,
                "credit_amount": credit,
                "description": (raw.get("description") or "").strip(),
            }
        )
    return normalised


def _totals(lines) -> tuple[Decimal, Decimal]:
    total_debit = sum((line["debit_amount"] for line in lines), ZERO)
    total_credit = sum((line["credit_amount"] for line in lines), ZERO)
    return money(total_debit), money(total_credit)


def _assert_balanced(lines) -> tuple[Decimal, Decimal]:
    total_debit, total_credit = _totals(lines)
    if total_debit != total_credit:
        raise DokuAPIError(
            "Total debits must equal total credits.",
            code=ErrorCode.UNBALANCED_JOURNAL,
            status_code=409,
            details={
                "total_debit": str(total_debit),
                "total_credit": str(total_credit),
                "difference": str(money(total_debit - total_credit)),
            },
        )
    return total_debit, total_credit


def _assert_open_period(business, transaction_date) -> None:
    """Reject posting into a closed period or a date outside configured periods."""
    period = (
        FinancialPeriod.objects.filter(
            business=business,
            start_date__lte=transaction_date,
            end_date__gte=transaction_date,
        )
        .order_by("-start_date")
        .first()
    )
    if period is None:
        # A business that has not configured periods has no period control yet.
        if FinancialPeriod.objects.filter(business=business).exists():
            raise DokuAPIError(
                "No open financial period covers this transaction date.",
                code=ErrorCode.FINANCIAL_PERIOD_CLOSED,
                status_code=409,
                details={"transaction_date": transaction_date.isoformat()},
            )
        return

    if period.status != FinancialPeriod.Status.OPEN:
        raise DokuAPIError(
            "The financial period is closed.",
            code=ErrorCode.FINANCIAL_PERIOD_CLOSED,
            status_code=409,
            details={
                "period_name": period.period_name,
                "transaction_date": transaction_date.isoformat(),
            },
        )


def _journal_payload(journal: Journal, totals: tuple[Decimal, Decimal]) -> dict:
    return {
        "journal_number": journal.journal_number,
        "journal_type": journal.journal_type,
        "transaction_date": journal.transaction_date.isoformat(),
        "currency_code": journal.currency_code,
        "total_debit": str(totals[0]),
        "total_credit": str(totals[1]),
        "source_type": journal.source_type,
        "source_id": str(journal.source_id) if journal.source_id else None,
    }


def _write_lines(journal: Journal, lines) -> None:
    JournalLine.objects.bulk_create(
        [
            JournalLine(
                journal=journal,
                account=line["account"],
                debit_amount=line["debit_amount"],
                credit_amount=line["credit_amount"],
                description=line["description"],
                line_number=index,
            )
            for index, line in enumerate(lines, start=1)
        ]
    )


def _validate_journal_type(value: str) -> str:
    allowed = set(Journal.JournalType.values)
    if value not in allowed:
        raise DokuAPIError(
            "Invalid journal type.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"journal_type": value, "allowed": sorted(allowed)},
        )
    return value


def _source_attr(source, name, default=None):
    value = getattr(source, name, default)
    return default if value in (None, "") else value


# ---------------------------------------------------------------------------
# Chart of accounts
# ---------------------------------------------------------------------------


@transaction.atomic
def ensure_default_chart_of_accounts(*, business) -> None:
    """Create the PNG stationery/printing chart once. Safe to call repeatedly."""
    for code, name, account_type, is_control in DEFAULT_CHART_OF_ACCOUNTS:
        Account.objects.get_or_create(
            business=business,
            account_code=code,
            defaults={
                "account_name": name,
                "account_type": account_type,
                "is_control_account": is_control,
            },
        )


def account_by_code(*, business, code) -> Account:
    account = Account.objects.filter(business=business, account_code=str(code).strip()).first()
    if account is None:
        raise DokuAPIError(
            "The account code is not in this business's chart of accounts.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
            details={"account_code": str(code)},
        )
    return account


@transaction.atomic
def create_account(*, business, account_code, account_name, account_type, **fields):
    code = (account_code or "").strip()
    if not code:
        raise DokuAPIError(
            "An account code is required.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"field": "account_code"},
        )
    if Account.objects.filter(business=business, account_code=code).exists():
        raise DokuAPIError(
            "An account with this code already exists.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"account_code": code},
        )
    parent = fields.get("parent_account")
    if parent is not None and parent.business_id != business.pk:
        raise DokuAPIError(
            "The parent account does not belong to this business.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"parent_account": str(parent.pk)},
        )
    return Account.objects.create(
        business=business,
        account_code=code,
        account_name=account_name,
        account_type=account_type,
        **fields,
    )


@transaction.atomic
def update_account(*, account, **fields):
    code = fields.pop("account_code", None)
    if code is not None:
        code = code.strip()
        if Account.objects.filter(business_id=account.business_id, account_code=code).exclude(
            pk=account.pk
        ).exists():
            raise DokuAPIError(
                "An account with this code already exists.",
                code=ErrorCode.DUPLICATE_REFERENCE,
                status_code=409,
                details={"account_code": code},
            )
        account.account_code = code

    parent = fields.get("parent_account")
    if parent is not None and parent.pk == account.pk:
        raise DokuAPIError(
            "An account cannot be its own parent.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    for key, value in fields.items():
        setattr(account, key, value)
    account.save()
    return account


# ---------------------------------------------------------------------------
# Journal posting
# ---------------------------------------------------------------------------


@transaction.atomic
def post_journal(
    *,
    business,
    journal_type,
    transaction_date,
    description,
    lines,
    source_type="",
    source_id=None,
    currency_code=None,
    actor=None,
    branch_id=None,
) -> Journal:
    """Validate and post a balanced double-entry journal."""
    journal_type = _validate_journal_type(journal_type)
    transaction_date = _as_date(transaction_date)
    normalised = _normalise_lines(business=business, lines=lines)
    totals = _assert_balanced(normalised)
    _assert_open_period(business, transaction_date)

    currency = (currency_code or business.default_currency).strip().upper()
    for line in normalised:
        account_currency = (line["account"].currency_code or currency).strip().upper()
        if account_currency != currency:
            raise DokuAPIError(
                "The journal currency does not match the account currency.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={
                    "account_code": line["account"].account_code,
                    "account_currency": account_currency,
                    "journal_currency": currency,
                },
            )

    journal = Journal.objects.create(
        business=business,
        branch_id=branch_id,
        journal_number=next_reference(business, "journal", JOURNAL_PREFIX),
        journal_type=journal_type,
        transaction_date=transaction_date,
        description=description or "",
        source_type=source_type or "",
        source_id=source_id,
        currency_code=currency,
        status=Journal.Status.POSTED,
        posted_by=_actor_user(actor),
        posted_at=timezone.now(),
    )
    _write_lines(journal, normalised)
    emit(
        "finance.journal_posted",
        "journal",
        journal.pk,
        _journal_payload(journal, totals),
        business=business,
    )
    return journal


@transaction.atomic
def create_draft_journal(
    *,
    business,
    journal_type,
    transaction_date,
    description,
    lines,
    source_type="",
    source_id=None,
    currency_code=None,
    branch_id=None,
) -> Journal:
    """Store a draft entry for later review and posting.

    Structure is validated up front; balance is enforced at posting time so a
    draft may be an incomplete working document.
    """
    journal_type = _validate_journal_type(journal_type)
    transaction_date = _as_date(transaction_date)
    normalised = _normalise_lines(business=business, lines=lines)

    journal = Journal.objects.create(
        business=business,
        branch_id=branch_id,
        journal_number=next_reference(business, "journal", JOURNAL_PREFIX),
        journal_type=journal_type,
        transaction_date=transaction_date,
        description=description or "",
        source_type=source_type or "",
        source_id=source_id,
        currency_code=(currency_code or business.default_currency).strip().upper(),
        status=Journal.Status.DRAFT,
    )
    _write_lines(journal, normalised)
    return journal


@transaction.atomic
def post_draft_journal(*, journal: Journal, actor=None) -> Journal:
    """Post an existing draft journal after full validation."""
    if journal.status != Journal.Status.DRAFT:
        raise ConflictingState(
            message="Only draft journals can be posted.",
            details={"journal_number": journal.journal_number, "status": journal.status},
        )

    business = journal.business
    normalised = _normalise_lines(
        business=business,
        lines=[
            {
                "account": line.account,
                "debit": line.debit_amount,
                "credit": line.credit_amount,
                "description": line.description,
            }
            for line in journal.lines.select_related("account")
        ],
    )
    totals = _assert_balanced(normalised)
    _assert_open_period(business, journal.transaction_date)

    journal.status = Journal.Status.POSTED
    journal.posted_by = _actor_user(actor)
    journal.posted_at = timezone.now()
    journal.save(update_fields=["status", "posted_by", "posted_at", "updated_at"])
    emit(
        "finance.journal_posted",
        "journal",
        journal.pk,
        _journal_payload(journal, totals),
        business=business,
    )
    return journal


@transaction.atomic
def reverse_journal(*, journal: Journal, actor, reason="") -> Journal:
    """Create a mirrored reversal journal and flag the original as reversed.

    Amounts on the original are never mutated; the two entries net to zero.
    """
    if journal.status == Journal.Status.DRAFT:
        raise ConflictingState(
            message="Draft journals are discarded, not reversed.",
            details={"journal_number": journal.journal_number},
        )
    if journal.status == Journal.Status.REVERSED or journal.reversed_by_id is not None:
        raise ConflictingState(
            message="This journal has already been reversed.",
            details={"journal_number": journal.journal_number},
        )

    lines = [
        {
            "account": line.account,
            "debit": line.credit_amount,
            "credit": line.debit_amount,
            "description": f"Reversal of {journal.journal_number}",
        }
        for line in journal.lines.select_related("account")
    ]
    description = f"Reversal of {journal.journal_number}"
    if reason:
        description = f"{description}: {reason}"

    reversal = post_journal(
        business=journal.business,
        journal_type=Journal.JournalType.REVERSAL,
        transaction_date=timezone.localdate(),
        description=description,
        lines=lines,
        source_type="journal",
        source_id=journal.pk,
        currency_code=journal.currency_code,
        actor=actor,
        branch_id=journal.branch_id,
    )

    journal.status = Journal.Status.REVERSED
    journal.reversed_by = reversal
    journal.save(update_fields=["status", "reversed_by", "updated_at"])
    emit(
        "finance.journal_reversed",
        "journal",
        journal.pk,
        {"journal_number": journal.journal_number, "reversal_number": reversal.journal_number},
        business=journal.business,
    )
    return reversal


# ---------------------------------------------------------------------------
# Source-document postings
# ---------------------------------------------------------------------------


@transaction.atomic
def post_sale(*, business, sale, actor=None) -> Journal:
    """Post a completed sale and write the journal reference back to the sale."""
    if getattr(sale, "journal_reference_id", None) or getattr(sale, "journal_reference", None):
        raise ConflictingState(
            message="This sale has already been posted to the ledger.",
            details={"sale_id": str(sale.pk)},
        )

    grand_total = _money_field(_source_attr(sale, "grand_total", ZERO), "grand_total")
    subtotal = _money_field(_source_attr(sale, "subtotal", grand_total), "subtotal")
    discount = _money_field(_source_attr(sale, "discount_total", ZERO), "discount_total")
    tax = _money_field(_source_attr(sale, "tax_total", ZERO), "tax_total")
    revenue = money(subtotal - discount)
    if revenue < 0:
        raise DokuAPIError(
            "The sale discount exceeds its subtotal.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"sale_id": str(sale.pk)},
        )

    payment_status = str(_source_attr(sale, "payment_status", "") or "").strip().lower()
    paid = _money_field(_source_attr(sale, "amount_paid", ZERO), "amount_paid")
    if payment_status in {"paid", "completed"} and paid == 0:
        paid = grand_total
    paid = min(paid, grand_total)
    outstanding = money(grand_total - paid)
    if revenue == 0 and tax == 0:
        raise DokuAPIError(
            "The sale has no value to post.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"sale_id": str(sale.pk)},
        )

    reference = _source_attr(sale, "sale_number", str(sale.pk))
    lines = []
    if paid > 0:
        lines.append({"account": "1000", "debit": paid, "description": f"Sale {reference} paid"})
    if outstanding > 0:
        lines.append(
            {"account": "1100", "debit": outstanding, "description": f"Sale {reference} owing"}
        )
    if revenue > 0:
        lines.append(
            {"account": "4000", "credit": revenue, "description": f"Sale {reference} revenue"}
        )
    if tax > 0:
        lines.append({"account": "2100", "credit": tax, "description": f"Sale {reference} tax"})

    journal = post_journal(
        business=business,
        journal_type=Journal.JournalType.SALE,
        transaction_date=_as_date(_source_attr(sale, "sale_date", None)),
        description=f"Sale {reference}",
        lines=lines,
        source_type="sale",
        source_id=sale.pk,
        currency_code=_source_attr(sale, "currency_code", None),
        actor=actor,
        branch_id=_source_attr(sale, "branch_id", None),
    )

    # Finance owns no sale table. The specification requires the journal
    # reference to be returned to the source sale, so this single cross-module
    # write is deliberate and limited to that field.
    reference_field = sale._meta.get_field("journal_reference")
    sale.journal_reference = journal if reference_field.is_relation else journal.journal_number
    sale.save(update_fields=["journal_reference"])

    customer_id = _source_attr(sale, "customer_id", None)
    if customer_id is not None and outstanding > 0:
        Receivable.objects.update_or_create(
            business=business,
            source_type="sale",
            source_id=sale.pk,
            defaults={
                "customer_id": customer_id,
                "original_amount": grand_total,
                "outstanding_amount": outstanding,
                "currency_code": journal.currency_code,
                "due_date": _source_attr(sale, "due_date", None),
                "status": Receivable.Status.PARTIAL if paid > 0 else Receivable.Status.OPEN,
            },
        )
    return journal


@transaction.atomic
def post_expense(*, business, expense: Expense, actor=None) -> Journal:
    """Post an expense against its category account and a cash/AP credit."""
    if expense.journal_id is not None or expense.status in {
        Expense.Status.POSTED,
        Expense.Status.REVERSED,
        Expense.Status.REJECTED,
    }:
        raise ConflictingState(
            message="This expense has already been finalised.",
            details={"expense_number": expense.expense_number, "status": expense.status},
        )

    amount = _money_field(expense.amount, "amount")
    if amount <= 0:
        raise DokuAPIError(
            "The expense amount must be greater than zero.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"expense_number": expense.expense_number},
        )
    if expense.category_account.business_id != business.pk:
        raise DokuAPIError(
            "The expense category account does not belong to this business.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"expense_number": expense.expense_number},
        )

    paid = expense.payment_status == Expense.PaymentStatus.PAID
    credit_account = "1000" if paid else "2000"
    lines = [
        {
            "account": expense.category_account,
            "debit": amount,
            "description": expense.description[:255],
        },
        {
            "account": credit_account,
            "credit": amount,
            "description": f"Expense {expense.expense_number}",
        },
    ]

    journal = post_journal(
        business=business,
        journal_type=Journal.JournalType.EXPENSE,
        transaction_date=expense.expense_date,
        description=f"Expense {expense.expense_number}: {expense.description}"[:500],
        lines=lines,
        source_type="expense",
        source_id=expense.pk,
        currency_code=expense.currency_code or None,
        actor=actor,
        branch_id=expense.branch_id,
    )

    expense.journal = journal
    expense.status = Expense.Status.POSTED
    expense.save(update_fields=["journal", "status", "updated_at"])
    return journal


@transaction.atomic
def post_customer_payment(*, business, payment, actor=None) -> Journal:
    """Record a customer receipt: debit cash, credit accounts receivable."""
    amount = _money_field(_source_attr(payment, "amount", ZERO), "amount")
    if amount <= 0:
        raise DokuAPIError(
            "The payment amount must be greater than zero.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"payment_id": str(payment.pk)},
        )

    reference = _source_attr(payment, "payment_number", str(payment.pk))
    journal = post_journal(
        business=business,
        journal_type=Journal.JournalType.RECEIPT,
        transaction_date=_as_date(_source_attr(payment, "payment_date", None)),
        description=f"Customer payment {reference}",
        lines=[
            {"account": "1000", "debit": amount, "description": f"Receipt {reference}"},
            {"account": "1100", "credit": amount, "description": f"Receipt {reference}"},
        ],
        source_type="payment",
        source_id=payment.pk,
        currency_code=_source_attr(payment, "currency_code", None),
        actor=actor,
        branch_id=_source_attr(payment, "branch_id", None),
    )
    _apply_payment_to_receivable(business=business, payment=payment, amount=amount)
    return journal


def _apply_payment_to_receivable(*, business, payment, amount: Decimal) -> None:
    """Reduce the receivable of the linked sale, when the sales tables exist."""
    sale_id = _source_attr(payment, "sale_id", None)
    if sale_id is None:
        return

    try:
        from modules.sales.models import Sale

        sale = Sale.objects.filter(pk=sale_id).first()
    except Exception:  # sales tables may not exist in this deployment
        logger.debug("sales module unavailable; receivable not updated", exc_info=True)
        return
    if sale is None:
        return

    customer_id = _source_attr(sale, "customer_id", None)
    if customer_id is None:
        return

    receivable = (
        Receivable.objects.select_for_update()
        .filter(business=business, source_type="sale", source_id=sale.pk)
        .first()
    )
    if receivable is None:
        original = _money_field(_source_attr(sale, "grand_total", amount), "grand_total")
        receivable = Receivable(
            business=business,
            customer_id=customer_id,
            source_type="sale",
            source_id=sale.pk,
            original_amount=original,
            outstanding_amount=original,
            currency_code=(_source_attr(sale, "currency_code", None) or business.default_currency),
            due_date=_source_attr(sale, "due_date", None),
        )

    receivable.outstanding_amount = money(max(ZERO, receivable.outstanding_amount - amount))
    if receivable.outstanding_amount == 0:
        receivable.status = Receivable.Status.SETTLED
    elif receivable.outstanding_amount < receivable.original_amount:
        receivable.status = Receivable.Status.PARTIAL
    else:
        receivable.status = Receivable.Status.OPEN
    receivable.save()


# ---------------------------------------------------------------------------
# Expense lifecycle
# ---------------------------------------------------------------------------


@transaction.atomic
def create_expense(
    *,
    business,
    category_account,
    description,
    amount,
    expense_date,
    currency_code=None,
    recorded_by=None,
    **fields,
):
    value = _money_field(amount, "amount")
    if value <= 0:
        raise DokuAPIError(
            "The expense amount must be greater than zero.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"field": "amount"},
        )
    if category_account.business_id != business.pk:
        raise DokuAPIError(
            "The category account does not belong to this business.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"field": "category_account"},
        )
    return Expense.objects.create(
        business=business,
        expense_number=next_reference(business, "expense", EXPENSE_PREFIX),
        category_account=category_account,
        description=description,
        amount=value,
        expense_date=expense_date,
        currency_code=(currency_code or business.default_currency).strip().upper(),
        recorded_by=_actor_user(recorded_by),
        **fields,
    )


@transaction.atomic
def update_expense(*, expense: Expense, **fields):
    if expense.status != Expense.Status.DRAFT:
        raise ConflictingState(
            message="Only draft expenses can be edited.",
            details={"expense_number": expense.expense_number, "status": expense.status},
        )
    if "amount" in fields:
        fields["amount"] = _money_field(fields["amount"], "amount")
    if (
        "category_account" in fields
        and fields["category_account"].business_id != expense.business_id
    ):
        raise DokuAPIError(
            "The category account does not belong to this business.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"field": "category_account"},
        )
    for key, value in fields.items():
        setattr(expense, key, value)
    expense.save()
    return expense


@transaction.atomic
def delete_expense(*, expense: Expense) -> None:
    """Discard a draft expense. Posted expenses are never deleted."""
    if expense.status != Expense.Status.DRAFT:
        raise ConflictingState(
            message="Only draft expenses can be discarded.",
            details={"expense_number": expense.expense_number, "status": expense.status},
        )
    expense.delete()


@transaction.atomic
def submit_expense(*, expense: Expense, actor=None) -> Expense:
    ensure_transition(expense.status, Expense.Status.SUBMITTED, EXPENSE_TRANSITIONS)
    expense.status = Expense.Status.SUBMITTED
    expense.save(update_fields=["status", "updated_at"])
    emit(
        "finance.expense_submitted",
        "expense",
        expense.pk,
        {"expense_number": expense.expense_number, "amount": str(expense.amount)},
        business=expense.business,
    )
    return expense


@transaction.atomic
def pay_expense(*, expense: Expense, actor=None, payment_reference="") -> Expense:
    """Record payment on the expense and post it to the ledger."""
    if expense.status in {
        Expense.Status.POSTED,
        Expense.Status.REJECTED,
        Expense.Status.REVERSED,
    }:
        raise ConflictingState(
            message="This expense cannot be paid in its current state.",
            details={"expense_number": expense.expense_number, "status": expense.status},
        )

    expense.payment_status = Expense.PaymentStatus.PAID
    if payment_reference:
        expense.payment_reference = payment_reference
    expense.save(update_fields=["payment_status", "payment_reference", "updated_at"])
    post_expense(business=expense.business, expense=expense, actor=actor)
    return expense
