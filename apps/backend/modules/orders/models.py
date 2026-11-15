"""Orders domain models: orders, lines, status history and fulfilments."""

from decimal import Decimal

from django.db import models

from doku_platform.database.models import BusinessScopedModel, TimeStampedModel


class OrderType(models.TextChoices):
    RETAIL = "Retail", "Retail"
    PRINTING = "Printing", "Printing"
    WHOLESALE = "Wholesale", "Wholesale"
    SERVICE = "Service", "Service"
    SPECIAL_ORDER = "Special Order", "Special Order"


class OrderStatus(models.TextChoices):
    DRAFT = "Draft", "Draft"
    CONFIRMED = "Confirmed", "Confirmed"
    IN_PROGRESS = "In Progress", "In Progress"
    READY = "Ready", "Ready"
    FULFILLED = "Fulfilled", "Fulfilled"
    CANCELLED = "Cancelled", "Cancelled"

    @classmethod
    def transitions(cls) -> dict[str, set[str]]:
        return {
            cls.DRAFT: {cls.CONFIRMED, cls.CANCELLED},
            cls.CONFIRMED: {cls.IN_PROGRESS, cls.CANCELLED},
            cls.IN_PROGRESS: {cls.READY, cls.CANCELLED},
            cls.READY: {cls.FULFILLED},
            cls.FULFILLED: set(),
            cls.CANCELLED: set(),
        }


class FulfilmentStatus(models.TextChoices):
    PENDING = "Pending", "Pending"
    COMPLETED = "Completed", "Completed"
    CANCELLED = "Cancelled", "Cancelled"


class Order(BusinessScopedModel, TimeStampedModel):
    branch = models.ForeignKey(
        "organisation.Branch", on_delete=models.PROTECT, related_name="orders"
    )
    order_number = models.CharField(max_length=32, unique=True, db_index=True)
    customer = models.ForeignKey(
        "customers.Customer", on_delete=models.PROTECT, related_name="orders"
    )
    order_type = models.CharField(
        max_length=20, choices=OrderType.choices, default=OrderType.RETAIL
    )
    order_status = models.CharField(
        max_length=20, choices=OrderStatus.choices, default=OrderStatus.DRAFT,
        db_index=True,
    )
    order_date = models.DateField()
    required_date = models.DateField(null=True, blank=True)
    subtotal = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    discount_total = models.DecimalField(
        max_digits=18, decimal_places=2, default=Decimal("0.00")
    )
    tax_total = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    grand_total = models.DecimalField(
        max_digits=18, decimal_places=2, default=Decimal("0.00")
    )
    currency_code = models.CharField(max_length=3, default="PGK")
    created_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, related_name="orders_created"
    )
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "orders"
        ordering = ["-order_date", "-created_at"]
        indexes = [
            models.Index(fields=["business", "order_status"]),
            models.Index(fields=["business", "order_date"]),
        ]

    def __str__(self) -> str:
        return f"{self.order_number} ({self.order_status})"


class OrderItem(TimeStampedModel):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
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
        db_table = "order_items"
        ordering = ["line_number", "created_at"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(product__isnull=False) | models.Q(service__isnull=False),
                name="order_item_has_product_or_service",
            )
        ]

    def __str__(self) -> str:
        return f"{self.order.order_number} line {self.line_number}"


class OrderStatusHistory(TimeStampedModel):
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name="status_history"
    )
    previous_status = models.CharField(max_length=20)
    new_status = models.CharField(max_length=20)
    changed_by = models.ForeignKey("identity.User", on_delete=models.PROTECT)
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "order_status_history"
        ordering = ["created_at"]

    def __str__(self) -> str:
        return f"{self.order.order_number}: {self.previous_status} -> {self.new_status}"


class FulfilmentRecord(TimeStampedModel):
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name="fulfilments"
    )
    fulfilment_type = models.CharField(
        max_length=16, choices=[("Collection", "Collection"), ("Delivery", "Delivery"),
                                ("Partial", "Partial")],
        default="Collection",
    )
    status = models.CharField(
        max_length=16, choices=FulfilmentStatus.choices, default=FulfilmentStatus.PENDING
    )
    completed_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, null=True, blank=True
    )
    completed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "fulfilment_records"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.order.order_number} fulfilment ({self.status})"
