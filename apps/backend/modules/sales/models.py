"""Sales domain models: sales, sale lines, receipts and refunds."""

from decimal import Decimal

from django.db import models

from doku_platform.database.models import BusinessScopedModel, TimeStampedModel


class SaleStatus(models.TextChoices):
    DRAFT = "Draft", "Draft"
    PENDING_PAYMENT = "Pending Payment", "Pending Payment"
    COMPLETED = "Completed", "Completed"
    PARTIALLY_REFUNDED = "Partially Refunded", "Partially Refunded"
    REFUNDED = "Refunded", "Refunded"
    CANCELLED = "Cancelled", "Cancelled"

    @classmethod
    def open_states(cls) -> set[str]:
        return {cls.DRAFT, cls.PENDING_PAYMENT}

    @classmethod
    def refunded_states(cls) -> set[str]:
        return {cls.PARTIALLY_REFUNDED, cls.REFUNDED}


class SalePaymentStatus(models.TextChoices):
    UNPAID = "Unpaid", "Unpaid"
    PARTIALLY_PAID = "Partially Paid", "Partially Paid"
    PAID = "Paid", "Paid"
    REFUNDED = "Refunded", "Refunded"


class RefundStatus(models.TextChoices):
    REQUESTED = "Requested", "Requested"
    APPROVED = "Approved", "Approved"
    REJECTED = "Rejected", "Rejected"
    COMPLETED = "Completed", "Completed"


class Sale(BusinessScopedModel, TimeStampedModel):
    """A point-of-sale or counter sale. Totals are always server-computed."""

    branch = models.ForeignKey(
        "organisation.Branch", on_delete=models.PROTECT, related_name="sales"
    )
    sale_number = models.CharField(max_length=32, unique=True, db_index=True)
    customer = models.ForeignKey(
        "customers.Customer", on_delete=models.PROTECT, null=True, blank=True,
        related_name="sales",
    )
    cashier = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, related_name="sales_recorded"
    )
    sale_date = models.DateField()
    subtotal = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    discount_total = models.DecimalField(
        max_digits=18, decimal_places=2, default=Decimal("0.00")
    )
    tax_total = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    grand_total = models.DecimalField(
        max_digits=18, decimal_places=2, default=Decimal("0.00")
    )
    currency_code = models.CharField(max_length=3, default="PGK")
    payment_status = models.CharField(
        max_length=20,
        choices=SalePaymentStatus.choices,
        default=SalePaymentStatus.UNPAID,
        db_index=True,
    )
    sale_status = models.CharField(
        max_length=24,
        choices=SaleStatus.choices,
        default=SaleStatus.DRAFT,
        db_index=True,
    )
    journal_reference = models.CharField(max_length=64, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "sales"
        ordering = ["-sale_date", "-created_at"]
        indexes = [
            models.Index(fields=["business", "sale_status"]),
            models.Index(fields=["business", "sale_date"]),
        ]

    def __str__(self) -> str:
        return f"{self.sale_number} ({self.sale_status})"

    @property
    def amount_paid(self) -> Decimal:
        """Sum of completed payments applied to this sale (zero when reversed)."""
        from modules.payments.services import completed_payments_total

        return completed_payments_total(self)

    @property
    def amount_refunded(self) -> Decimal:
        total = self.refunds.filter(refund_status=RefundStatus.COMPLETED).aggregate(
            total=models.Sum("amount")
        )["total"]
        return total or Decimal("0.00")

    def recompute_payment_status(self) -> None:
        paid = self.amount_paid
        if paid <= 0:
            self.payment_status = SalePaymentStatus.UNPAID
        elif paid >= self.grand_total:
            self.payment_status = SalePaymentStatus.PAID
        else:
            self.payment_status = SalePaymentStatus.PARTIALLY_PAID


class SaleItem(TimeStampedModel):
    """A line on a sale. Descriptions are snapshotted at sale time."""

    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(
        "products.Product", on_delete=models.PROTECT, null=True, blank=True
    )
    service = models.ForeignKey(
        "products.Service", on_delete=models.PROTECT, null=True, blank=True
    )
    description_snapshot = models.CharField(max_length=255)
    quantity = models.DecimalField(max_digits=18, decimal_places=3)
    unit_price = models.DecimalField(max_digits=18, decimal_places=2)
    discount_amount = models.DecimalField(
        max_digits=18, decimal_places=2, default=Decimal("0.00")
    )
    tax_amount = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    line_total = models.DecimalField(max_digits=18, decimal_places=2)
    line_number = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = "sale_items"
        ordering = ["line_number", "created_at"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(product__isnull=False) | models.Q(service__isnull=False),
                name="sale_item_has_product_or_service",
            )
        ]

    def __str__(self) -> str:
        return f"{self.sale.sale_number} line {self.line_number}: {self.description_snapshot}"


class Receipt(TimeStampedModel):
    """Receipt issued when a sale is completed."""

    sale = models.OneToOneField(Sale, on_delete=models.CASCADE, related_name="receipt")
    receipt_number = models.CharField(max_length=32, unique=True, db_index=True)
    issued_at = models.DateTimeField()
    issued_by = models.ForeignKey("identity.User", on_delete=models.PROTECT)
    document_reference = models.CharField(max_length=64, blank=True)

    class Meta:
        db_table = "receipts"

    def __str__(self) -> str:
        return self.receipt_number


class Refund(TimeStampedModel):
    """A refund request against a completed sale."""

    sale = models.ForeignKey(Sale, on_delete=models.PROTECT, related_name="refunds")
    refund_number = models.CharField(max_length=32, unique=True, db_index=True)
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    reason = models.TextField(blank=True)
    requested_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, related_name="refunds_requested"
    )
    approved_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, null=True, blank=True,
        related_name="refunds_approved",
    )
    refund_status = models.CharField(
        max_length=16, choices=RefundStatus.choices, default=RefundStatus.REQUESTED,
        db_index=True,
    )
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "refunds"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.refund_number} ({self.refund_status})"
