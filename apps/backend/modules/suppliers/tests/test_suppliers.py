"""Tests for supplier records and contacts."""

import pytest

from doku_platform.events.models import EventOutbox
from modules.organisation.models import Business
from modules.suppliers import selectors, services

pytestmark = pytest.mark.django_db


@pytest.fixture
def business():
    return Business.objects.create(name="Boroko Stationery & Printing")


def test_create_supplier_allocates_number_and_emits_event(business):
    supplier = services.create_supplier(
        business=business,
        name="Papua Paper Merchants",
        contact_person="Mary Wari",
        email="sales@papapaper.example.pg",
        payment_terms="Net 30",
    )

    assert supplier.supplier_number.startswith("SUP-")
    assert supplier.supplier_number.endswith("-000001")
    assert supplier.payment_terms == "Net 30"
    assert EventOutbox.objects.filter(
        event_type="supplier.created", aggregate_id=supplier.id
    ).exists()


def test_supplier_numbers_increment_per_business(business):
    first = services.create_supplier(business=business, name="First")
    second = services.create_supplier(business=business, name="Second")

    assert first.supplier_number != second.supplier_number
    assert second.supplier_number.endswith("-000002")


def test_update_supplier(business):
    supplier = services.create_supplier(business=business, name="Ink World")

    updated = services.update_supplier(
        supplier, phone_number="+675 7555 1234", payment_terms="Net 14"
    )

    updated.refresh_from_db()
    assert updated.name == "Ink World"
    assert updated.phone_number == "+675 7555 1234"
    assert updated.payment_terms == "Net 14"


def test_add_contact_links_supplier_and_business(business):
    supplier = services.create_supplier(business=business, name="Ink World")

    contact = services.add_contact(
        supplier=supplier,
        name="Tom Kila",
        position="Account manager",
        phone_number="+675 7111 2222",
        is_primary=True,
    )

    assert contact.supplier_id == supplier.id
    assert contact.business_id == supplier.business_id
    assert list(selectors.list_contacts(business.id, supplier.id)) == [contact]


def test_supplier_payables_degrade_to_empty_list(business):
    supplier = services.create_supplier(business=business, name="Ink World")

    assert selectors.supplier_transactions(supplier) == []
    assert selectors.supplier_purchase_orders(supplier) == []
