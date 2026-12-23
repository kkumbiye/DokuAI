"""Read-side queries for the inventory domain. No writes happen here."""

from datetime import date
from decimal import Decimal

from django.core.exceptions import FieldError
from django.db.models import Q, Sum

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.core.money import as_str, money
from doku_platform.core.money import quantity as normalise_quantity
from modules.inventory.models import StockBalance, StockLocation, StockMovement, Stocktake


def _business_id(business):
    return getattr(business, "pk", business)


def _parse_date(value, field: str) -> date:
    try:
        return date.fromisoformat(str(value))
    except (TypeError, ValueError) as exc:
        raise DokuAPIError(
            "Dates must be provided as YYYY-MM-DD.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={field: str(value)},
        ) from exc


def _apply_search(queryset, search):
    """Search product name/SKU without assuming both fields exist yet."""
    if not search:
        return queryset
    try:
        return queryset.filter(
            Q(product__name__icontains=search) | Q(product__sku__icontains=search)
        )
    except FieldError:
        return queryset.filter(product__name__icontains=search)


def stock_balances_for(business, location=None, search=None, product=None, low_stock=False):
    """Balances for a business, optionally narrowed by location/product/search."""
    queryset = StockBalance.objects.filter(business_id=_business_id(business)).select_related(
        "product", "stock_location"
    )
    if location:
        queryset = queryset.filter(stock_location_id=getattr(location, "pk", location))
    if product:
        queryset = queryset.filter(product_id=getattr(product, "pk", product))
    queryset = _apply_search(queryset, search)
    if low_stock:
        low_products = low_stock_products(business, location=location)
        low_ids = [product.pk for product in low_products]
        queryset = queryset.filter(product_id__in=low_ids)
    return queryset.order_by("stock_location__location_code", "product__name")


def movements_for(
    business,
    product=None,
    location=None,
    movement_type=None,
    start_date=None,
    end_date=None,
    search=None,
):
    """The append-only movement ledger, newest first."""
    queryset = StockMovement.objects.filter(business_id=_business_id(business)).select_related(
        "product", "stock_location", "performed_by"
    )
    if product:
        queryset = queryset.filter(product_id=getattr(product, "pk", product))
    if location:
        queryset = queryset.filter(stock_location_id=getattr(location, "pk", location))
    if movement_type:
        queryset = queryset.filter(movement_type=movement_type)
    if start_date:
        queryset = queryset.filter(created_at__date__gte=_parse_date(start_date, "start_date"))
    if end_date:
        queryset = queryset.filter(created_at__date__lte=_parse_date(end_date, "end_date"))
    queryset = _apply_search(queryset, search)
    return queryset.order_by("-created_at")


def low_stock_products(business, location=None) -> list:
    """Products tracked in inventory whose total on-hand quantity is at or below their reorder level.

    A reorder level of zero means inventory is not tracked for the product and
    is never reported as low stock.  Products with balances in several
    locations are compared by their aggregate on-hand quantity, so the result
    is de-duplicated per product.
    """
    business_id = _business_id(business)
    balances = StockBalance.objects.filter(business_id=business_id).select_related("product")
    if location:
        balances = balances.filter(stock_location_id=getattr(location, "pk", location))
    on_hand: dict = {}
    reorder_by_product: dict = {}
    product_by_id: dict = {}
    for balance in balances:
        product = balance.product
        if product is None or product.pk is None or not product.track_inventory:
            continue
        if product.pk not in on_hand:
            on_hand[product.pk] = Decimal("0")
            reorder_by_product[product.pk] = product.reorder_level
            product_by_id[product.pk] = product
        on_hand[product.pk] += balance.quantity_on_hand
    low_products: list = []
    for product_id, quantity in on_hand.items():
        reorder_level = reorder_by_product.get(product_id)
        if reorder_level is None or reorder_level <= 0:
            continue
        if quantity > reorder_level:
            continue
        low_products.append(product_by_id[product_id])
    return low_products


def stock_locations_for(business, branch=None, include_inactive=False):
    queryset = StockLocation.objects.filter(business_id=_business_id(business))
    if branch:
        queryset = queryset.filter(branch_id=getattr(branch, "pk", branch))
    if not include_inactive:
        queryset = queryset.filter(status="active")
    return queryset.order_by("location_code")


def adjustments_for(business, location=None, status=None):
    from modules.inventory.models import StockAdjustment

    queryset = StockAdjustment.objects.filter(
        business_id=_business_id(business)
    ).select_related("stock_location", "branch", "requested_by", "approved_by")
    if location:
        queryset = queryset.filter(stock_location_id=getattr(location, "pk", location))
    if status:
        queryset = queryset.filter(status=status)
    return queryset.order_by("-created_at")


def stocktakes_for(business, location=None, status=None):
    queryset = Stocktake.objects.filter(business_id=_business_id(business)).select_related(
        "stock_location", "branch", "started_by", "completed_by"
    )
    if location:
        queryset = queryset.filter(stock_location_id=getattr(location, "pk", location))
    if status:
        queryset = queryset.filter(status=status)
    return queryset.order_by("-created_at")


def _latest_unit_costs(business_id) -> dict:
    costs: dict = {}
    rows = (
        StockMovement.objects.filter(business_id=business_id)
        .exclude(unit_cost__isnull=True)
        .order_by("created_at")
        .values_list("product_id", "stock_location_id", "unit_cost")
    )
    for product_id, location_id, unit_cost in rows:
        costs[(product_id, location_id)] = unit_cost
    return costs


def valuation(business) -> Decimal:
    """Total cost value of stock on hand, at each line's latest receipt cost."""
    business_id = _business_id(business)
    costs = _latest_unit_costs(business_id)
    total = Decimal("0.00")
    for balance in StockBalance.objects.filter(business_id=business_id).select_related("product"):
        unit_cost = costs.get((balance.product_id, balance.stock_location_id))
        if unit_cost is None:
            unit_cost = getattr(balance.product, "purchase_cost", None) or Decimal("0.00")
        total += normalise_quantity(balance.quantity_on_hand) * Decimal(unit_cost)
    return money(total)


def valuation_summary(business) -> dict:
    """Summary shape for ``GET /api/v1/inventory/valuation/``."""
    business_id = _business_id(business)
    aggregates = StockBalance.objects.filter(business_id=business_id).aggregate(
        units=Sum("quantity_on_hand")
    )
    return {
        "total_cost_value": as_str(valuation(business)),
        "total_units": as_str(normalise_quantity(aggregates["units"] or 0)),
        "product_count": StockBalance.objects.filter(business_id=business_id)
        .values("product_id")
        .distinct()
        .count(),
    }
