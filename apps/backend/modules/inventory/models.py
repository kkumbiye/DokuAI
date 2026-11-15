"""Inventory domain: stock locations, balances, movements, adjustments, stocktakes.

Balances are a derived projection of the append-only movement ledger. Nothing
outside this module may write them directly; every change goes through
``modules.inventory.services``.
"""

from django.db import models

from doku_platform.api.exceptions import ImmutableRecord
from doku_platform.database.models import StatusModel, TimeStampedModel, UUIDModel


class StockLocation(TimeStampedModel, StatusModel):
    """A physical place stock is held: shop floor, store room, branch."""

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="stock_locations"
    )
    branch = models.ForeignKey(
        "organisation.Branch",
        on_delete=models.PROTECT,
        related_name="stock_locations",
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=200)
    location_code = models.CharField(max_length=32)
    description = models.TextField(blank=True)

    class Meta:
        db_table = "stock_locations"
        constraints = [
            models.UniqueConstraint(
                fields=["branch", "location_code"],
                name="unique_stock_location_code_per_branch",
            )
        ]

    def __str__(self):
        return f"{self.location_code} — {self.name}"


class StockBalance(UUIDModel):
    """Current quantity of one product at one location.

    There is no client write path: services recalculate this row from the
    movement ledger inside a locked transaction.
    """

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="stock_balances"
    )
    product = models.ForeignKey(
        "products.Product", on_delete=models.PROTECT, related_name="stock_balances"
    )
    stock_location = models.ForeignKey(
        StockLocation, on_delete=models.PROTECT, related_name="balances"
    )
    quantity_on_hand = models.DecimalField(max_digits=18, decimal_places=3, default=0)
    quantity_reserved = models.DecimalField(max_digits=18, decimal_places=3, default=0)
    quantity_available = models.DecimalField(max_digits=18, decimal_places=3, default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "stock_balances"
        constraints = [
            models.UniqueConstraint(
                fields=["product", "stock_location"], name="unique_balance_per_product_location"
            )
        ]

    def __str__(self):
        return f"{self.product_id} @ {self.stock_location_id}: {self.quantity_on_hand}"


class MovementType(models.TextChoices):
    RECEIPT = "receipt", "Receipt"
    SALE = "sale", "Sale"
    RETURN = "return", "Return"
    ADJUSTMENT = "adjustment", "Adjustment"
    TRANSFER = "transfer", "Transfer"
    WRITE_OFF = "write_off", "Write-off"
    OPENING_BALANCE = "opening_balance", "Opening Balance"


#: Sign convention for each movement type. ``quantity`` is stored signed, so
#: the ledger can be reconciled by simply summing it.
MOVEMENT_EFFECT: dict[str, int] = {
    MovementType.RECEIPT: 1,
    MovementType.RETURN: 1,
    MovementType.OPENING_BALANCE: 1,
    MovementType.SALE: -1,
    MovementType.ADJUSTMENT: -1,
    MovementType.TRANSFER: -1,
    MovementType.WRITE_OFF: -1,
}


class StockMovement(UUIDModel):
    """An immutable entry in the stock ledger. Append-only by design."""

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="stock_movements"
    )
    product = models.ForeignKey(
        "products.Product", on_delete=models.PROTECT, related_name="stock_movements"
    )
    stock_location = models.ForeignKey(
        StockLocation, on_delete=models.PROTECT, related_name="movements"
    )
    movement_type = models.CharField(
        max_length=32, choices=MovementType.choices, db_index=True
    )
    quantity = models.DecimalField(max_digits=18, decimal_places=3)
    unit_cost = models.DecimalField(max_digits=18, decimal_places=2, null=True, blank=True)
    source_type = models.CharField(max_length=64, blank=True, default="")
    source_id = models.UUIDField(null=True, blank=True, db_index=True)
    reason = models.TextField(blank=True, default="")
    performed_by = models.ForeignKey(
        "identity.User",
        on_delete=models.PROTECT,
        related_name="stock_movements_performed",
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        db_table = "stock_movements"
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["product", "stock_location", "created_at"])]

    def __str__(self):
        return f"{self.movement_type} {self.quantity} ({self.product_id})"

    def save(self, *args, **kwargs):
        if not self._state.adding:
            raise ImmutableRecord(
                "Stock movements are append-only and cannot be changed.",
                details={"id": str(self.pk)},
            )
        return super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise ImmutableRecord(
            "Stock movements are append-only and cannot be deleted.",
            details={"id": str(self.pk)},
        )


class AdjustmentStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    PENDING_APPROVAL = "pending_approval", "Pending approval"
    APPROVED = "approved", "Approved"
    REJECTED = "rejected", "Rejected"
    APPLIED = "applied", "Applied"


class StockAdjustment(TimeStampedModel):
    """A requested correction to counted stock, applied only after approval."""

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="stock_adjustments"
    )
    branch = models.ForeignKey(
        "organisation.Branch", on_delete=models.PROTECT, related_name="stock_adjustments"
    )
    adjustment_number = models.CharField(max_length=32)
    stock_location = models.ForeignKey(
        StockLocation, on_delete=models.PROTECT, related_name="adjustments"
    )
    reason = models.TextField(blank=True, default="")
    status = models.CharField(
        max_length=32,
        choices=AdjustmentStatus.choices,
        default=AdjustmentStatus.DRAFT,
        db_index=True,
    )
    requested_by = models.ForeignKey(
        "identity.User",
        on_delete=models.PROTECT,
        related_name="stock_adjustments_requested",
        null=True,
        blank=True,
    )
    approved_by = models.ForeignKey(
        "identity.User",
        on_delete=models.PROTECT,
        related_name="stock_adjustments_approved",
        null=True,
        blank=True,
    )
    approved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "stock_adjustments"
        constraints = [
            models.UniqueConstraint(
                fields=["business", "adjustment_number"],
                name="unique_adjustment_number_per_business",
            )
        ]

    def __str__(self):
        return self.adjustment_number


class StockAdjustmentItem(UUIDModel):
    """One counted product line of a stock adjustment."""

    adjustment = models.ForeignKey(
        StockAdjustment, on_delete=models.CASCADE, related_name="items"
    )
    product = models.ForeignKey(
        "products.Product", on_delete=models.PROTECT, related_name="stock_adjustment_items"
    )
    expected_quantity = models.DecimalField(max_digits=18, decimal_places=3, default=0)
    counted_quantity = models.DecimalField(max_digits=18, decimal_places=3, default=0)
    variance = models.DecimalField(max_digits=18, decimal_places=3, default=0)

    class Meta:
        db_table = "stock_adjustment_items"
        constraints = [
            models.UniqueConstraint(
                fields=["adjustment", "product"], name="unique_product_per_adjustment"
            )
        ]

    def __str__(self):
        return f"{self.product_id}: {self.variance}"


class StocktakeStatus(models.TextChoices):
    IN_PROGRESS = "in_progress", "In progress"
    COMPLETED = "completed", "Completed"
    CANCELLED = "cancelled", "Cancelled"


class Stocktake(TimeStampedModel):
    """A physical count. Completion is the only path allowed to go negative."""

    business = models.ForeignKey(
        "organisation.Business", on_delete=models.PROTECT, related_name="stocktakes"
    )
    branch = models.ForeignKey(
        "organisation.Branch", on_delete=models.PROTECT, related_name="stocktakes"
    )
    stocktake_number = models.CharField(max_length=32)
    stock_location = models.ForeignKey(
        StockLocation, on_delete=models.PROTECT, related_name="stocktakes"
    )
    status = models.CharField(
        max_length=32, choices=StocktakeStatus.choices, default=StocktakeStatus.IN_PROGRESS
    )
    started_by = models.ForeignKey(
        "identity.User",
        on_delete=models.PROTECT,
        related_name="stocktakes_started",
        null=True,
        blank=True,
    )
    completed_by = models.ForeignKey(
        "identity.User",
        on_delete=models.PROTECT,
        related_name="stocktakes_completed",
        null=True,
        blank=True,
    )
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "stocktakes"
        constraints = [
            models.UniqueConstraint(
                fields=["business", "stocktake_number"],
                name="unique_stocktake_number_per_business",
            )
        ]

    def __str__(self):
        return self.stocktake_number


class StocktakeItem(UUIDModel):
    """One counted product line of a stocktake."""

    stocktake = models.ForeignKey(Stocktake, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(
        "products.Product", on_delete=models.PROTECT, related_name="stocktake_items"
    )
    expected_quantity = models.DecimalField(max_digits=18, decimal_places=3, default=0)
    counted_quantity = models.DecimalField(max_digits=18, decimal_places=3, default=0)
    variance = models.DecimalField(max_digits=18, decimal_places=3, default=0)

    class Meta:
        db_table = "stocktake_items"
        constraints = [
            models.UniqueConstraint(
                fields=["stocktake", "product"], name="unique_product_per_stocktake"
            )
        ]

    def __str__(self):
        return f"{self.product_id}: {self.variance}"
