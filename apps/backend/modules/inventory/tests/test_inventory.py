"""Inventory service and ledger tests.

Product rows belong to the products module, which may still be under
construction. The whole module skips until ``products.Product`` exists.
"""

from decimal import Decimal

import pytest
from django.db import models as django_models

from doku_platform.api.exceptions import DokuAPIError, ErrorCode, ImmutableRecord
from modules.inventory import services
from modules.inventory.models import StockBalance, StockLocation, StockMovement

pytestmark = pytest.mark.django_db

products_models = pytest.importorskip(
    "modules.products.models", reason="the products app has no models yet"
)
Product = getattr(products_models, "Product", None)
if Product is None:
    pytest.skip("products.Product is not implemented yet", allow_module_level=True)


def _required_field_defaults(model) -> dict:
    """Fill non-nullable product fields so the test survives schema changes."""
    values: dict = {}
    for field in model._meta.concrete_fields:
        if field.name in {"id", "business", "name", "created_at", "updated_at"}:
            continue
        if not field.editable or field.has_default() or field.null or field.blank:
            continue
        if isinstance(field, django_models.DecimalField):
            values[field.name] = (
                Decimal("0.000") if field.decimal_places == 3 else Decimal("0.00")
            )
        elif isinstance(field, django_models.BooleanField):
            values[field.name] = False
        elif isinstance(field, django_models.IntegerField):
            values[field.name] = 0
        elif isinstance(field, django_models.CharField):
            values[field.name] = "TEST"
    return values


def _create_product(business, name: str):
    field_names = {field.name for field in Product._meta.concrete_fields}
    values = _required_field_defaults(Product)
    values["name"] = name
    if "sku" in field_names and "sku" not in values:
        values["sku"] = f"TEST-{name[:12]}"
    return Product.objects.create(business=business, **values)


@pytest.fixture
def business():
    from modules.organisation.models import Business

    return Business.objects.create(name="Doku Stationery")


@pytest.fixture
def branch(business):
    from modules.organisation.models import Branch

    return Branch.objects.create(business=business, branch_code="MAIN", name="Main Branch")


@pytest.fixture
def location(business, branch):
    return StockLocation.objects.create(
        business=business, branch=branch, name="Store Room", location_code="STORE"
    )


@pytest.fixture
def product(business):
    return _create_product(business, "A4 Copy Paper")


def test_receipt_increases_balance(business, product, location):
    movement = services.record_movement(
        business=business,
        product=product,
        location=location,
        movement_type="receipt",
        quantity=Decimal("10"),
        unit_cost=Decimal("12.50"),
        reason="Opening delivery",
    )

    balance = StockBalance.objects.get(product=product, stock_location=location)
    assert balance.quantity_on_hand == Decimal("10.000")
    assert balance.quantity_available == Decimal("10.000")
    assert movement.quantity == Decimal("10.000")
    assert movement.movement_type == "receipt"
    assert StockMovement.objects.filter(business=business).count() == 1


def test_sale_beyond_stock_raises_insufficient_stock(business, product, location):
    services.record_movement(
        business=business,
        product=product,
        location=location,
        movement_type="receipt",
        quantity=Decimal("2"),
    )

    with pytest.raises(DokuAPIError) as excinfo:
        services.record_movement(
            business=business,
            product=product,
            location=location,
            movement_type="sale",
            quantity=Decimal("3"),
        )

    error = excinfo.value
    assert error.api_code == ErrorCode.INSUFFICIENT_STOCK
    assert error.status_code == 409
    assert error.details["requested"] == "3.000"
    assert error.details["available"] == "2.000"

    balance = StockBalance.objects.get(product=product, stock_location=location)
    assert balance.quantity_on_hand == Decimal("2.000")
    assert StockMovement.objects.filter(movement_type="sale").count() == 0


def test_stocktake_completion_adjusts_balances(business, product, location):
    services.record_movement(
        business=business,
        product=product,
        location=location,
        movement_type="receipt",
        quantity=Decimal("5"),
    )

    stocktake = services.start_stocktake(business, location, actor=None)
    assert stocktake.status == "in_progress"
    line = stocktake.items.get(product=product)
    assert line.expected_quantity == Decimal("5.000")

    services.complete_stocktake(
        stocktake,
        actor=None,
        items=[{"product": product.pk, "counted_quantity": Decimal("2")}],
    )

    balance = StockBalance.objects.get(product=product, stock_location=location)
    assert balance.quantity_on_hand == Decimal("2.000")
    stocktake.refresh_from_db()
    assert stocktake.status == "completed"
    assert stocktake.completed_at is not None
    adjustment = StockMovement.objects.get(movement_type="adjustment")
    assert adjustment.quantity == Decimal("-3.000")
    assert adjustment.source_type == "stocktake"
    assert adjustment.source_id == stocktake.pk


def test_stocktake_completion_may_drive_stock_negative(business, product, location):
    services.record_movement(
        business=business,
        product=product,
        location=location,
        movement_type="receipt",
        quantity=Decimal("5"),
    )
    stocktake = services.start_stocktake(business, location, actor=None)
    services.record_movement(
        business=business,
        product=product,
        location=location,
        movement_type="sale",
        quantity=Decimal("4"),
    )

    services.complete_stocktake(
        stocktake,
        actor=None,
        items=[{"product": product.pk, "counted_quantity": Decimal("1")}],
    )

    balance = StockBalance.objects.get(product=product, stock_location=location)
    assert balance.quantity_on_hand == Decimal("-3.000")


def test_movement_rows_are_never_updated(business, product, location):
    first = services.record_movement(
        business=business,
        product=product,
        location=location,
        movement_type="receipt",
        quantity=Decimal("5"),
    )
    services.record_movement(
        business=business,
        product=product,
        location=location,
        movement_type="receipt",
        quantity=Decimal("3"),
    )

    first.refresh_from_db()
    assert first.quantity == Decimal("5.000")
    assert StockMovement.objects.filter(business=business).count() == 2

    first.reason = "silently rewritten"
    with pytest.raises(ImmutableRecord):
        first.save()
    with pytest.raises(ImmutableRecord):
        first.delete()
