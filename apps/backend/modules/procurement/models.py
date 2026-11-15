"""Procurement domain models: purchase requests, orders, goods receipts."""

from decimal import Decimal

from django.db import models

from doku_platform.database.models import BusinessScopedModel, TimeStampedModel


class RequestStatus(models.TextChoices):
    DRAFT = "Draft", "Draft"
    SUBMITTED = "Submitted", "Submitted"
    APPROVED = "Approved", "Approved"
    REJECTED = "Rejected", "Rejected"
    CONVERTED = "Converted", "Converted"
    CANCELLED = "Cancelled", "Cancelled"


class PurchaseOrderStatus(models.TextChoices):
    DRAFT = "Draft", "Draft"
    SUBMITTED = "Submitted", "Submitted"
    APPROVED = "Approved", "Approved"
    PARTIALLY_RECEIVED = "Partially Received", "Partially Received"
    FULLY_RECEIVED = "Fully Received", "Fully Received"
    CLOSED = "Closed", "Closed"
    CANCELLED = "Cancelled", "Cancelled"

    @classmethod
    def transitions(cls) -> dict[str, set[str]]:
        return {
            cls.DRAFT: {cls.SUBMITTED, cls.CANCELLED},
            cls.SUBMITTED: {cls.APPROVED, cls.CANCELLED},
            cls.APPROVED: {cls.PARTIALLY_RECEIVED, cls.FULLY_RECEIVED, cls.CLOSED,
                           cls.CANCELLED},
            cls.PARTIALLY_RECEIVED: {cls.FULLY_RECEIVED, cls.CLOSED},
            cls.FULLY_RECEIVED: {cls.CLOSED},
            cls.CLOSED: set(),
            cls.CANCELLED: set(),
        }


class ReceiptStatus(models.TextChoices):
    EXPECTED = "Expected", "Expected"
    PARTIALLY_RECEIVED = "Partially Received", "Partially Received"
    FULLY_RECEIVED = "Fully Received", "Fully Received"
    CLOSED = "Closed", "Closed"
    CANCELLED = "Cancelled", "Cancelled"


class PurchaseRequest(BusinessScopedModel, TimeStampedModel):
    branch = models.ForeignKey(
        "organisation.Branch", on_delete=models.PROTECT, related_name="purchase_requests"
    )
    request_number = models.CharField(max_length=32, unique=True, db_index=True)
    requested_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, related_name="purchase_requests"
    )
    reason = models.TextField(blank=True)
    request_status = models.CharField(
        max_length=16, choices=RequestStatus.choices, default=RequestStatus.DRAFT,
        db_index=True,
    )

    class Meta:
        db_table = "purchase_requests"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.request_number} ({self.request_status})"


class PurchaseOrder(BusinessScopedModel, TimeStampedModel):
    branch = models.ForeignKey(
        "organisation.Branch", on_delete=models.PROTECT, related_name="purchase_orders"
    )
    supplier = models.ForeignKey(
        "suppliers.Supplier", on_delete=models.PROTECT, related_name="purchase_orders"
    )
    purchase_order_number = models.CharField(max_length=32, unique=True, db_index=True)
    order_date = models.DateField()
    expected_delivery_date = models.DateField(null=True, blank=True)
    status = models.CharField(
        max_length=24, choices=PurchaseOrderStatus.choices,
        default=PurchaseOrderStatus.DRAFT, db_index=True,
    )
    subtotal = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    tax_total = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    grand_total = models.DecimalField(
        max_digits=18, decimal_places=2, default=Decimal("0.00")
    )
    currency_code = models.CharField(max_length=3, default="PGK")
    created_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, related_name="purchase_orders_created"
    )
    approved_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, null=True, blank=True,
        related_name="purchase_orders_approved",
    )
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "purchase_orders"
        ordering = ["-order_date", "-created_at"]
        indexes = [models.Index(fields=["business", "status"])]

    def __str__(self) -> str:
        return f"{self.purchase_order_number} ({self.status})"


class PurchaseOrderItem(TimeStampedModel):
    purchase_order = models.ForeignKey(
        PurchaseOrder, on_delete=models.CASCADE, related_name="items"
    )
    product = models.ForeignKey(
        "products.Product", on_delete=models.PROTECT, null=True, blank=True
    )
    description_snapshot = models.CharField(max_length=255)
    quantity_ordered = models.DecimalField(max_digits=18, decimal_places=3)
    unit_cost = models.DecimalField(max_digits=18, decimal_places=2)
    line_total = models.DecimalField(max_digits=18, decimal_places=2)
    quantity_received = models.DecimalField(
        max_digits=18, decimal_places=3, default=Decimal("0.000")
    )

    class Meta:
        db_table = "purchase_order_items"
        ordering = ["created_at"]

    def __str__(self) -> str:
        return f"{self.purchase_order.purchase_order_number} item {self.pk}"


class GoodsReceipt(BusinessScopedModel, TimeStampedModel):
    purchase_order = models.ForeignKey(
        PurchaseOrder, on_delete=models.PROTECT, related_name="goods_receipts"
    )
    receipt_number = models.CharField(max_length=32, unique=True, db_index=True)
    received_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, related_name="goods_receipts"
    )
    received_at = models.DateTimeField()
    status = models.CharField(
        max_length=24, choices=ReceiptStatus.choices, default=ReceiptStatus.EXPECTED
    )
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "goods_receipts"
        ordering = ["-received_at"]

    def __str__(self) -> str:
        return f"{self.receipt_number} ({self.status})"


class GoodsReceiptItem(TimeStampedModel):
    goods_receipt = models.ForeignKey(
        GoodsReceipt, on_delete=models.CASCADE, related_name="items"
    )
    purchase_order_item = models.ForeignKey(
        PurchaseOrderItem, on_delete=models.PROTECT, related_name="receipt_items"
    )
    quantity_received = models.DecimalField(max_digits=18, decimal_places=3)
    quantity_accepted = models.DecimalField(max_digits=18, decimal_places=3)
    quantity_rejected = models.DecimalField(
        max_digits=18, decimal_places=3, default=Decimal("0.000")
    )
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "goods_receipt_items"

    def __str__(self) -> str:
        return f"{self.goods_receipt.receipt_number} item {self.pk}"
