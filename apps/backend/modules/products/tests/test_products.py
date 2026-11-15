"""Tests for the product and service catalogue."""

from decimal import Decimal

import pytest

from doku_platform.api.exceptions import DokuAPIError
from doku_platform.events.models import EventOutbox
from modules.organisation.models import Business
from modules.products import services
from modules.products.models import ProductBarcode

pytestmark = pytest.mark.django_db


@pytest.fixture
def business():
    return Business.objects.create(name="Boroko Stationery & Printing")


def test_create_product_and_emit_event(business):
    product = services.create_product(
        business=business,
        sku="A4-80",
        name="A4 Copy Paper 80gsm",
        purchase_cost=Decimal("9.50"),
        selling_price=Decimal("12.50"),
    )

    assert product.sku == "A4-80"
    assert product.currency_code == "PGK"
    assert product.track_inventory is True
    assert product.selling_price == Decimal("12.50")
    assert EventOutbox.objects.filter(
        event_type="product.created", aggregate_id=product.id
    ).exists()


def test_duplicate_sku_is_rejected(business):
    services.create_product(business=business, sku="A4-80", name="Paper")

    with pytest.raises(DokuAPIError) as excinfo:
        services.create_product(business=business, sku="A4-80", name="Other paper")

    assert excinfo.value.api_code == "DUPLICATE_REFERENCE"
    assert excinfo.value.status_code == 409


def test_update_product(business):
    product = services.create_product(business=business, sku="PEN-01", name="Blue pen")

    updated = services.update_product(product, name="Blue ballpoint pen", reorder_level="12.000")

    updated.refresh_from_db()
    assert updated.name == "Blue ballpoint pen"
    assert updated.reorder_level == Decimal("12.000")
    assert updated.sku == "PEN-01"


def test_category_full_path(business):
    parent = services.create_category(business=business, name="Paper")
    child = services.create_category(
        business=business, name="Copy Paper", parent=parent
    )

    assert parent.full_path == "Paper"
    assert child.full_path == "Paper / Copy Paper"


def test_duplicate_category_at_same_level_is_rejected(business):
    parent = services.create_category(business=business, name="Paper")
    services.create_category(business=business, name="Copy Paper", parent=parent)

    with pytest.raises(DokuAPIError) as excinfo:
        services.create_category(business=business, name="Copy Paper", parent=parent)

    assert excinfo.value.api_code == "DUPLICATE_REFERENCE"


def test_update_category(business):
    category = services.create_category(business=business, name="Ink")

    updated = services.update_category(category, description="Printer inks")

    updated.refresh_from_db()
    assert updated.description == "Printer inks"


def test_create_and_update_service(business):
    service = services.create_service(
        business=business,
        service_code="CPY-A4",
        name="Photocopy A4",
        standard_price=Decimal("0.50"),
    )

    assert EventOutbox.objects.filter(
        event_type="service.created", aggregate_id=service.id
    ).exists()

    updated = services.update_service(service, standard_price=Decimal("0.60"))

    updated.refresh_from_db()
    assert updated.standard_price == Decimal("0.60")


def test_duplicate_service_code_is_rejected(business):
    services.create_service(business=business, service_code="CPY-A4", name="Copy")

    with pytest.raises(DokuAPIError) as excinfo:
        services.create_service(business=business, service_code="CPY-A4", name="Copy")

    assert excinfo.value.api_code == "DUPLICATE_REFERENCE"


def test_find_by_barcode_checks_product_and_barcode_table(business):
    first = services.create_product(
        business=business, sku="A4-80", name="Paper", barcode="9312345678901"
    )
    second = services.create_product(business=business, sku="PEN-01", name="Pen")
    ProductBarcode.objects.create(
        business=business, product=second, barcode_value="555000111"
    )

    assert services.find_by_barcode(business, "9312345678901") == first
    assert services.find_by_barcode(business, "555000111") == second
    assert services.find_by_barcode(business, "0000000000000") is None
