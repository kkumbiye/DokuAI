"""Inventory services. Every stock write happens here, inside a transaction.

The movement ledger is the source of truth and is append-only. ``StockBalance``
is a locked projection that is recalculated on each movement, so no client or
module can drift from the ledger.
"""

from decimal import Decimal

from django.db import IntegrityError, transaction
from django.db.models import ProtectedError
from django.utils import timezone

from doku_platform.api.exceptions import ConflictingState, DokuAPIError, ErrorCode
from doku_platform.core.money import as_str, money
from doku_platform.core.money import quantity as normalise_quantity
from doku_platform.database.sequences import next_reference
from doku_platform.events.services import emit
from modules.inventory.models import (
    MOVEMENT_EFFECT,
    AdjustmentStatus,
    MovementType,
    StockAdjustment,
    StockAdjustmentItem,
    StockBalance,
    StockLocation,
    StockMovement,
    Stocktake,
    StocktakeItem,
    StocktakeStatus,
)

#: Movement type -> domain event emitted in the same transaction.
EVENT_BY_MOVEMENT_TYPE: dict[str, str] = {
    MovementType.RECEIPT: "inventory.stock_received",
    MovementType.ADJUSTMENT: "inventory.stock_adjusted",
    MovementType.SALE: "inventory.stock_issued",
}

ADJUSTABLE_STATUSES = frozenset({AdjustmentStatus.DRAFT, AdjustmentStatus.PENDING_APPROVAL})


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _business(business):
    """Return a Business instance for a Business instance or its id."""
    from modules.organisation.models import Business

    if isinstance(business, Business):
        return business
    instance = Business.objects.filter(pk=business).first()
    if instance is None:
        raise DokuAPIError(
            "The business could not be found.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
            details={"business": str(business)},
        )
    return instance


def _resolve_location(business, location) -> StockLocation:
    if isinstance(location, StockLocation):
        instance = location
    else:
        instance = StockLocation.objects.filter(pk=location).first()
    if instance is None or instance.business_id != business.pk:
        raise DokuAPIError(
            "The stock location could not be found.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
            details={"location": str(location)},
        )
    return instance


def _resolve_product(business, product):
    """Resolve a product instance or id. The products module owns the table."""
    from modules.products.models import Product

    if isinstance(product, Product):
        instance = product
    else:
        instance = Product.objects.filter(pk=product).first()
    if instance is None:
        raise DokuAPIError(
            "The product could not be found.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
            details={"product": str(product)},
        )
    product_business_id = getattr(instance, "business_id", None)
    if product_business_id is not None and product_business_id != business.pk:
        raise DokuAPIError(
            "The product could not be found.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
            details={"product": str(product)},
        )
    return instance


def _resolve_branch(business, branch):
    from modules.organisation.models import Branch

    if branch is None:
        return None
    if isinstance(branch, Branch):
        instance = branch
    else:
        instance = Branch.objects.filter(pk=branch).first()
    if instance is None or instance.business_id != business.pk:
        raise DokuAPIError(
            "The branch could not be found.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
            details={"branch": str(branch)},
        )
    return instance


def _locked_balance(*, business, product, location) -> StockBalance:
    """Fetch the balance row for update, creating it exactly once."""
    lookup = {
        "business": business,
        "product": product,
        "stock_location": location,
    }
    balance = StockBalance.objects.select_for_update().filter(**lookup).first()
    if balance is not None:
        return balance
    try:
        with transaction.atomic():
            return StockBalance.objects.create(**lookup)
    except IntegrityError:
        return StockBalance.objects.select_for_update().get(**lookup)


def _coerce_movement_type(movement_type) -> str:
    try:
        return MovementType(movement_type).value
    except ValueError as exc:
        raise DokuAPIError(
            "Unknown movement type.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"movement_type": movement_type, "allowed": list(MovementType.values)},
        ) from exc


def _positive_quantity(value) -> Decimal:
    amount = normalise_quantity(value)
    if amount <= 0:
        raise DokuAPIError(
            "Quantity must be greater than zero.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"quantity": as_str(amount)},
        )
    return amount


