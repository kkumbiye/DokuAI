"""Finance domain: chart of accounts, journals, expenses, receivables, payables.

Financial records are append-only: posted journals are never edited or deleted.
Corrections happen through a mirrored reversal journal (ADR-014, ledger rule).
"""

from decimal import Decimal

from django.db import models

from doku_platform.database.models import (
    StatusModel,
    TimeStampedModel,
)

ZERO = Decimal("0.00")


class Account(TimeStampedModel, StatusModel):
    """A node in a business's chart of accounts."""

    class AccountType(models.TextChoices):
        ASSET = "asset", "Asset"
        LIABILITY = "liability", "Liability"
        EQUITY = "equity", "Equity"
        REVENUE = "revenue", "Revenue"
        EXPENSE = "expense", "Expense"

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="accounts", db_index=True
    )
    account_code = models.CharField(max_length=16)
    account_name = models.CharField(max_length=200)
    account_type = models.CharField(max_length=20, choices=AccountType.choices)
    parent_account = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        related_name="children",
        null=True,
        blank=True,
    )
    currency_code = models.CharField(
        max_length=3,
        blank=True,
        help_text="Blank uses the business currency.",
    )
    is_control_account = models.BooleanField(default=False)

    class Meta:
        db_table = "accounts"
        ordering = ["account_code"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "account_code"],
                name="unique_account_code_per_business",
            )
        ]

    def __str__(self) -> str:
        return f"{self.account_code} — {self.account_name}"

    @property
    def full_name(self) -> str:
        """Account name including its parent chain, root first."""
        names = [self.account_name]
        parent = self.parent_account
        seen = {self.pk}
        while parent is not None and parent.pk not in seen:
            names.append(parent.account_name)
            seen.add(parent.pk)
            parent = parent.parent_account
        return " / ".join(reversed(names))


class FinancialPeriod(TimeStampedModel):
    """An accounting period that can be closed against further posting."""

    class Status(models.TextChoices):
        OPEN = "open", "Open"
        CLOSED = "closed", "Closed"

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="financial_periods"
    )
    period_name = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(
        max_length=16, choices=Status.choices, default=Status.OPEN, db_index=True
    )
    closed_by = models.ForeignKey(
        "identity.User",
        on_delete=models.PROTECT,
        related_name="+",
        null=True,
        blank=True,
    )
    closed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "financial_periods"
        ordering = ["-start_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "period_name"],
                name="unique_period_name_per_business",
            ),
            models.CheckConstraint(
                condition=models.Q(start_date__lte=models.F("end_date")),
                name="period_dates_ordered",
            ),
        ]

    def __str__(self) -> str:
        return self.period_name


class Journal(TimeStampedModel):
    """A double-entry journal. Posted journals are immutable."""

    class JournalType(models.TextChoices):
        SALE = "sale", "Sale"
        EXPENSE = "expense", "Expense"
        PAYMENT = "payment", "Payment"
        RECEIPT = "receipt", "Receipt"
        ADJUSTMENT = "adjustment", "Adjustment"
        OPENING = "opening", "Opening"
        REVERSAL = "reversal", "Reversal"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        POSTED = "posted", "Posted"
        REVERSED = "reversed", "Reversed"

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="journals", db_index=True
    )
    branch = models.ForeignKey(
        "organisation.Branch",
        on_delete=models.PROTECT,
        related_name="+",
        null=True,
        blank=True,
    )
    journal_number = models.CharField(max_length=32)
    journal_type = models.CharField(max_length=20, choices=JournalType.choices, db_index=True)
    transaction_date = models.DateField(db_index=True)
    description = models.TextField(blank=True)
    source_type = models.CharField(max_length=64, blank=True)
    source_id = models.UUIDField(null=True, blank=True, db_index=True)
    currency_code = models.CharField(max_length=3)
    status = models.CharField(
        max_length=16, choices=Status.choices, default=Status.DRAFT, db_index=True
    )
    posted_by = models.ForeignKey(
        "identity.User",
        on_delete=models.PROTECT,
        related_name="+",
        null=True,
        blank=True,
    )
    posted_at = models.DateTimeField(null=True, blank=True)
    reversed_by = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        related_name="reversals",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "journals"
        ordering = ["-transaction_date", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "journal_number"],
                name="unique_journal_number_per_business",
            )
        ]

    def __str__(self) -> str:
        return self.journal_number

    @property
    def total_debit(self) -> Decimal:
        return sum((line.debit_amount for line in self.lines.all()), ZERO)

    @property
    def total_credit(self) -> Decimal:
        return sum((line.credit_amount for line in self.lines.all()), ZERO)


