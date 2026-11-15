"""Orders module tests."""

from decimal import Decimal

import pytest

from modules.identity.services import bootstrap_business


def _seed(business, owner):
    from modules.customers.models import Customer
    from modules.customers.services import ensure_account
    from modules.organisation.models import Branch
    from modules.products.models import Product

    branch = Branch.objects.create(
        business=business, branch_code="B1", name="Branch 1", is_primary=True
    )
    product = Product.objects.create(
        business=business,
        sku="PEN-001",
        name="Ballpoint Pen",
        selling_price=Decimal("2.50"),
        purchase_cost=Decimal("1.00"),
        track_inventory=False,
    )
    customer = Customer.objects.create(
        business=business,
        customer_type="Individual",
        first_name="Jane",
        last_name="Doe",
    )
    ensure_account(business=business, customer=customer, currency_code="PGK")
    return branch, product, customer


def _order(business, branch, owner, product, customer):
    from modules.orders.services import create_order

    return create_order(
        business=business,
        branch=branch,
        customer=customer,
        created_by=owner,
        lines=[{"product": product.pk, "quantity": Decimal("4")}],
        order_type="Retail",
        notes="first order",
    )


@pytest.mark.django_db
def test_order_totals_and_history():
    business, _, owner = bootstrap_business(
        business_name="OrdCo", owner_username="o_owner", owner_password="pw"
    )
    branch, product, customer = _seed(business, owner)
    from modules.orders.models import OrderStatus, OrderStatusHistory
    from modules.orders.services import add_order_item

    order = _order(business, branch, owner, product, customer)
    assert order.order_number.startswith("ORD-")
    assert order.order_status == OrderStatus.DRAFT
    assert order.subtotal == Decimal("10.00")
    assert order.grand_total == Decimal("10.00")
    add_order_item(
        order,
        product=product,
        quantity_qty=Decimal("2"),
        unit_price=Decimal("2.00"),
    )
    order.refresh_from_db()
    assert order.items.count() == 2
    assert order.subtotal == Decimal("14.00")
    history = order.status_history.all()
    assert history.count() == 1
    assert isinstance(history.first(), OrderStatusHistory)


@pytest.mark.django_db
def test_invalid_transition_rejected():
    business, _, owner = bootstrap_business(
        business_name="BadCo", owner_username="b_owner", owner_password="pw"
    )
    branch, product, customer = _seed(business, owner)
    from doku_platform.api.exceptions import ConflictingState
    from modules.orders.services import transition_order

    order = _order(business, branch, owner, product, customer)
    with pytest.raises(ConflictingState) as exc:
        transition_order(order, "Fulfilled", actor=owner)
    assert exc.value.api_code == "INVALID_WORKFLOW_TRANSITION"


@pytest.mark.django_db
def test_full_lifecycle_with_history_and_fulfilment():
    business, _, owner = bootstrap_business(
        business_name="LifeCo", owner_username="l_owner", owner_password="pw"
    )
    branch, product, customer = _seed(business, owner)
    from modules.orders.models import FulfilmentRecord
    from modules.orders.services import (
        complete_order,
        record_fulfilment,
        transition_order,
    )

    order = _order(business, branch, owner, product, customer)
    order = transition_order(order, "Confirmed", actor=owner, notes="confirmed by phone")
    order = transition_order(order, "In Progress", actor=owner)
    record_fulfilment(order, fulfilment_type="Delivery", actor=owner, notes="courier booked")
    order = transition_order(order, "Ready", actor=owner)
    order = complete_order(order, actor=owner, fulfilment_type="Delivery")
    assert order.order_status == "Fulfilled"
    fulfilment = order.fulfilments.first()
    assert fulfilment.fulfilment_type == "Delivery"
    assert fulfilment.status == "Completed"
    history = order.status_history.order_by("created_at")
    statuses = list(history.values_list("new_status", flat=True))
    assert statuses == ["Draft", "Confirmed", "In Progress", "Ready", "Fulfilled"]
    complete_fulfilments = FulfilmentRecord.objects.filter(
        order=order, status="Completed"
    )
    assert complete_fulfilments.count() == 1


@pytest.mark.django_db
def test_cancel_order_and_terminal_lock():
    business, _, owner = bootstrap_business(
        business_name="TermCo", owner_username="t_owner", owner_password="pw"
    )
    branch, product, customer = _seed(business, owner)
    from doku_platform.api.exceptions import ConflictingState
    from modules.orders.services import cancel_order, transition_order

    order = _order(business, branch, owner, product, customer)
    order = cancel_order(order, actor=owner, reason="no longer needed")
    assert order.order_status == "Cancelled"
    with pytest.raises(ConflictingState):
        transition_order(order, "Confirmed", actor=owner)