def _apply_movement(
    *,
    business,
    product,
    location,
    movement_type: str,
    delta: Decimal,
    unit_cost=None,
    source_type: str = "",
    source_id=None,
    reason: str = "",
    performed_by=None,
    allow_negative: bool = False,
) -> StockMovement:
    """Append one movement and recalculate the balance from it."""
    balance = _locked_balance(business=business, product=product, location=location)
    projected = normalise_quantity(balance.quantity_on_hand + delta)
    if projected < 0 and not allow_negative:
        raise DokuAPIError(
            "There is not enough stock on hand to complete this movement.",
            code=ErrorCode.INSUFFICIENT_STOCK,
            status_code=409,
            details={
                "product": str(product.pk),
                "location": str(location.pk),
                "available": as_str(normalise_quantity(balance.quantity_available)),
                "requested": as_str(abs(delta)),
            },
        )

    movement = StockMovement.objects.create(
        business=business,
        product=product,
        stock_location=location,
        movement_type=movement_type,
        quantity=delta,
        unit_cost=money(unit_cost) if unit_cost is not None else None,
        source_type=source_type or "",
        source_id=source_id,
        reason=reason or "",
        performed_by=performed_by,
    )

    balance.quantity_on_hand = projected
    balance.quantity_available = normalise_quantity(projected - balance.quantity_reserved)
    balance.save(update_fields=["quantity_on_hand", "quantity_available", "updated_at"])

    event_type = EVENT_BY_MOVEMENT_TYPE.get(movement_type)
    if event_type:
        emit(
            event_type,
            "StockMovement",
            movement.id,
            {
                "movement_id": str(movement.id),
                "product_id": str(product.pk),
                "stock_location_id": str(location.pk),
                "movement_type": movement_type,
                "quantity": as_str(delta),
                "quantity_on_hand": as_str(balance.quantity_on_hand),
            },
            business=business,
        )
    return movement


# ---------------------------------------------------------------------------
# Contracted functions (MODULE_CONTRACTS.md)
# ---------------------------------------------------------------------------


@transaction.atomic
def record_movement(
    *,
    business,
    product,
    location,
    movement_type,
    quantity,
    unit_cost=None,
    source_type="",
    source_id=None,
    reason="",
    performed_by=None,
) -> StockMovement:
    """Append an immutable movement and update the matching balance.

    ``quantity`` is given as a positive amount; the effect on hand is derived
    from ``movement_type`` and stored signed. Negative resulting stock raises
    ``INSUFFICIENT_STOCK`` (409).
    """
    business_instance = _business(business)
    location_instance = _resolve_location(business_instance, location)
    product_instance = _resolve_product(business_instance, product)
    movement_type = _coerce_movement_type(movement_type)
    amount = _positive_quantity(quantity)

    delta = amount if MOVEMENT_EFFECT[movement_type] > 0 else -amount
    return _apply_movement(
        business=business_instance,
        product=product_instance,
        location=location_instance,
        movement_type=movement_type,
        delta=delta,
        unit_cost=unit_cost,
        source_type=source_type,
        source_id=source_id,
        reason=reason,
        performed_by=performed_by,
    )


@transaction.atomic
def reserve_stock(*, business, product, location, quantity) -> None:
    """Reserve available stock without moving it on hand."""
    business_instance = _business(business)
    location_instance = _resolve_location(business_instance, location)
    product_instance = _resolve_product(business_instance, product)
    amount = _positive_quantity(quantity)

    balance = _locked_balance(
        business=business_instance, product=product_instance, location=location_instance
    )
    if normalise_quantity(balance.quantity_available) < amount:
        raise DokuAPIError(
            "There is not enough available stock to reserve.",
            code=ErrorCode.INSUFFICIENT_STOCK,
            status_code=409,
            details={
                "product": str(product_instance.pk),
                "location": str(location_instance.pk),
                "available": as_str(normalise_quantity(balance.quantity_available)),
                "requested": as_str(amount),
            },
        )
    balance.quantity_reserved = normalise_quantity(balance.quantity_reserved + amount)
    balance.quantity_available = normalise_quantity(
        balance.quantity_on_hand - balance.quantity_reserved
    )
    balance.save(update_fields=["quantity_reserved", "quantity_available", "updated_at"])


