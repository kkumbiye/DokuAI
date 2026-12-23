"""Web client tests for the V1 application screens.

Every view is driven the way the browser does: HTML GET for screens, HTML
form POST with a CSRF token for actions, and redirects followed to the
resulting record. Assertions check rendered content, not private helpers.
"""

from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from modules.finance.services import ensure_default_chart_of_accounts
from modules.identity.services import (
    add_membership,
    bootstrap_business,
    create_user,
)
from modules.inventory.services import create_stock_location, record_receipt
from modules.notifications.services import notify
from modules.products.services import create_product
from modules.suppliers.services import create_supplier

PASSWORD = "correct horse battery staple"


class WebTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.business, cls.branch, cls.owner = bootstrap_business(
            business_name="Kumul Stationery & Printing",
            owner_username="web-owner",
            owner_password=PASSWORD,
            owner_email="owner@kumul.example",
        )
        ensure_default_chart_of_accounts(business=cls.business)
        cls.location = create_stock_location(
            business=cls.business,
            location_code="MAIN-STORE",
            name="Main Store",
            branch=cls.branch,
        )
        cls.product = create_product(
            business=cls.business,
            sku="PEN-001",
            name="Ballpoint Pen",
            selling_price=Decimal("2.50"),
            purchase_cost=Decimal("1.20"),
            reorder_level=Decimal("5"),
            track_inventory=True,
            unit_of_measure="Each",
            currency_code=cls.business.default_currency,
        )
        record_receipt(
            business=cls.business,
            product=cls.product,
            location=cls.location,
            quantity=Decimal("50"),
        )
        cls.supplier = create_supplier(business=cls.business, name="Islands Paper Supply")

    def setUp(self):
        self.client.force_login(self.owner)

    def login_as(self, user):
        self.client.force_login(user)


