"""Tests for customer records, accounts and credit rules."""

from decimal import Decimal

import pytest
from django.contrib.auth import get_user_model

from doku_platform.api.exceptions import DokuAPIError
from doku_platform.events.models import EventOutbox
from modules.customers import services
from modules.customers.models import CustomerAccountTransaction
from modules.organisation.models import Business

pytestmark = pytest.mark.django_db


@pytest.fixture
def business():
    return Business.objects.create(name="Boroko Stationery & Printing")


@pytest.fixture
def customer(business):
    return services.create_customer(
        business=business, first_name="Ana", last_name="Kora"
    )


def test_create_customer_allocates_number_and_emits_event(business):
    customer = services.create_customer(
        business=business,
        customer_type="organisation",
        organisation_name="Konedobu Supplies",
        phone_number="+675 7000 0000",
    )

    assert customer.customer_number.startswith("CUS-")
    assert customer.customer_number.endswith("-000001")
    assert customer.display_name == "Konedobu Supplies"
    assert customer.is_organisation is True
    assert EventOutbox.objects.filter(
        event_type="customer.created", aggregate_id=customer.id
    ).exists()


def test_create_customer_increments_business_sequence(business):
    first = services.create_customer(business=business, first_name="Ana")
    second = services.create_customer(business=business, first_name="Bala")

    assert first.customer_number != second.customer_number
    assert second.customer_number.endswith("-000002")


def test_customer_numbers_are_scoped_per_business(business):
    other = Business.objects.create(name="Gordons Printery")

    mine = services.create_customer(business=business, first_name="Ana")
    theirs = services.create_customer(business=other, first_name="Bala")

    assert mine.customer_number.endswith("-000001")
    assert theirs.customer_number.endswith("-000001")


def test_update_customer_emits_updated_event(customer):
    updated = services.update_customer(customer, phone_number="+675 7123 4567")

    updated.refresh_from_db()
    assert updated.phone_number == "+675 7123 4567"
    assert EventOutbox.objects.filter(
        event_type="customer.updated", aggregate_id=customer.id
    ).exists()


def test_ensure_account_is_idempotent(business, customer):
    first = services.ensure_account(business=business, customer=customer)
    second = services.ensure_account(business=business, customer=customer)

    assert first.pk == second.pk
    assert first.currency_code == business.default_currency
    assert first.credit_limit == Decimal("0.00")


def test_charge_and_payment_move_the_outstanding_balance(business, customer):
    customer.credit_enabled = True
    customer.save(update_fields=["credit_enabled"])
    account = services.ensure_account(business=business, customer=customer)
    account.credit_limit = Decimal("500.00")
    account.save(update_fields=["credit_limit"])

    services.apply_account_transaction(
        business=business,
        customer=customer,
        transaction_type=CustomerAccountTransaction.CHARGE,
        amount=Decimal("120.50"),
    )
    services.apply_account_transaction(
        business=business,
        customer=customer,
        transaction_type=CustomerAccountTransaction.CHARGE,
        amount=Decimal("79.50"),
    )
    assert account.outstanding_balance == Decimal("200.00")

    services.record_customer_payment(
        business, customer, Decimal("50.00"), "cash", "RCT-001"
    )
    assert account.outstanding_balance == Decimal("150.00")


def test_adjustment_applies_as_signed_amount(business, customer):
    services.apply_account_transaction(
        business=business,
        customer=customer,
        transaction_type=CustomerAccountTransaction.ADJUSTMENT,
        amount=Decimal("-25.00"),
    )

    account = services.ensure_account(business=business, customer=customer)
    assert account.outstanding_balance == Decimal("-25.00")


def test_charge_beyond_credit_limit_is_rejected(business, customer):
    customer.credit_enabled = True
    customer.save(update_fields=["credit_enabled"])
    account = services.ensure_account(business=business, customer=customer)
    account.credit_limit = Decimal("100.00")
    account.save(update_fields=["credit_limit"])

    with pytest.raises(DokuAPIError) as excinfo:
        services.apply_account_transaction(
            business=business,
            customer=customer,
            transaction_type=CustomerAccountTransaction.CHARGE,
            amount=Decimal("150.00"),
        )

    assert excinfo.value.api_code == "CREDIT_LIMIT_EXCEEDED"
    assert excinfo.value.status_code == 409
    assert CustomerAccountTransaction.objects.count() == 0


def test_charge_requires_credit_enabled(business, customer):
    with pytest.raises(DokuAPIError) as excinfo:
        services.apply_account_transaction(
            business=business,
            customer=customer,
            transaction_type=CustomerAccountTransaction.CHARGE,
            amount=Decimal("10.00"),
        )

    assert excinfo.value.api_code == "CREDIT_LIMIT_EXCEEDED"


def test_payment_of_non_positive_amount_is_rejected(business, customer):
    with pytest.raises(DokuAPIError) as excinfo:
        services.apply_account_transaction(
            business=business,
            customer=customer,
            transaction_type=CustomerAccountTransaction.PAYMENT,
            amount=Decimal("0.00"),
        )

    assert excinfo.value.api_code == "VALIDATION_ERROR"


def test_record_customer_payment_attributes_the_actor(business, customer):
    User = get_user_model()
    actor = User.objects.create_user(
        username="cashier", email="cashier@example.pg", password="secret123"
    )

    entry = services.record_customer_payment(
        business, customer, Decimal("30.00"), "eftpos", "EFTPOS-9", actor
    )

    assert entry.transaction_type == CustomerAccountTransaction.PAYMENT
    assert entry.created_by_id == actor.id
    assert EventOutbox.objects.filter(
        event_type="customer.payment_recorded", aggregate_id=customer.id
    ).exists()


def test_add_contact_links_to_customer_business(customer):
    contact = services.add_contact(
        customer=customer, name="Ravi Nari", position="Purchasing", is_primary=True
    )

    assert contact.customer_id == customer.id
    assert contact.business_id == customer.business_id