@transaction.atomic
def release_stock(*, business, product, location, quantity) -> None:
    """Release a reservation, never below zero reserved."""
    business_instance = _business(business)
    location_instance = _resolve_location(business_instance, location)
    product_instance = _resolve_product(business_instance, product)
    amount = _positive_quantity(quantity)

    balance = _locked_balance(
        business=business_instance, product=product_instance, location=location_instance
    )
    reserved = normalise_quantity(balance.quantity_reserved - amount)
    balance.quantity_reserved = max(reserved, Decimal("0.000"))
    balance.quantity_available = normalise_quantity(
        balance.quantity_on_hand - balance.quantity_reserved
    )
    balance.save(update_fields=["quantity_reserved", "quantity_available", "updated_at"])


def available_quantity(*, business, product, location) -> Decimal:
    """Available (on hand less reserved) quantity for a product at a location."""
    business_id = getattr(business, "pk", business)
    product_id = getattr(product, "pk", product)
    location_id = getattr(location, "pk", location)
    balance = StockBalance.objects.filter(
        business_id=business_id,
        product_id=product_id,
        stock_location_id=location_id,
    ).first()
    if balance is None:
        return Decimal("0.000")
    return normalise_quantity(balance.quantity_available)


# ---------------------------------------------------------------------------
# Receipts from the API
# ---------------------------------------------------------------------------


@transaction.atomic
def record_receipt(
    *, business, product, location, quantity, unit_cost=None, reason="", performed_by=None
) -> StockMovement:
    """Record a goods receipt. ``product``/``location`` may be ids or instances."""
    return record_movement(
        business=business,
        product=product,
        location=location,
        movement_type=MovementType.RECEIPT,
        quantity=quantity,
        unit_cost=unit_cost,
        reason=reason,
        performed_by=performed_by,
    )


# ---------------------------------------------------------------------------
# Stock locations
# ---------------------------------------------------------------------------


@transaction.atomic
def create_stock_location(*, business, location_code, name, **fields) -> StockLocation:
    business_instance = _business(business)
    branch = _resolve_branch(business_instance, fields.get("branch"))
    if StockLocation.objects.filter(
        business=business_instance, branch=branch, location_code=location_code
    ).exists():
        raise DokuAPIError(
            "A stock location with this code already exists for the branch.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"location_code": location_code},
        )
    fields["branch"] = branch
    return StockLocation.objects.create(
        business=business_instance, location_code=location_code, name=name, **fields
    )


@transaction.atomic
def update_stock_location(location: StockLocation, **fields) -> StockLocation:
    business_instance = _business(location.business_id)
    if "branch" in fields:
        fields["branch"] = _resolve_branch(business_instance, fields["branch"])
    new_code = fields.get("location_code", location.location_code)
    new_branch = fields.get("branch", location.branch)
    duplicate = (
        StockLocation.objects.filter(
            business=business_instance, branch=new_branch, location_code=new_code
        )
        .exclude(pk=location.pk)
        .exists()
    )
    if duplicate:
        raise DokuAPIError(
            "A stock location with this code already exists for the branch.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"location_code": new_code},
        )
    for key, value in fields.items():
        setattr(location, key, value)
    location.save()
    return location


@transaction.atomic
def delete_stock_location(location: StockLocation) -> None:
    try:
        location.delete()
    except ProtectedError as exc:
        raise ConflictingState(
            "This stock location has stock history and cannot be deleted.",
            details={"location": str(location.pk)},
        ) from exc


# ---------------------------------------------------------------------------
# Stock adjustments
# ---------------------------------------------------------------------------


