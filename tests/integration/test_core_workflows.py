"""End-to-end tests for Doku's ten core workflows.

Each test walks the service layer exactly the way the desktop app drives it:
register → operate → reconcile → report. Views/serializers are covered by the
module suites; here we verify the workflows compose correctly across modules.
"""

from decimal import Decimal

from django.db.models import Sum
from django.test import TestCase
from django.utils import timezone

from modules.customers.models import CustomerAccountTransaction
from modules.customers.services import (
    apply_account_transaction,
    create_customer,
    ensure_account,
)
from modules.finance.models import Journal, JournalLine
from modules.finance.services import (
    account_by_code,
    create_expense,
    ensure_default_chart_of_accounts,
    post_expense,
)
from modules.identity.services import bootstrap_business
from modules.inventory.models import StockBalance, StockMovement
from modules.inventory.services import create_stock_location, record_receipt
from modules.orders.models import FulfilmentRecord, OrderStatusHistory
from modules.orders.services import (
    add_order_item,
    create_order,
    record_fulfilment,
    transition_order,
)
from modules.payments.services import (
    close_cash_session,
    open_cash_session,
    reconcile_cash_session,
    record_customer_payment,
)
from modules.printing.services import (
    assign_job,
    create_job,
    create_quotation,
)
from modules.products.services import create_product
from modules.reporting import selectors as reporting
from modules.sales.models import Receipt
from modules.sales.services import complete_sale, create_sale

D = Decimal


