"""Payments module tests."""

from datetime import date
from decimal import Decimal

import pytest

from modules.identity.services import bootstrap_business
from modules.sales.models import SaleStatus
from modules.sales.services import create_sale


def _seed(business, owner):
    from modules.customers.models import Customer
    from modules.customers.services import ensure_account
    from modules.finance.services import ensure_default_chart_of_accounts
    from modules.inventory.models import StockLocation
    from modules.organisation.models import Branch
    from modules.products.models import Product

    branch = Branch.objects.create(
        business=business, branch_code="B1", name="Branch 1", is_primary=True
    )
    location = StockLocation.objects.create(
        business=business, branch=branch, location_code="A1", name="Shelf A1"
    )
    product = Product.objects.create(
        business=business,
        sku="PEN-001",
        name="Ballpoint Pen",
        selling_price=Decimal("2.50"),
        purchase_cost=Decimal("1.00"),
        track_inventory=True,
    )
    customer = Customer.objects.create(
        business=business,
        customer_type="Individual",
        first_name="Jane",
        last_name="Doe",
        credit_enabled=True,
    )
    ensure_account(business=business, customer=customer, currency_code="PGK")
    ensure_default_chart_of_accounts(business=business)
    return branch, location, product, customer


def _draft_sale(business, branch, owner, product, customer):
    return create_sale(
        business=business,
        branch=branch,
        cashier=owner,
        customer=customer,
        lines=[{"product": product.pk, "quantity": Decimal("2")}],
        discount_total=Decimal("0.00"),
    )


@pytest.mark.django_db
def test_record_payment_updates_sale_status():
    business, _, owner = bootstrap_business(
        business_name="PayCo", owner_username="p_owner", owner_password="pw"
    )
    branch, _, product, customer = _seed(business, owner)
    from modules.payments.models import PaymentStatus
    from modules.payments.services import record_payment

    sale = _draft_sale(business, branch, owner, product, customer)
    payment = record_payment(
        business=business,
        sale=sale,
        payment_method="Cash",
        amount=Decimal("2.00"),
        received_by=owner,
    )
    assert payment.payment_status == PaymentStatus.COMPLETED
    assert payment.payment_number.startswith("PMT-")
    sale.refresh_from_db()
    assert sale.payment_status == "Partially Paid"
    assert sale.sale_status == SaleStatus.PENDING_PAYMENT.value


@pytest.mark.django_db
def test_reverse_payment_and_double_reverse():
    business, _, owner = bootstrap_business(
        business_name="RevCo", owner_username="r_owner", owner_password="pw"
    )
    branch, _, product, customer = _seed(business, owner)
    from doku_platform.api.exceptions import DokuAPIError
    from modules.payments.services import record_payment, reverse_payment

    sale = _draft_sale(business, branch, owner, product, customer)
    payment = record_payment(
        business=business,
        sale=sale,
        payment_method="Cash",
        amount=Decimal("5.00"),
        received_by=owner,
    )
    sale.refresh_from_db()
    assert sale.payment_status == "Paid"
    payment = reverse_payment(payment, actor=owner, reason="wrong tender")
    assert payment.payment_status == "Reversed"
    sale.refresh_from_db()
    assert sale.payment_status == "Unpaid"
    with pytest.raises(DokuAPIError) as exc:
        reverse_payment(payment, actor=owner, reason="again")
    assert exc.value.api_code == "PAYMENT_ALREADY_PROCESSED"


@pytest.mark.django_db
def test_record_payment_rejects_completed_sale():
    business, _, owner = bootstrap_business(
        business_name="DoneCo", owner_username="d_owner", owner_password="pw"
    )
    branch, _, product, customer = _seed(business, owner)
    from doku_platform.api.exceptions import ConflictingState
    from modules.payments.services import record_payment
    from modules.sales.models import Sale

    sale = Sale.objects.create(
        business=business,
        branch=branch,
        sale_number="SALE-2026-000001",
        customer=customer,
        cashier=owner,
        sale_date=date.today(),
        subtotal=Decimal("5.00"),
        grand_total=Decimal("5.00"),
        sale_status="Completed",
        payment_status="Paid",
    )
    with pytest.raises(ConflictingState):
        record_payment(
            business=business,
            sale=sale,
            payment_method="Cash",
            amount=Decimal("5.00"),
            received_by=owner,
        )


@pytest.mark.django_db
def test_cash_session_open_close_variance():
    business, _, owner = bootstrap_business(
        business_name="CashCo", owner_username="c_owner", owner_password="pw"
    )
    branch, _, product, customer = _seed(business, owner)
    from doku_platform.api.exceptions import DokuAPIError
    from modules.payments.models import CashSessionStatus
    from modules.payments.services import (
        close_cash_session,
        open_cash_session,
        reconcile_cash_session,
        record_payment,
    )

    session = open_cash_session(
        business=business, branch=branch, opening_float=Decimal("50.00"), opened_by=owner
    )
    assert session.session_number.startswith("CSH-")
    with pytest.raises(DokuAPIError) as exc:
        open_cash_session(
            business=business, branch=branch, opening_float=Decimal("10.00"), opened_by=owner
        )
    assert exc.value.api_code == "DUPLICATE_REFERENCE"

    sale = _draft_sale(business, branch, owner, product, customer)
    record_payment(
        business=business,
        sale=sale,
        payment_method="Cash",
        amount=Decimal("5.00"),
        received_by=owner,
    )
    closed = close_cash_session(
        session, counted_cash=Decimal("53.00"), closed_by=owner, notes="end of day"
    )
    closed.refresh_from_db()
    assert closed.cash_session_status == CashSessionStatus.CLOSED
    assert closed.expected_cash == Decimal("55.00")
    assert closed.variance == Decimal("-2.00")
    reconciled = reconcile_cash_session(closed, actor=owner)
    assert reconciled.cash_session_status == CashSessionStatus.RECONCILED


@pytest.mark.django_db
def test_record_customer_payment_posts_journal():
    business, _, owner = bootstrap_business(
        business_name="AccCo", owner_username="a_owner", owner_password="pw"
    )
    branch, _, product, customer = _seed(business, owner)
    from modules.customers.models import CustomerAccountTransaction
    from modules.payments.services import record_customer_payment

    payment = record_customer_payment(
        business=business,
        customer=customer,
        payment_method="Cash",
        amount=Decimal("20.00"),
        received_by=owner,
    )
    assert payment.customer == customer
    tx = CustomerAccountTransaction.objects.filter(
        customer_account__customer=customer, transaction_type="payment"
    ).first()
    assert tx is not None
    assert tx.amount == Decimal("20.00")