@transaction.atomic
def create_adjustment(
    *,
    business,
    stock_location,
    items=(),
    reason="",
    branch=None,
    requested_by=None,
    status=AdjustmentStatus.DRAFT,
) -> StockAdjustment:
    """Create an adjustment from counted quantities. No balance is touched."""
    business_instance = _business(business)
    location = _resolve_location(business_instance, stock_location)
    branch_instance = _resolve_branch(business_instance, branch) or location.branch
    if branch_instance is None:
        raise DokuAPIError(
            "A branch is required for a stock adjustment.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    if status not in ADJUSTABLE_STATUSES:
        raise DokuAPIError(
            "A new adjustment must start as draft or pending approval.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"status": status},
        )

    adjustment = StockAdjustment.objects.create(
        business=business_instance,
        branch=branch_instance,
        adjustment_number=next_reference(business_instance, "stock_adjustment", "ADJ"),
        stock_location=location,
        reason=reason or "",
        status=status,
        requested_by=requested_by,
    )

    seen: set = set()
    for entry in items:
        product = _resolve_product(business_instance, entry.get("product"))
        if product.pk in seen:
            raise DokuAPIError(
                "A product may only appear once in an adjustment.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"product": str(product.pk)},
            )
        seen.add(product.pk)
        counted = normalise_quantity(entry.get("counted_quantity"))
        expected = entry.get("expected_quantity")
        if expected is None:
            expected = _on_hand(business_instance, product, location)
        expected = normalise_quantity(expected)
        StockAdjustmentItem.objects.create(
            adjustment=adjustment,
            product=product,
            expected_quantity=expected,
            counted_quantity=counted,
            variance=normalise_quantity(counted - expected),
        )
    return adjustment


@transaction.atomic
def update_adjustment(adjustment: StockAdjustment, **fields) -> StockAdjustment:
    if adjustment.status not in ADJUSTABLE_STATUSES:
        raise ConflictingState(
            "Only draft or pending adjustments can be changed.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"current_status": adjustment.status},
        )
    business_instance = _business(adjustment.business_id)
    if "stock_location" in fields:
        fields["stock_location"] = _resolve_location(business_instance, fields["stock_location"])
    if "branch" in fields:
        fields["branch"] = _resolve_branch(business_instance, fields["branch"])
    for key, value in fields.items():
        setattr(adjustment, key, value)
    adjustment.save()
    return adjustment


@transaction.atomic
def delete_adjustment(adjustment: StockAdjustment) -> None:
    if adjustment.status != AdjustmentStatus.DRAFT:
        raise ConflictingState(
            "Only draft adjustments can be deleted.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"current_status": adjustment.status},
        )
    adjustment.delete()


@transaction.atomic
def approve_adjustment(adjustment: StockAdjustment, actor=None) -> StockAdjustment:
    """Apply one movement per non-zero variance, then mark the adjustment applied."""
    if adjustment.status not in ADJUSTABLE_STATUSES:
        raise ConflictingState(
            "Only draft or pending adjustments can be approved.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"current_status": adjustment.status},
        )
    business_instance = _business(adjustment.business_id)
    for item in adjustment.items.all():
        variance = normalise_quantity(item.counted_quantity - item.expected_quantity)
        item.variance = variance
        item.save(update_fields=["variance"])
        if variance == 0:
            continue
        _apply_movement(
            business=business_instance,
            product=item.product,
            location=adjustment.stock_location,
            movement_type=MovementType.ADJUSTMENT,
            delta=variance,
            source_type="stock_adjustment",
            source_id=adjustment.pk,
            reason=adjustment.reason,
            performed_by=actor,
        )
    adjustment.status = AdjustmentStatus.APPLIED
    adjustment.approved_by = actor
    adjustment.approved_at = timezone.now()
    adjustment.save(update_fields=["status", "approved_by", "approved_at", "updated_at"])
    return adjustment


# ---------------------------------------------------------------------------
# Stocktakes
# ---------------------------------------------------------------------------


def _on_hand(business, product, location) -> Decimal:
    balance = StockBalance.objects.filter(
        business=business, product=product, stock_location=location
    ).first()
    return normalise_quantity(balance.quantity_on_hand) if balance else Decimal("0.000")


@transaction.atomic
def start_stocktake(business, location, actor=None) -> Stocktake:
    """Open a stocktake, pre-populating lines from current balances."""
    business_instance = _business(business)
    location_instance = _resolve_location(business_instance, location)
    branch_instance = location_instance.branch
    if branch_instance is None:
        raise DokuAPIError(
            "A branch is required to start a stocktake.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    stocktake = Stocktake.objects.create(
        business=business_instance,
        branch=branch_instance,
        stocktake_number=next_reference(business_instance, "stocktake", "STK"),
        stock_location=location_instance,
        status=StocktakeStatus.IN_PROGRESS,
        started_by=actor,
    )
    balances = StockBalance.objects.filter(
        business=business_instance, stock_location=location_instance
    ).select_related("product")
    StocktakeItem.objects.bulk_create(
        [
            StocktakeItem(
                stocktake=stocktake,
                product_id=balance.product_id,
                expected_quantity=balance.quantity_on_hand,
                counted_quantity=balance.quantity_on_hand,
                variance=Decimal("0.000"),
            )
            for balance in balances
        ]
    )
    return stocktake


@transaction.atomic
def complete_stocktake(stocktake: Stocktake, actor=None, items=()) -> Stocktake:
    """Close a stocktake and post one adjustment movement per variance.

    This is the only path permitted to drive ``quantity_on_hand`` below zero:
    a physical count is authoritative even when the ledger disagrees.
    """
    if stocktake.status != StocktakeStatus.IN_PROGRESS:
        raise ConflictingState(
            "Only a stocktake in progress can be completed.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"current_status": stocktake.status},
        )
    business_instance = _business(stocktake.business_id)
    location = stocktake.stock_location

    counts: dict = {}
    for entry in items:
        product = _resolve_product(business_instance, entry.get("product"))
        counts[product.pk] = (product, normalise_quantity(entry.get("counted_quantity")))

    lines = {item.product_id: item for item in stocktake.items.select_related("product")}
    for product_id, (product, counted) in counts.items():
        line = lines.get(product_id)
        if line is None:
            line = StocktakeItem(
                stocktake=stocktake,
                product=product,
                expected_quantity=_on_hand(business_instance, product, location),
            )
            lines[product_id] = line
        line.counted_quantity = counted
        line.variance = normalise_quantity(counted - line.expected_quantity)
        line.save()

    for item in stocktake.items.select_related("product"):
        variance = normalise_quantity(item.counted_quantity - item.expected_quantity)
        if item.variance != variance:
            item.variance = variance
            item.save(update_fields=["variance"])
        if variance == 0:
            continue
        _apply_movement(
            business=business_instance,
            product=item.product,
            location=location,
            movement_type=MovementType.ADJUSTMENT,
            delta=variance,
            source_type="stocktake",
            source_id=stocktake.pk,
            reason=f"Stocktake {stocktake.stocktake_number}",
            performed_by=actor,
            allow_negative=True,
        )

    stocktake.status = StocktakeStatus.COMPLETED
    stocktake.completed_by = actor
    stocktake.completed_at = timezone.now()
    stocktake.save(
        update_fields=["status", "completed_by", "completed_at", "updated_at"]
    )
    return stocktake


@transaction.atomic
def cancel_stocktake(stocktake: Stocktake, actor=None) -> Stocktake:
    if stocktake.status != StocktakeStatus.IN_PROGRESS:
        raise ConflictingState(
            "Only a stocktake in progress can be cancelled.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"current_status": stocktake.status},
        )
    stocktake.status = StocktakeStatus.CANCELLED
    stocktake.completed_by = actor
    stocktake.completed_at = timezone.now()
    stocktake.save(
        update_fields=["status", "completed_by", "completed_at", "updated_at"]
    )
    return stocktake