class JournalLine(TimeStampedModel):
    """One side of a double-entry posting. Exactly one of debit/credit is set."""

    journal = models.ForeignKey(Journal, on_delete=models.CASCADE, related_name="lines")
    account = models.ForeignKey(Account, on_delete=models.PROTECT, related_name="journal_lines")
    debit_amount = models.DecimalField(max_digits=18, decimal_places=2, default=ZERO)
    credit_amount = models.DecimalField(max_digits=18, decimal_places=2, default=ZERO)
    description = models.CharField(max_length=255, blank=True)
    line_number = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = "journal_lines"
        ordering = ["line_number"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(debit_amount__gte=0),
                name="jl_debit_non_negative",
            ),
            models.CheckConstraint(
                condition=models.Q(credit_amount__gte=0),
                name="jl_credit_non_negative",
            ),
            models.CheckConstraint(
                condition=~models.Q(debit_amount__gt=0, credit_amount__gt=0),
                name="jl_single_sided",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.journal.journal_number} #{self.line_number}"


class Expense(TimeStampedModel):
    """A business expense, approved and then posted to the ledger."""

    class PaymentStatus(models.TextChoices):
        UNPAID = "unpaid", "Unpaid"
        PAID = "paid", "Paid"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        SUBMITTED = "submitted", "Submitted"
        APPROVED = "approved", "Approved"
        POSTED = "posted", "Posted"
        REJECTED = "rejected", "Rejected"
        REVERSED = "reversed", "Reversed"

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="expenses", db_index=True
    )
    branch = models.ForeignKey(
        "organisation.Branch",
        on_delete=models.PROTECT,
        related_name="+",
        null=True,
        blank=True,
    )
    expense_number = models.CharField(max_length=32)
    supplier = models.ForeignKey(
        "suppliers.Supplier",
        on_delete=models.PROTECT,
        related_name="+",
        null=True,
        blank=True,
    )
    category_account = models.ForeignKey(
        Account, on_delete=models.PROTECT, related_name="expenses"
    )
    description = models.TextField()
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    currency_code = models.CharField(max_length=3)
    expense_date = models.DateField(db_index=True)
    payment_status = models.CharField(
        max_length=16,
        choices=PaymentStatus.choices,
        default=PaymentStatus.UNPAID,
        db_index=True,
    )
    payment_reference = models.CharField(max_length=128, blank=True)
    recorded_by = models.ForeignKey(
        "identity.User",
        on_delete=models.PROTECT,
        related_name="+",
        null=True,
        blank=True,
    )
    journal = models.ForeignKey(
        Journal,
        on_delete=models.PROTECT,
        related_name="expenses",
        null=True,
        blank=True,
    )
    status = models.CharField(
        max_length=16, choices=Status.choices, default=Status.DRAFT, db_index=True
    )

    class Meta:
        db_table = "expenses"
        ordering = ["-expense_date", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "expense_number"],
                name="unique_expense_number_per_business",
            )
        ]

    def __str__(self) -> str:
        return self.expense_number


class Receivable(TimeStampedModel):
    """Money a customer still owes, tracked against its source document."""

    class Status(models.TextChoices):
        OPEN = "open", "Open"
        PARTIAL = "partial", "Partially settled"
        SETTLED = "settled", "Settled"
        WRITTEN_OFF = "written_off", "Written off"

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="receivables", db_index=True
    )
    customer = models.ForeignKey(
        "customers.Customer", on_delete=models.PROTECT, related_name="receivables"
    )
    source_type = models.CharField(max_length=64, blank=True)
    source_id = models.UUIDField(null=True, blank=True, db_index=True)
    original_amount = models.DecimalField(max_digits=18, decimal_places=2)
    outstanding_amount = models.DecimalField(max_digits=18, decimal_places=2)
    currency_code = models.CharField(max_length=3)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(
        max_length=16, choices=Status.choices, default=Status.OPEN, db_index=True
    )

    class Meta:
        db_table = "receivables"
        ordering = ["due_date", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "source_type", "source_id"],
                condition=~models.Q(source_type=""),
                name="unique_receivable_source",
            )
        ]

    def __str__(self) -> str:
        return f"{self.customer_id} — {self.outstanding_amount}"


class Payable(TimeStampedModel):
    """Money the business still owes a supplier."""

    class Status(models.TextChoices):
        OPEN = "open", "Open"
        PARTIAL = "partial", "Partially settled"
        SETTLED = "settled", "Settled"
        WRITTEN_OFF = "written_off", "Written off"

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="payables", db_index=True
    )
    supplier = models.ForeignKey(
        "suppliers.Supplier", on_delete=models.PROTECT, related_name="payables"
    )
    source_type = models.CharField(max_length=64, blank=True)
    source_id = models.UUIDField(null=True, blank=True, db_index=True)
    original_amount = models.DecimalField(max_digits=18, decimal_places=2)
    outstanding_amount = models.DecimalField(max_digits=18, decimal_places=2)
    currency_code = models.CharField(max_length=3)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(
        max_length=16, choices=Status.choices, default=Status.OPEN, db_index=True
    )

    class Meta:
        db_table = "payables"
        ordering = ["due_date", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "source_type", "source_id"],
                condition=~models.Q(source_type=""),
                name="unique_payable_source",
            )
        ]

    def __str__(self) -> str:
        return f"{self.supplier_id} — {self.outstanding_amount}"