class ShellTests(WebTestCase):
    def test_dashboard_renders_command_centre(self):
        response = self.client.get(reverse("web:app"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "web/app.html")
        self.assertContains(response, "Kumul Stationery &amp; Printing")

    def test_workspace_requires_login(self):
        self.client.logout()
        response = self.client.get(reverse("web:app"))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith(reverse("web:login")))

    def test_user_without_membership_sees_empty_workspace(self):
        outsider = create_user(
            username="no-business",
            password=PASSWORD,
            first_name="Mary",
            last_name="Kila",
        )
        self.login_as(outsider)
        response = self.client.get(reverse("web:app"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Mary Kila")
        self.assertTemplateUsed(response, "web/app.html")


class CatalogueTests(WebTestCase):
    def test_product_list_and_detail(self):
        listing = self.client.get(reverse("web:products"))
        self.assertEqual(listing.status_code, 200)
        self.assertContains(listing, "Ballpoint Pen")

        detail = self.client.get(reverse("web:product_detail", args=[self.product.pk]))
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "PEN-001")
        self.assertContains(detail, "Main Store")

    def test_create_edit_and_toggle_product(self):
        created = self.client.post(
            reverse("web:product_new"),
            {
                "sku": "A4-500",
                "name": "A4 Copy Paper",
                "unit_of_measure": "Ream",
                "selling_price": "24.00",
                "purchase_cost": "18.00",
                "reorder_level": "10",
                "track_inventory": "on",
            },
        )
        self.assertEqual(created.status_code, 302)
        detail = self.client.get(created.url)
        self.assertContains(detail, "A4 Copy Paper")
        product_id = detail.context["product"].pk

        edited = self.client.post(
            reverse("web:product_edit", args=[product_id]),
            {
                "sku": "A4-500",
                "name": "A4 Copy Paper 80gsm",
                "selling_price": "25.00",
                "track_inventory": "on",
            },
        )
        self.assertEqual(edited.status_code, 302)
        self.assertContains(self.client.get(edited.url), "A4 Copy Paper 80gsm")

        toggled = self.client.post(reverse("web:product_toggle", args=[product_id]))
        self.assertEqual(toggled.status_code, 302)
        self.assertContains(self.client.get(toggled.url), "Inactive")

    def test_product_form_error_is_shown_inline(self):
        response = self.client.post(reverse("web:product_new"), {"sku": "", "name": ""})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'role="alert"')

    def test_unknown_product_returns_404_page(self):
        response = self.client.get(reverse("web:product_detail", args=["00000000-0000-0000-0000-000000000000"]))
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, "web/not_found.html")

    def test_services_list_create_and_edit(self):
        listing = self.client.get(reverse("web:services"))
        self.assertEqual(listing.status_code, 200)

        created = self.client.post(
            reverse("web:service_new"),
            {
                "service_code": "BIND-01",
                "name": "Document Binding",
                "standard_price": "15.00",
            },
        )
        self.assertEqual(created.status_code, 302)
        self.assertContains(self.client.get(created.url), "Document Binding")

        from modules.services_catalogue.selectors import list_services

        service = list_services(self.business.pk)[0]
        edited = self.client.post(
            reverse("web:service_edit", args=[service.pk]),
            {
                "service_code": "BIND-01",
                "name": "Thermal Binding",
                "standard_price": "18.00",
            },
        )
        self.assertEqual(edited.status_code, 302)
        self.assertContains(self.client.get(edited.url), "Thermal Binding")

    def test_customer_list_create_detail_edit_and_payment(self):
        self.assertEqual(self.client.get(reverse("web:customers")).status_code, 200)

        created = self.client.post(
            reverse("web:customer_new"),
            {
                "customer_type": "Organisation",
                "organisation_name": "Gerehu Primary School",
                "phone_number": "73001234",
                "credit_enabled": "on",
            },
        )
        self.assertEqual(created.status_code, 302)
        detail = self.client.get(created.url)
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "Gerehu Primary School")
        customer_id = detail.context["customer"].pk

        edited = self.client.post(
            reverse("web:customer_edit", args=[customer_id]),
            {
                "customer_type": "Organisation",
                "organisation_name": "Gerehu Primary School",
                "phone_number": "73009999",
                "credit_enabled": "on",
            },
        )
        self.assertEqual(edited.status_code, 302)
        self.assertContains(self.client.get(edited.url), "73009999")

        paid = self.client.post(
            reverse("web:customer_payment", args=[customer_id]),
            {"amount": "50.00", "payment_method": "Cash", "external_reference": "REC-1"},
            follow=True,
        )
        self.assertEqual(paid.status_code, 200)
        self.assertContains(paid, "Payment")

    def test_supplier_list_create_detail_edit(self):
        self.assertEqual(self.client.get(reverse("web:suppliers")).status_code, 200)

        created = self.client.post(
            reverse("web:supplier_new"),
            {
                "name": "Highlands Toner Co",
                "contact_person": "Anna Kora",
                "phone_number": "75551234",
                "payment_terms": "Net 30",
            },
        )
        self.assertEqual(created.status_code, 302)
        detail = self.client.get(created.url)
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "Highlands Toner Co")
        supplier_id = detail.context["supplier"].pk

        edited = self.client.post(
            reverse("web:supplier_edit", args=[supplier_id]),
            {
                "name": "Highlands Toner Co",
                "contact_person": "Anna Kora",
                "phone_number": "75559999",
                "payment_terms": "Net 30",
            },
        )
        self.assertEqual(edited.status_code, 302)
        self.assertContains(self.client.get(edited.url), "75559999")


