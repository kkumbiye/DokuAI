"""Payments domain models: payment records and cash sessions."""

from decimal import Decimal

from django.db import models
from django.utils import timezone

from doku_platform.database.models import BusinessScopedModel, TimeStampedModel


class PaymentMethod(models.TextChoices):
    CASH = "Cash", "Cash"
    BANK_TRANSFER = "Bank Transfer", "Bank Transfer"
    EFTPOS = "EFTPOS", "EFTPOS"
    DIGITAL = "Digital", "Digital"


class PaymentStatus(models.TextChoices):
    PENDING = "Pending", "Pending"
    COMPLETED = "Completed", "Completed"
    FAILED = "Failed", "Failed"
    REVERSED = "Reversed", "Reversed"


class Payment(BusinessScopedModel, TimeStampedModel):
    """A payment against a sale, an order, or a customer account."""

    sale = models.ForeignKey(
        "sales.Sale", on_delete=models.PROTECT, null=True, blank=True,
        related_name="payments",
    )
    customer = models.ForeignKey(
        "customers.Customer", on_delete=models.PROTECT, null=True, blank=True,
        related_name="payments",
    )
    payment_number = models.CharField(max_length=32, unique=True, db_index=True)
    payment_method = models.CharField(
        max_length=16, choices=PaymentMethod.choices, default=PaymentMethod.CASH
    )
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    currency_code = models.CharField(max_length=3, default="PGK")
    payment_date = models.DateField(default=timezone.localdate)
    payment_status = models.CharField(
        max_length=16, choices=PaymentStatus.choices, default=PaymentStatus.COMPLETED,
        db_index=True,
    )
    received_by = models.ForeignKey("identity.User", on_delete=models.PROTECT)
    external_reference = models.CharField(max_length=128, blank=True)
    reversal_reason = models.TextField(blank=True)
    reversed_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, null=True, blank=True,
        related_name="payments_reversed",
    )

    class Meta:
        db_table = "payments"
        ordering = ["-payment_date", "-created_at"]
        indexes = [
            models.Index(fields=["business", "payment_status"]),
            models.Index(fields=["business", "payment_method", "payment_date"]),
        ]

    def __str__(self) -> str:
        return f"{self.payment_number} {self.amount} {self.payment_method}"


class CashSessionStatus(models.TextChoices):
    OPEN = "Open", "Open"
    CLOSED = "Closed", "Closed"
    RECONCILED = "Reconciled", "Reconciled"


class CashSession(BusinessScopedModel, TimeStampedModel):
    """A cash drawer session used to reconcile takings at end of day."""

    branch = models.ForeignKey(
        "organisation.Branch", on_delete=models.PROTECT, related_name="cash_sessions"
    )
    session_number = models.CharField(max_length=32, unique=True, db_index=True)
    opened_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, related_name="cash_sessions_opened"
    )
    opened_at = models.DateTimeField(default=timezone.now)
    opening_float = models.DecimalField(
        max_digits=18, decimal_places=2, default=Decimal("0.00")
    )
    counted_cash = models.DecimalField(
        max_digits=18, decimal_places=2, null=True, blank=True
    )
    expected_cash = models.DecimalField(
        max_digits=18, decimal_places=2, null=True, blank=True
    )
    variance = models.DecimalField(max_digits=18, decimal_places=2, null=True, blank=True)
    closed_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, null=True, blank=True,
        related_name="cash_sessions_closed",
    )
    closed_at = models.DateTimeField(null=True, blank=True)
    cash_session_status = models.CharField(
        max_length=16, choices=CashSessionStatus.choices, default=CashSessionStatus.OPEN,
        db_index=True,
    )
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "cash_sessions"
        ordering = ["-opened_at"]
        indexes = [models.Index(fields=["business", "cash_session_status"])]

    def __str__(self) -> str:
        return f"{self.session_number} ({self.cash_session_status})"
