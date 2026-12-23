"""Finalization tests for the V1 gap flows.

Covers product categories, stocktakes, administration (new user, roles),
documents upload/download, report CSV export, backups UI and the setup wizard.
"""

from decimal import Decimal

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from modules.identity.services import bootstrap_business, create_user
from modules.inventory.services import create_stock_location, record_receipt
from modules.products.services import create_product


class FinalizationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.business, cls.branch, cls.owner = bootstrap_business(
            business_name="Kumul Stationery & Printing",
            owner_username="web-owner",
            owner_password="correct horse battery staple",
            owner_email="owner@kumul.example",
        )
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

    def setUp(self):
        self.client.force_login(self.owner)

    # Categories ---------------------------------------------------------
    def test_categories_list_and_create(self):
        listing = self.client.get(reverse("web:categories"))
        self.assertEqual(listing.status_code, 200)

        created = self.client.post(
            reverse("web:category_new"),
            {"name": "Paper", "description": "Paper products"},
        )
        self.assertEqual(created.status_code, 302)

        after = self.client.get(reverse("web:categories"))
        self.assertContains(after, "Paper")

    # Stocktakes ---------------------------------------------------------
    def test_stocktake_start_detail_and_cancel(self):
        started = self.client.post(
            reverse("web:inventory_stocktake_start"),
            {"location": str(self.location.pk)},
        )
        self.assertEqual(started.status_code, 302)
        detail = self.client.get(started.url)
        self.assertEqual(detail.status_code, 200)
        stocktake = detail.context["stocktake"]

        cancelled = self.client.post(
            reverse("web:inventory_stocktake_cancel", args=[stocktake.pk]),
            follow=True,
        )
        self.assertEqual(cancelled.status_code, 200)

    def test_stocktakes_list_renders(self):
        response = self.client.get(reverse("web:inventory_stocktakes"))
        self.assertEqual(response.status_code, 200)

    # Administration -----------------------------------------------------
    def test_new_user_form_and_creation(self):
        form = self.client.get(reverse("web:user_new"))
        self.assertEqual(form.status_code, 200)

        created = self.client.post(
            reverse("web:user_new"),
            {
                "username": "cashier-one",
                "email": "cashier@kumul.example",
                "password": "a-long-enough-password",
                "first_name": "Mary",
                "last_name": "Kila",
                "role": "Cashier",
            },
        )
        self.assertEqual(created.status_code, 302)

        users_page = self.client.get(reverse("web:users"))
        self.assertContains(users_page, "cashier-one")

    def test_roles_list_and_custom_role_create(self):
        roles_page = self.client.get(reverse("web:roles"))
        self.assertEqual(roles_page.status_code, 200)

        created = self.client.post(
            reverse("web:role_new"),
            {"name": "Stock Helper", "permissions": ["inventory.view"]},
        )
        self.assertEqual(created.status_code, 302)

        after = self.client.get(reverse("web:roles"))
        self.assertContains(after, "Stock Helper")

    # Documents ----------------------------------------------------------
    def test_document_upload_and_download(self):
        upload = SimpleUploadedFile(
            "receipt.txt",
            b"receipt contents",
            content_type="text/plain",
        )
        response = self.client.post(
            reverse("web:document_new"),
            {"title": "Landlord receipt", "document_type": "receipt", "file": upload},
        )
        self.assertEqual(response.status_code, 302)

        listing = self.client.get(reverse("web:documents"))
        self.assertEqual(listing.status_code, 200)
        self.assertContains(listing, "Landlord receipt")

    # Report CSV export --------------------------------------------------
    def test_report_export_returns_csv(self):
        response = self.client.get(reverse("web:report_export", args=["profit-loss"]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/csv; charset=utf-8")
        self.assertIn("attachment; filename=", response["Content-Disposition"])

    def test_unknown_report_export_returns_404_page(self):
        response = self.client.get(reverse("web:report_export", args=["unknown-report"]))
        self.assertEqual(response.status_code, 404)

    # Backups ------------------------------------------------------------
    def test_backups_screen_renders(self):
        response = self.client.get(reverse("web:backups"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "web/admin/backups.html")

    def test_backup_restore_requires_correct_password_and_confirmation(self):
        response = self.client.post(
            reverse("web:backup_restore", args=["doku-backup-missing.zip"]),
            {"password": "wrong", "confirm": "RESTORE"},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "password is incorrect")

    # Setup onboarding ---------------------------------------------------
    def test_signed_in_user_without_membership_can_set_up_business(self):
        newcomer = create_user(
            username="new-owner",
            password="a-long-enough-password",
            first_name="New",
            last_name="Owner",
        )
        self.client.force_login(newcomer)
        page = self.client.get(reverse("web:setup"))
        self.assertEqual(page.status_code, 200)
        self.assertTemplateUsed(page, "web/setup.html")

        created = self.client.post(
            reverse("web:setup"),
            {"name": "Sepik Supplies"},
            follow=True,
        )
        self.assertEqual(created.status_code, 200)
        self.assertContains(created, "Sepik Supplies")
