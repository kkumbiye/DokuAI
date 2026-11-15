"""Sales module tests."""

from datetime import date
from decimal import Decimal

import pytest

from modules.identity.services import bootstrap_business
from modules.sales.services import complete_refund, complete_sale, create_refund


def _seed(business, owner):
    from modules.customers.models import Customer
    from modules.customers.services import ensure_account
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
        barcode="1234567890123",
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
    from modules.finance.services import ensure_default_chart_of_accounts

    ensure_default_chart_of_accounts(business=business)
    return branch, location, product, customer


def _open_stock(business, product, location, qty, owner):
    from modules.inventory.services import record_receipt

    return record_receipt(
        business=business,
        product=product,
        location=location,
        quantity=qty,
        reason="seed",
        performed_by=owner,
    )


@pytest.mark.django_db
def test_sale_totals_computed_server_side():
    business, _, owner = bootstrap_business(
        business_name="Totals Co", owner_username="t_owner", owner_password="pw"
    )
    branch, location, product, customer = _seed(business, owner)
    from modules.sales.services import create_sale

    sale = create_sale(
        business=business,
        branch=branch,
        cashier=owner,
        lines=[
            {"product": product.pk, "quantity": Decimal("3")},
            {
                "product": product.pk,
                "quantity": Decimal("2"),
                "unit_price": Decimal("1.00"),
                "discount_amount": Decimal("0.50"),
            },
        ],
        discount_total=Decimal("0.00"),
    )
    assert sale.subtotal == Decimal("9.50")
    assert sale.discount_total == Decimal("0.50")
    assert sale.grand_total == Decimal("9.00")


@pytest.mark.django_db
def test_complete_sale_creates_receipt_journal_stock_movement():
    business, _, owner = bootstrap_business(
        business_name="SaleCo", owner_username="s_owner", owner_password="pw"
    )
    branch, location, product, customer = _seed(business, owner)
    _open_stock(business, product, location, Decimal("10"), owner)
    from modules.sales.services import complete_sale, create_sale

    sale = create_sale(
        business=business,
        branch=branch,
        cashier=owner,
        customer=customer,
        lines=[{"product": product.pk, "quantity": Decimal("1")}],
        discount_total=Decimal("0.00"),
    )
    sale = complete_sale(
        sale,
        actor=owner,
        payments=[{"payment_method": "Cash", "amount": Decimal("2.50")}],
    )
    sale.refresh_from_db()
    assert sale.sale_status == "Completed"
    assert sale.payment_status == "Paid"
    assert sale.receipt is not None
    assert sale.journal_reference
    from modules.inventory.models import StockBalance

    bal = StockBalance.objects.get(product=product, stock_location=location)
    assert bal.quantity_on_hand == Decimal("9.000")


@pytest.mark.django_db
def test_insufficient_stock_blocks_completion():
    business, _, owner = bootstrap_business(
        business_name="StockCo", owner_username="st_owner", owner_password="pw"
    )
    branch, location, product, customer = _seed(business, owner)
    from doku_platform.api.exceptions import DokuAPIError
    from modules.sales.services import complete_sale, create_sale

    sale = create_sale(
        business=business,
        branch=branch,
        cashier=owner,
        customer=customer,
        lines=[{"product": product.pk, "quantity": Decimal("5")}],
        discount_total=Decimal("0.00"),
    )
    with pytest.raises(DokuAPIError) as exc:
        complete_sale(
            sale,
            actor=owner,
            payments=[{"payment_method": "Cash", "amount": Decimal("12.50")}],
        )
    assert exc.value.api_code == "INSUFFICIENT_STOCK"
    sale.refresh_from_db()
    assert sale.sale_status != "Completed"

@pytest.mark.django_db
def test_double_completion_rejected():
    business, _, owner = bootstrap_business(
        business_name="DoubleCo", owner_username="d_owner", owner_password="pw"
    )
    branch, location, product, customer = _seed(business, owner)
    from modules.sales.models import Sale

    sale = Sale.objects.create(
        business=business,
        branch=branch,
        sale_number="SALE-2026-000003",
        customer=customer,
        cashier=owner,
        sale_date=date.today(),
        subtotal=Decimal("5.00"),
        grand_total=Decimal("5.00"),
        sale_status="Completed",
        payment_status="Paid",
    )
    from doku_platform.api.exceptions import ConflictingState

    with pytest.raises(ConflictingState):
        complete_sale(sale, actor=owner, payments=[])


@pytest.mark.django_db
def test_refund_flow_restocks_and_flips_status():
    business, _, owner = bootstrap_business(
        business_name="RefCo", owner_username="r_owner", owner_password="pw"
    )
    branch, location, product, customer = _seed(business, owner)
    from modules.inventory.models import StockBalance
    from modules.sales.models import RefundStatus, Sale, SaleItem

    StockBalance.objects.update_or_create(
        business=business,
        product=product,
        stock_location=location,
        defaults={"quantity_on_hand": Decimal("10")},
    )
    sale = Sale.objects.create(
        business=business,
        branch=branch,
        sale_number="SALE-2026-000004",
        customer=customer,
        cashier=owner,
        sale_date=date.today(),
        subtotal=Decimal("5.00"),
        grand_total=Decimal("5.00"),
        sale_status="Completed",
        payment_status="Paid",
        journal_reference="JV-2026-000001",
    )
    SaleItem.objects.create(
        sale=sale,
        product=product,
        description_snapshot=product.name,
        quantity=Decimal("1"),
        unit_price=Decimal("5.00"),
        line_total=Decimal("5.00"),
        line_number=1,
    )
    from modules.payments.models import Payment, PaymentStatus

    Payment.objects.create(
        business=business,
        sale=sale,
        customer=sale.customer,
        payment_number="PMT-2026-000001",
        payment_method="Cash",
        amount=Decimal("5.00"),
        currency_code=sale.currency_code,
        payment_status=PaymentStatus.COMPLETED,
        received_by=owner,
    )
    sale.payment_status = "Paid"
    sale.save(update_fields=["payment_status", "updated_at"])

    refund = create_refund(sale, amount=Decimal("5.00"), reason="faulty", actor=owner)
    assert refund.refund_status == RefundStatus.REQUESTED
    from modules.sales.services import approve_refund

    refund = approve_refund(refund, actor=owner, decision="Approved")
    refund = complete_refund(refund, actor=owner)
    assert refund.refund_status == RefundStatus.COMPLETED
    sale.refresh_from_db()
    assert sale.sale_status == "Refunded"
    bal = StockBalance.objects.get(product=product, stock_location=location)
    assert bal.quantity_on_hand == Decimal("11.000")
