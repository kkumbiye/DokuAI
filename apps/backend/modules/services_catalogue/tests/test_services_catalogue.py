"""Tests for the services catalogue namespace."""

from decimal import Decimal

import pytest

from doku_platform.events.models import EventOutbox
from modules.organisation.models import Business
from modules.services_catalogue import selectors, services

pytestmark = pytest.mark.django_db


@pytest.fixture
def business():
    return Business.objects.create(name="Boroko Stationery & Printing")


def test_create_service_through_catalogue_namespace(business):
    service = services.create_service(
        business=business,
        service_code="SCAN-A4",
        name="Scan to PDF (A4)",
        standard_price=Decimal("1.50"),
    )

    assert service.service_code == "SCAN-A4"
    assert EventOutbox.objects.filter(
        event_type="service.created", aggregate_id=service.id
    ).exists()


def test_list_and_update_services(business):
    first = services.create_service(
        business=business, service_code="CPY-A4", name="Photocopy A4"
    )
    services.create_service(
        business=business, service_code="DSN-LOGO", name="Logo design"
    )

    listed = list(selectors.list_services(business.id, search="Photocopy"))
    assert listed == [first]

    updated = services.update_service(first, standard_price=Decimal("0.80"))
    updated.refresh_from_db()
    assert updated.standard_price == Decimal("0.80")


def test_get_service_is_business_scoped(business):
    other = Business.objects.create(name="Gordons Printery")
    service = services.create_service(
        business=business, service_code="CPY-A4", name="Photocopy A4"
    )

    assert selectors.get_service(business.id, service.id) == service
    assert selectors.get_service(other.id, service.id) is None
