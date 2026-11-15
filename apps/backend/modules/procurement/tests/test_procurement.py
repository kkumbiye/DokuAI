"""Procurement module tests."""

from decimal import Decimal

import pytest

from modules.identity.services import bootstrap_business


def _seed(business, owner):
    from modules.finance.services import ensure_default_chart_of_accounts
    from modules.inventory.models import StockLocation
    from modules.organisation.models import Branch
    from modules.products.models import Product
    from modules.suppliers.models import Supplier

    branch = Branch.objects.create(
        business=business, branch_code="B1", name="Branch 1", is_primary=True
    )
    StockLocation.objects.create(
        business=business, branch=branch, location_code="A1", name="Shelf A1"
    )
    product = Product.objects.create(
        business=business,
        sku="PAPER-A4",
        name="A4 Paper Ream",
        selling_price=Decimal("15.00"),
        purchase_cost=Decimal("9.00"),
        track_inventory=True,
    )
    supplier = Supplier.objects.create(business=business, name="Highlands Paper Ltd")
    ensure_default_chart_of_accounts(business=business)
    return branch, product, supplier


@pytest.mark.django_db
def test_purchase_request_flow():
    business, _, owner = bootstrap_business(
        business_name="ReqCo", owner_username="rq_owner", owner_password="pw"
    )
    branch, product, supplier = _seed(business, owner)
    from modules.procurement.models import RequestStatus
    from modules.procurement.services import (
        create_purchase_request,
        decide_purchase_request,
        submit_purchase_request,
    )

    request = create_purchase_request(
        business=business, branch=branch, requested_by=owner, reason="stock low"
    )
    assert request.request_number.startswith("PR-")
    assert request.request_status == RequestStatus.DRAFT
    request = submit_purchase_request(request, actor=owner)
    assert request.request_status == RequestStatus.SUBMITTED
    request = decide_purchase_request(request, decision="Approved", actor=owner)
    assert request.request_status == RequestStatus.APPROVED


@pytest.mark.django_db
def test_purchase_order_totals_and_approval():
    business, _, owner = bootstrap_business(
        business_name="POCo", owner_username="po_owner", owner_password="pw"
    )
    branch, product, supplier = _seed(business, owner)
    from modules.procurement.models import PurchaseOrderStatus
    from modules.procurement.services import (
        approve_purchase_order,
        create_purchase_order,
        submit_purchase_order,
    )

    order = create_purchase_order(
        business=business,
        branch=branch,
        supplier=supplier,
        created_by=owner,
        lines=[
            {"product": product.pk, "quantity_ordered": Decimal("10")},
            {
                "product": product.pk,
                "quantity_ordered": Decimal("5"),
                "unit_cost": Decimal("8.00"),
            },
        ],
        tax_total=Decimal("10.00"),
    )
    assert order.purchase_order_number.startswith("PO-")
    assert order.subtotal == Decimal("130.00")
    assert order.grand_total == Decimal("140.00")
    assert order.items.first().quantity_received == 0
    order = submit_purchase_order(order, actor=owner)
    assert order.status == PurchaseOrderStatus.SUBMITTED
    order = approve_purchase_order(order, actor=owner)
    assert order.status == PurchaseOrderStatus.APPROVED
    assert order.approved_by == owner


@pytest.mark.django_db
def test_goods_receipt_creates_stock_and_payable():
    business, _, owner = bootstrap_business(
        business_name="GRNco", owner_username="g_owner", owner_password="pw"
    )
    branch, product, supplier = _seed(business, owner)
    from modules.finance.models import Payable
    from modules.inventory.models import StockBalance
    from modules.procurement.services import (
        approve_purchase_order,
        create_goods_receipt,
        create_purchase_order,
        submit_purchase_order,
    )

    order = create_purchase_order(
        business=business,
        branch=branch,
        supplier=supplier,
        created_by=owner,
        lines=[{"product": product.pk, "quantity_ordered": Decimal("20")}],
    )
    item = order.items.first()
    submit_purchase_order(order, actor=owner)
    approve_purchase_order(order, actor=owner)

    receipt = create_goods_receipt(
        order,
        lines=[
            {"purchase_order_item": item.pk, "quantity_received": Decimal("15")}
        ],
        actor=owner,
        notes="partial delivery",
    )
    assert receipt.receipt_number.startswith("GRN-")
    order.refresh_from_db()
    assert order.status == "Partially Received"
    item.refresh_from_db()
    assert item.quantity_received == Decimal("15")
    balance = StockBalance.objects.get(product=product, stock_location__branch=branch)
    assert balance.quantity_on_hand == Decimal("15.000")
    payable = Payable.objects.filter(
        supplier=supplier, source_type="goods_receipt", source_id=receipt.pk
    ).first()
    assert payable is not None
    assert payable.original_amount == Decimal("135.00")
    assert payable.outstanding_amount == Decimal("135.00")

    full = create_goods_receipt(
        order,
        lines=[
            {"purchase_order_item": item.pk, "quantity_received": Decimal("5")}
        ],
        actor=owner,
    )
    order.refresh_from_db()
    assert order.status == "Fully Received"
    assert full.receipt_number != receipt.receipt_number


@pytest.mark.django_db
def test_over_receipt_rejected():
    business, _, owner = bootstrap_business(
        business_name="OverCo", owner_username="ov_owner", owner_password="pw"
    )
    branch, product, supplier = _seed(business, owner)
    from doku_platform.api.exceptions import DokuAPIError
    from modules.procurement.services import (
        approve_purchase_order,
        create_goods_receipt,
        create_purchase_order,
        submit_purchase_order,
    )

    order = create_purchase_order(
        business=business,
        branch=branch,
        supplier=supplier,
        created_by=owner,
        lines=[{"product": product.pk, "quantity_ordered": Decimal("10")}],
    )
    item = order.items.first()
    submit_purchase_order(order, actor=owner)
    approve_purchase_order(order, actor=owner)
    with pytest.raises(DokuAPIError) as exc:
        create_goods_receipt(
            order,
            lines=[
                {"purchase_order_item": item.pk, "quantity_received": Decimal("11")}
            ],
            actor=owner,
        )
    assert exc.value.api_code == "VALIDATION_ERROR"
