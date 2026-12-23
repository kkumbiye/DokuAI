"""Reporting module tests (read-only selectors)."""

from decimal import Decimal

import pytest

from modules.identity.services import bootstrap_business


def _seed(business, owner):
    from modules.customers.models import Customer
    from modules.customers.services import ensure_account
    from modules.finance.services import ensure_default_chart_of_accounts
    from modules.inventory.models import StockLocation
    from modules.inventory.services import record_receipt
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
        reorder_level=Decimal("5"),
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
    record_receipt(
        business=business, product=product, location=location,
        quantity=Decimal("10"), reason="opening", performed_by=owner,
    )
    return branch, location, product, customer


def _completed_sale(business, branch, owner, product, customer):
    from modules.sales.services import complete_sale, create_sale

    sale = create_sale(
        business=business,
        branch=branch,
        cashier=owner,
        customer=customer,
        lines=[{"product": product.pk, "quantity": Decimal("4")}],
        discount_total=Decimal("0.00"),
    )
    return complete_sale(
        sale, actor=owner, payments=[{"payment_method": "Cash", "amount": Decimal("10.00")}]
    )


@pytest.mark.django_db
def test_daily_sales_and_payment_breakdown():
    business, _, owner = bootstrap_business(
        business_name="RepCo", owner_username="re_owner", owner_password="pw"
    )
    branch, _, product, customer = _seed(business, owner)
    _completed_sale(business, branch, owner, product, customer)
    from modules.reporting.selectors import daily_sales, daily_sales_payment_breakdown

    rows = list(daily_sales(business))
    assert rows, "daily sales rows should not be empty"
    assert rows[-1]["transaction_count"] == 1
    assert Decimal(rows[-1]["net"]) == Decimal("10.00")
    breakdown = list(daily_sales_payment_breakdown(business))
    assert breakdown, "breakdown rows should not be empty"
    assert breakdown[-1]["payment_method"] == "Cash"
    assert Decimal(breakdown[-1]["total"]) == Decimal("10.00")


@pytest.mark.django_db
def test_inventory_summary_flags_low_stock():
    business, _, owner = bootstrap_business(
        business_name="InvRepCo", owner_username="ir_owner", owner_password="pw"
    )
    branch, location, product, _ = _seed(business, owner)
    from modules.reporting.selectors import inventory_summary

    summary = inventory_summary(business)
    assert Decimal(summary["total_quantity_on_hand"]) == Decimal("10.000")
    assert summary["low_stock_count"] == 0  # 10 on hand vs reorder level 5
    # drain stock below reorder level
    from modules.inventory.services import record_movement

    record_movement(
        business=business, product=product, location=location,
        movement_type="write_off", quantity=Decimal("6"),
        reason="damage", performed_by=owner,
    )
    summary = inventory_summary(business)
    assert summary["low_stock_count"] == 1
    assert Decimal(summary["total_quantity_on_hand"]) == Decimal("4.000")


@pytest.mark.django_db
def test_inventory_summary_low_stock_skips_untracked_products():
    business, _, owner = bootstrap_business(
        business_name="InvUntracked", owner_username="irt_owner", owner_password="pw"
    )
    branch, location, product, _ = _seed(business, owner)
    from modules.inventory.models import StockBalance
    from modules.inventory.services import record_movement
    from modules.products.models import Product
    from modules.reporting.selectors import inventory_summary

    untracked = Product.objects.create(
        business=business,
        sku="PEN-002",
        name="Loose Pen",
        selling_price=Decimal("2.00"),
        purchase_cost=Decimal("1.00"),
        track_inventory=False,
        reorder_level=Decimal("0"),
    )
    StockBalance.objects.create(
        business=business,
        product=untracked,
        stock_location=location,
        quantity_on_hand=Decimal("5"),
        quantity_reserved=Decimal("0"),
        quantity_available=Decimal("5"),
    )
    record_movement(
        business=business,
        product=product,
        location=location,
        movement_type="write_off",
        quantity=Decimal("6"),
        reason="damage",
        performed_by=owner,
    )
    summary = inventory_summary(business)
    # Only the tracked product below its reorder level is reported; the
    # untracked product (reorder level 0) is not flagged as low stock.
    assert summary["low_stock_count"] == 1
    assert summary["low_stock_products"][0]["product_name"] == "Ballpoint Pen"


@pytest.mark.django_db
def test_printing_jobs_report_and_turnaround():
    business, _, owner = bootstrap_business(
        business_name="PRepCo", owner_username="pr_owner", owner_password="pw"
    )
    branch, _, _, customer = _seed(business, owner)
    from modules.printing.services import (
        approve_quotation,
        complete_job,
        create_job,
        create_quotation,
        transition_job,
    )

    job = create_job(
        business=business, branch=branch, received_by=owner,
        job_title="flyers", customer=customer,
    )
    quotation = create_quotation(
        job, subtotal=Decimal("50.00"), tax=Decimal("5.00"), actor=owner
    )
    approve_quotation(quotation, actor=owner)
    for status in ["Queued", "In Production", "Quality Check",
                   "Ready for Collection"]:
        transition_job(job, status, actor=owner)
    complete_job(job, actor=owner)
    from modules.reporting.selectors import printing_jobs_report

    report = printing_jobs_report(business)
    assert report["by_status"].get("Completed") == 1
    assert report["total_jobs"] == 1


@pytest.mark.django_db
def test_cash_summary():
    business, _, owner = bootstrap_business(
        business_name="CRepCo", owner_username="cr_owner", owner_password="pw"
    )
    branch, _, product, customer = _seed(business, owner)
    _completed_sale(business, branch, owner, product, customer)
    from modules.reporting.selectors import cash_summary

    summary = cash_summary(business)
    assert Decimal(summary["cash_received"]) == Decimal("10.00")


@pytest.mark.django_db
def test_customer_balances_shape():
    business, _, owner = bootstrap_business(
        business_name="CBalCo", owner_username="cb_owner", owner_password="pw"
    )
    branch, _, product, customer = _seed(business, owner)
    _completed_sale(business, branch, owner, product, customer)
    from modules.customers.models import CustomerAccount
    from modules.customers.services import apply_account_transaction
    from modules.reporting.selectors import customer_balances

    CustomerAccount.objects.filter(business=business).update(
        credit_limit=Decimal("100.00")
    )
    apply_account_transaction(
        business=business, customer=customer, transaction_type="charge",
        amount=Decimal("3.00"),
    )
    rows = customer_balances(business)
    row = next(r for r in rows if r["customer_name"] == "Jane Doe")
    assert Decimal(row["outstanding"]) == Decimal("3.00")
    assert row["over_limit"] is False