class CoreWorkflowTests(TestCase):
    """The ten core workflows from the master plan, run against services."""

    @classmethod
    def setUpTestData(cls):
        cls.business, cls.branch, cls.owner = bootstrap_business(
            business_name="Kumul Stationery & Printing",
            owner_username="owner",
            owner_password="pw",
        )
        ensure_default_chart_of_accounts(business=cls.business)
        cls.store = create_stock_location(
            business=cls.business,
            location_code="MAIN-STORE",
            name="Main Store",
            branch=cls.branch,
        )
        cls.pen = create_product(
            business=cls.business,
            sku="PEN-BLUE-01",
            name="Ballpoint Pen Blue",
            purchase_cost=D("1.20"),
            selling_price=D("8.50"),
            currency_code="PGK",
            unit_of_measure="pieces",
            track_inventory=True,
            reorder_level=D("10"),
        )
        cls.ream = create_product(
            business=cls.business,
            sku="PPR-A4-500",
            name="Copy Paper A4",
            purchase_cost=D("18.50"),
            selling_price=D("42.00"),
            currency_code="PGK",
            unit_of_measure="ream",
            track_inventory=True,
            reorder_level=D("10"),
        )
        cls.copy_service = None  # created per-test when needed

    # 1 ------------------------------------------------------------------
    def test_01_register_customer_with_account_and_payment(self):
        customer = create_customer(
            business=self.business,
            first_name="Sarah",
            last_name="Mendi",
            phone_number="+675 7100 1234",
            credit_enabled=True,
        )
        ensure_account(business=self.business, customer=customer, currency_code="PGK")
        from modules.customers.models import CustomerAccount

        CustomerAccount.objects.filter(customer=customer).update(credit_limit=D("500.00"))

        # Charge the account, then settle part of it in cash.
        apply_account_transaction(
            business=self.business,
            customer=customer,
            transaction_type="charge",
            amount=D("120.00"),
        )
        record_customer_payment(
            business=self.business,
            customer=customer,
            payment_method="Cash",
            amount=D("50.00"),
            received_by=self.owner,
        )
        tx_types = set(
            CustomerAccountTransaction.objects.filter(customer_account__customer=customer).values_list(
                "transaction_type", flat=True
            )
        )
        self.assertEqual(tx_types, {"charge", "payment"})

    # 2 ------------------------------------------------------------------
    def test_02_register_product_rejects_duplicate_sku(self):
        from doku_platform.api.exceptions import DokuAPIError

        with self.assertRaises(DokuAPIError) as ctx:
            create_product(
                business=self.business,
                sku="PEN-BLUE-01",
                name="Duplicate Pen",
                selling_price=D("1.00"),
            )
        self.assertEqual(ctx.exception.api_code, "DUPLICATE_REFERENCE")

    # 3 ------------------------------------------------------------------
    def test_03_receive_stock_updates_balance_and_reconciles(self):
        record_receipt(
            business=self.business,
            product=self.pen,
            location=self.store,
            quantity=D("200"),
            unit_cost=D("1.20"),
            reason="Opening stock",
            performed_by=self.owner,
        )
        balance = StockBalance.objects.get(product=self.pen, stock_location=self.store)
        self.assertEqual(balance.quantity_on_hand, D("200.000"))
        movements = StockMovement.objects.filter(product=self.pen, stock_location=self.store)
        self.assertEqual(movements.count(), 1)
        self.assertEqual(movements.first().movement_type, "receipt")

    # 4 ------------------------------------------------------------------
    def test_04_complete_sale_moves_stock_and_posts_journal(self):
        record_receipt(
            business=self.business, product=self.pen, location=self.store, quantity=D("100")
        )
        sale = create_sale(
            business=self.business,
            branch=self.branch,
            cashier=self.owner,
            lines=[{"product": self.pen.pk, "quantity": D("3")}],
        )
        complete_sale(sale, actor=self.owner, payments=[{"payment_method": "Cash", "amount": sale.grand_total}])

        sale.refresh_from_db()
        self.assertEqual(sale.sale_status, "Completed")
        self.assertEqual(sale.payment_status, "Paid")
        self.assertEqual(sale.grand_total, D("25.50"))
        self.assertTrue(Receipt.objects.filter(sale=sale).exists())
        self.assertIsNotNone(sale.journal_reference)

        journal = Journal.objects.get(journal_number=sale.journal_reference, business=self.business)
        lines = JournalLine.objects.filter(journal=journal)
        self.assertEqual(
            lines.aggregate(total=Sum("debit_amount"))["total"],
            lines.aggregate(total=Sum("credit_amount"))["total"],
        )
        balance = StockBalance.objects.get(product=self.pen, stock_location=self.store)
        self.assertEqual(balance.quantity_on_hand, D("97.000"))

    # 5 ------------------------------------------------------------------
    def test_05_record_and_post_expense(self):
        rent = create_expense(
            business=self.business,
            category_account=account_by_code(business=self.business, code="5100"),
            description="Shop rent",
            amount=D("1500.00"),
            expense_date=timezone.localdate(),
            currency_code="PGK",
            recorded_by=self.owner,
            payment_status="Paid",
        )
        journal = post_expense(business=self.business, expense=rent, actor=self.owner)
        rent.refresh_from_db()
        self.assertEqual(rent.status, "posted")
        self.assertEqual(journal.status, "posted")
        lines = JournalLine.objects.filter(journal=journal)
        self.assertEqual(lines.count(), 2)
        self.assertEqual(
            lines.aggregate(t=Sum("debit_amount"))["t"],
            lines.aggregate(t=Sum("credit_amount"))["t"],
        )

    # 6 ------------------------------------------------------------------
    def test_06_register_and_assign_printing_job(self):
        job = create_job(
            business=self.business,
            branch=self.branch,
            received_by=self.owner,
            job_title="500 x A4 Invitations",
            specification={
                "document_type": "Invitation",
                "paper_size": "A4",
                "colour_mode": "Colour",
                "page_count": 1,
                "copies": 500,
            },
        )
        self.assertEqual(job.job_status, "Received")
        assign_job(job, technician=self.owner, actor=self.owner)
        job.refresh_from_db()
        self.assertEqual(job.assigned_to, self.owner)

    # 7 ------------------------------------------------------------------
    def test_07_prepare_and_approve_quotation_confirms_job(self):
        job = create_job(
            business=self.business,
            branch=self.branch,
            received_by=self.owner,
            job_title="Report covers",
        )
        quote = create_quotation(job, subtotal=D("450.00"), tax=D("45.00"), actor=self.owner)
        self.assertEqual(quote.total, D("495.00"))
        job.refresh_from_db()
        self.assertEqual(job.job_status, "Awaiting Customer Approval")

        from modules.printing.services import approve_quotation

        approve_quotation(quote, actor=self.owner)
        job.refresh_from_db()
        self.assertEqual(job.job_status, "Confirmed")

    # 8 ------------------------------------------------------------------
    def test_08_complete_order_with_fulfilment_history(self):
        customer = create_customer(business=self.business, first_name="Gerehu", last_name="School")
        order = create_order(
            business=self.business,
            branch=self.branch,
            customer=customer,
            created_by=self.owner,
            order_type="Retail",
            lines=[{"product": self.ream.pk, "quantity": D("10")}],
        )
        self.assertEqual(order.order_status, "Draft")

        add_order_item(order, product=self.ream, quantity_qty=D("2"), unit_price=D("42.00"))
        transition_order(order, "Confirmed", actor=self.owner)
        transition_order(order, "In Progress", actor=self.owner)
        record_fulfilment(order, fulfilment_type="Collection", actor=self.owner)
        transition_order(order, "Ready", actor=self.owner)
        from modules.orders.services import complete_order

        complete_order(order, actor=self.owner, fulfilment_type="Collection")

        order.refresh_from_db()
        self.assertEqual(order.order_status, "Fulfilled")
        history = list(OrderStatusHistory.objects.filter(order=order).order_by("created_at"))
        self.assertEqual(
            [row.new_status for row in history],
            ["Draft", "Confirmed", "In Progress", "Ready", "Fulfilled"],
        )
        self.assertEqual(FulfilmentRecord.objects.filter(order=order, status="Completed").count(), 1)

    # 9 ------------------------------------------------------------------
    def test_09_reconcile_daily_cash_session(self):
        session = open_cash_session(
            business=self.business,
            branch=self.branch,
            opening_float=D("100.00"),
            opened_by=self.owner,
        )
        record_receipt(
            business=self.business, product=self.pen, location=self.store, quantity=D("50")
        )
        sale = create_sale(
            business=self.business,
            branch=self.branch,
            cashier=self.owner,
            lines=[{"product": self.pen.pk, "quantity": D("2")}],
        )
        complete_sale(sale, actor=self.owner, payments=[{"payment_method": "Cash", "amount": sale.grand_total}])

        # Drawer counted at 117.00 -> expected 100 + 17.00 cash sale = 117.00 -> variance 0.00
        closed = close_cash_session(
            session, counted_cash=D("117.00"), closed_by=self.owner, notes="End of day"
        )
        self.assertEqual(closed.cash_session_status, "Closed")
        self.assertEqual(closed.variance, D("0.00"))
        reconciled = reconcile_cash_session(closed, actor=self.owner)
        self.assertEqual(reconciled.cash_session_status, "Reconciled")

    # 10 -----------------------------------------------------------------
    def test_10_generate_reports_after_activity(self):
        record_receipt(
            business=self.business, product=self.ream, location=self.store, quantity=D("30")
        )
        sale = create_sale(
            business=self.business,
            branch=self.branch,
            cashier=self.owner,
            lines=[{"product": self.ream.pk, "quantity": D("2")}],
        )
        complete_sale(sale, actor=self.owner, payments=[{"payment_method": "Cash", "amount": sale.grand_total}])

        daily = reporting.daily_sales(business=self.business)
        self.assertTrue(len(daily) >= 1)
        self.assertIn("net", daily[0])
        self.assertIn("transaction_count", daily[0])

        inventory = reporting.inventory_summary(business=self.business)
        self.assertIn("total_stock_value", inventory)
        self.assertGreater(Decimal(inventory["total_stock_value"]), 0)

        cash = reporting.cash_summary(business=self.business)
        self.assertEqual(Decimal(cash["cash_received"]), sale.grand_total)