class InventoryTests(WebTestCase):
    def test_inventory_list_shows_stock(self):
        response = self.client.get(reverse("web:inventory"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ballpoint Pen")
        self.assertContains(response, "Main Store")

    def test_receive_stock_records_receipt(self):
        response = self.client.post(
            reverse("web:inventory_receive"),
            {
                "product": str(self.product.pk),
                "location": str(self.location.pk),
                "quantity": "10",
                "unit_cost": "1.20",
                "reason": "Top up",
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Received")

    def test_adjustment_can_be_created_and_approved(self):
        response = self.client.post(
            reverse("web:inventory_adjustments"),
            {
                "location": str(self.location.pk),
                "product": str(self.product.pk),
                "counted_quantity": "47",
                "reason": "Stocktake variance",
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "saved for approval")
        adjustment = response.context["adjustments"][0]

        approved = self.client.post(
            reverse("web:inventory_adjustment_approve", args=[adjustment.pk]),
            follow=True,
        )
        self.assertEqual(approved.status_code, 200)
        self.assertContains(approved, "approved")

    def test_movements_history_renders(self):
        response = self.client.get(reverse("web:inventory_movements"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ballpoint Pen")


class PosAndSalesTests(WebTestCase):
    def test_pos_screen_renders_catalogue(self):
        response = self.client.get(reverse("web:pos"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ballpoint Pen")
        self.assertContains(response, "Complete sale")

    def test_pos_checkout_creates_sale_and_receipt(self):
        response = self.client.post(
            reverse("web:pos_checkout"),
            {
                "line_kind": "product",
                "line_id": str(self.product.pk),
                "line_quantity": "2",
                "payment_method": "Cash",
                "amount_received": "10.00",
                "notes": "Counter sale",
            },
        )
        self.assertEqual(response.status_code, 302)
        detail = self.client.get(response.url)
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "Receipt")
        self.assertContains(detail, "Ballpoint Pen")
        self.assertContains(detail, "5.00")

    def test_sale_list_and_refund(self):
        checkout = self.client.post(
            reverse("web:pos_checkout"),
            {
                "line_kind": "product",
                "line_id": str(self.product.pk),
                "line_quantity": "1",
                "payment_method": "Cash",
                "amount_received": "2.50",
            },
        )
        sale_id = self.client.get(checkout.url).context["sale"].pk

        listing = self.client.get(reverse("web:sales"))
        self.assertEqual(listing.status_code, 200)
        self.assertContains(listing, "SALE-")

        refund = self.client.post(
            reverse("web:sale_refund", args=[sale_id]),
            {"amount": "1.00", "reason": "Damaged item"},
            follow=True,
        )
        self.assertEqual(refund.status_code, 200)
        self.assertContains(refund, "Refund")


class OrdersTests(WebTestCase):
    def setUp(self):
        super().setUp()
        from modules.customers.services import create_customer

        self.customer = create_customer(business=self.business, first_name="Sarah", last_name="Mendi")

    def test_order_create_transition_and_fulfil(self):
        create = self.client.post(
            reverse("web:order_new"),
            {
                "customer": str(self.customer.pk),
                "order_type": "Retail",
                "notes": "Counter order",
                "line_kind": "product",
                "line_id": str(self.product.pk),
                "line_quantity": "2",
            },
        )
        self.assertEqual(create.status_code, 302)
        detail = self.client.get(create.url)
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "Sarah Mendi")
        order_id = detail.context["order"].pk

        for action in ("Confirmed", "In Progress", "Ready"):
            moved = self.client.post(
                reverse("web:order_transition", args=[order_id]),
                {"action": action},
                follow=True,
            )
            self.assertEqual(moved.status_code, 200)
            self.assertContains(moved, action)

        fulfilled = self.client.post(
            reverse("web:order_transition", args=[order_id]),
            {"action": "Fulfilled", "fulfilment_type": "Collection"},
            follow=True,
        )
        self.assertEqual(fulfilled.status_code, 200)
        self.assertContains(fulfilled, "Fulfilled")

    def test_order_list_renders(self):
        response = self.client.get(reverse("web:orders"))
        self.assertEqual(response.status_code, 200)


class PrintingTests(WebTestCase):
    def test_printing_job_create_transition_and_quotation(self):
        self.assertEqual(self.client.get(reverse("web:printing")).status_code, 200)

        created = self.client.post(
            reverse("web:printing_new"),
            {
                "job_title": "School newsletter",
                "priority": "High",
                "document_type": "Newsletter",
                "paper_size": "A4",
                "colour_mode": "Colour",
                "page_count": "4",
                "copies": "100",
                "special_instructions": "Staple top left",
            },
        )
        self.assertEqual(created.status_code, 302)
        detail = self.client.get(created.url)
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "School newsletter")
        self.assertContains(detail, "Newsletter")
        job_id = detail.context["job"].pk

        moved = self.client.post(
            reverse("web:printing_transition", args=[job_id]),
            {"status": "Quotation Pending"},
            follow=True,
        )
        self.assertEqual(moved.status_code, 200)
        self.assertContains(moved, "Quotation Pending")

        quoted = self.client.post(
            reverse("web:printing_quotation", args=[job_id]),
            {"subtotal": "450.00", "discount": "0", "tax": "0", "notes": "Includes paper"},
            follow=True,
        )
        self.assertEqual(quoted.status_code, 200)
        self.assertContains(quoted, "Quotation")


class ProcurementTests(WebTestCase):
    def test_purchase_order_create_submit_approve_and_receive(self):
        self.assertEqual(self.client.get(reverse("web:procurement")).status_code, 200)

        created = self.client.post(
            reverse("web:procurement_new"),
            {
                "supplier": str(self.supplier.pk),
                "notes": "Term stock",
                "line_kind": "product",
                "line_id": str(self.product.pk),
                "line_quantity": "5",
                "line_cost": "10.00",
            },
        )
        self.assertEqual(created.status_code, 302)
        detail = self.client.get(created.url)
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "Islands Paper Supply")
        order = detail.context["order"]
        item = detail.context["items"][0]

        for action, expected in (("submit", "submitted"), ("approve", "approved")):
            moved = self.client.post(
                reverse("web:procurement_transition", args=[order.pk]),
                {"action": action},
                follow=True,
            )
            self.assertEqual(moved.status_code, 200)
            self.assertContains(moved, expected)

        received = self.client.post(
            reverse("web:procurement_receive", args=[order.pk]),
            {f"received_{item.pk}": "5", "notes": "All delivered"},
            follow=True,
        )
        self.assertEqual(received.status_code, 200)
        self.assertContains(received, "Goods receipt")


class FinanceTests(WebTestCase):
    def test_finance_overview_and_navigation(self):
        response = self.client.get(reverse("web:finance"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "web/finance/overview.html")

    def test_record_and_pay_expense(self):
        response = self.client.post(
            reverse("web:expense_new"),
            {
                "category_account": self._expense_account_id(),
                "expense_date": "2026-12-20",
                "amount": "1500.00",
                "description": "Shop rent",
                "mark_paid": "on",
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Shop rent")
        self.assertContains(response, "paid")

        draft = self.client.post(
            reverse("web:expense_new"),
            {
                "category_account": self._expense_account_id(),
                "expense_date": "2026-12-21",
                "amount": "80.00",
                "description": "Cleaning supplies",
            },
            follow=True,
        )
        self.assertEqual(draft.status_code, 200)
        self.assertContains(draft, "draft")
        draft_expense = next(e for e in draft.context["expenses"] if e.description == "Cleaning supplies")

        paid = self.client.post(
            reverse("web:expense_pay", args=[draft_expense.pk]),
            {"payment_reference": "CASH-2"},
            follow=True,
        )
        self.assertEqual(paid.status_code, 200)
        self.assertContains(paid, "was paid")

    def _expense_account_id(self):
        from modules.finance.models import Account

        return Account.objects.filter(business=self.business, account_type="expense").first().pk

    def test_receivables_payables_and_cashbook_screens(self):
        for name in ("web:receivables", "web:payables", "web:cashbook"):
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_cash_session_open_and_close(self):
        opened = self.client.post(reverse("web:cash_session_open"), {"opening_float": "100.00"}, follow=True)
        self.assertEqual(opened.status_code, 200)
        self.assertContains(opened, "opened")
        session = opened.context["open_session"]
        self.assertIsNotNone(session)

        closed = self.client.post(
            reverse("web:cash_session_close", args=[session.pk]),
            {"counted_cash": "100.00", "notes": "Balanced"},
            follow=True,
        )
        self.assertEqual(closed.status_code, 200)
        self.assertContains(closed, "closed")

    def test_report_index_and_every_report_slug(self):
        index = self.client.get(reverse("web:finance_reports"))
        self.assertEqual(index.status_code, 200)
        slugs = [report["slug"] for report in index.context["reports"]]
        self.assertEqual(
            set(slugs),
            {
                "profit-loss",
                "trial-balance",
                "balance-sheet",
                "cash-summary",
                "sales",
                "inventory",
                "printing",
            },
        )
        for slug in slugs:
            with self.subTest(report=slug):
                response = self.client.get(reverse("web:report_detail", args=[slug]))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, "web/finance/report.html")

        unknown = self.client.get(reverse("web:report_detail", args=["unknown-report"]))
        self.assertEqual(unknown.status_code, 404)
        self.assertTemplateUsed(unknown, "web/not_found.html")


class AdministrationTests(WebTestCase):
    def test_users_and_audit_screens(self):
        users_page = self.client.get(reverse("web:users"))
        self.assertEqual(users_page.status_code, 200)
        self.assertContains(users_page, "web-owner")
        self.assertContains(users_page, "Business Owner")

        self.assertEqual(self.client.get(reverse("web:audit")).status_code, 200)

    def test_settings_update(self):
        page = self.client.get(reverse("web:settings"))
        self.assertEqual(page.status_code, 200)
        self.assertContains(page, "Kumul Stationery &amp; Printing")

        saved = self.client.post(
            reverse("web:settings"),
            {
                "name": "Kumul Stationery & Printing Ltd",
                "trading_name": "Kumul Print",
                "registration_number": "REG-123",
                "phone": "71000000",
                "email": "hello@kumul.example",
                "address": "Boroko, Port Moresby",
            },
            follow=True,
        )
        self.assertEqual(saved.status_code, 200)
        self.assertContains(saved, "Kumul Stationery &amp; Printing Ltd")
        self.assertContains(saved, "Kumul Print")

    def test_documents_and_notifications_screens(self):
        self.assertEqual(self.client.get(reverse("web:documents")).status_code, 200)

        notification = notify(
            business=self.business,
            title="Daily summary ready",
            message="Today's sales are ready to review.",
            recipient=self.owner,
            priority="high",
        )
        listing = self.client.get(reverse("web:notifications"))
        self.assertEqual(listing.status_code, 200)
        self.assertContains(listing, "Daily summary ready")

        read = self.client.post(reverse("web:notification_read", args=[notification.pk]), follow=True)
        self.assertEqual(read.status_code, 200)
        notification.refresh_from_db()
        self.assertTrue(notification.is_read)

        all_read = self.client.post(reverse("web:notifications_read_all"), follow=True)
        self.assertEqual(all_read.status_code, 200)

    def test_global_search_finds_records(self):
        response = self.client.get(reverse("web:search"), {"q": "Ballpoint"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ballpoint Pen")
        self.assertContains(response, "Products")


class PermissionTests(WebTestCase):
    def test_cashier_role_is_forbidden_from_finance(self):
        cashier = create_user(
            username="web-cashier",
            password=PASSWORD,
            first_name="Mary",
            last_name="Kila",
            business=self.business,
        )
        add_membership(
            user=cashier,
            business=self.business,
            role_names=["Cashier"],
            assigned_by=self.owner,
        )
        self.login_as(cashier)

        allowed = self.client.get(reverse("web:pos"))
        self.assertEqual(allowed.status_code, 200)

        forbidden = self.client.get(reverse("web:finance"))
        self.assertEqual(forbidden.status_code, 403)
        self.assertTemplateUsed(forbidden, "web/forbidden.html")
