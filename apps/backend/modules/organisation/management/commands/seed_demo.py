"""Seed a realistic Papua New Guinea stationery & printing demo dataset.

Creates the demo business "Kumul Stationery & Printing" with two branches,
staff, catalogue, customers, suppliers, opening stock, sample sales, cash,
printing jobs and an approved purchase order — everything the desktop app
and the API need to look alive on first run.

Usage (from ``apps/backend``)::

    python manage.py seed_demo
    python manage.py seed_demo --owner-password "s3cret!"
"""

from decimal import Decimal

from django.core.management.base import BaseCommand

from modules.organisation.models import Business


class Command(BaseCommand):
    help = "Seed a PNG stationery & printing demo dataset (Kumul Stationery & Printing)."

    def add_arguments(self, parser):
        parser.add_argument("--business-name", default="Kumul Stationery & Printing")
        parser.add_argument("--owner-username", default="owner")
        parser.add_argument("--owner-password", default="doku-demo-2026")
        parser.add_argument("--skip-if-exists", action="store_true", default=True)

    def handle(self, *args, **options):
        name = options["business_name"]
        if Business.objects.filter(name=name).exists():
            self.stdout.write(self.style.WARNING(f"Business '{name}' already exists — nothing seeded."))
            return

        self.stdout.write("Seeding demo dataset…")
        self._seed(name, options["owner_username"], options["owner_password"])
        self.stdout.write(self.style.SUCCESS("Demo dataset seeded. Log in as owner / doku-demo-2026."))

    # ------------------------------------------------------------------

    def _seed(self, business_name, owner_username, owner_password):
        from django.db import transaction
        from django.utils import timezone

        from modules.customers.services import create_customer, ensure_account
        from modules.finance.services import (
            account_by_code,
            create_expense,
            ensure_default_chart_of_accounts,
            post_expense,
        )
        from modules.identity.services import add_membership, bootstrap_business, create_user
        from modules.inventory.services import create_stock_location, record_receipt
        from modules.organisation.services import create_branch
        from modules.payments.services import record_customer_payment
        from modules.printing.services import (
            approve_quotation,
            assign_job,
            complete_job,
            create_job,
            create_quotation,
            transition_job,
        )
        from modules.procurement.services import (
            approve_purchase_order,
            create_purchase_order,
            submit_purchase_order,
        )
        from modules.products.models import ProductCategory
        from modules.products.services import create_product, create_service
        from modules.sales.services import complete_sale, create_sale
        from modules.suppliers.services import create_supplier

        with transaction.atomic():
            business, main_branch, owner = bootstrap_business(
                business_name=business_name,
                owner_username=owner_username,
                owner_password=owner_password,
                owner_email="owner@kumul.pg",
                trading_name="Kumul Stationery & Printing",
                business_profile=Business.BUSINESS_PROFILE_STATIONERY_PRINTING,
                country_code="PG",
                default_currency="PGK",
                timezone="Pacific/Port_Moresby",
                address="Sec 41 Lot 8, Gordons Industrial, Port Moresby, NCD",
                phone="+675 325 0000",
                email="hello@kumul.pg",
            )

            gordons_branch = create_branch(
                business=business,
                branch_code="GORDONS",
                name="Gordons Road Shop",
                address="Gordons Rd, Port Moresby",
                phone="+675 325 0100",
            )

            ensure_default_chart_of_accounts(business=business)

            from modules.configuration.services import ensure_default_settings

            ensure_default_settings(business)

            # --- Staff ---------------------------------------------------
            cashier = create_user(
                username="mary",
                first_name="Mary",
                last_name="Kaputin",
                password="doku-demo-2026",
                email="mary@kumul.pg",
            )
            add_membership(user=cashier, business=business, role_names=["Cashier"], assigned_by=owner)

            stockie = create_user(
                username="john",
                first_name="John",
                last_name="Wai",
                password="doku-demo-2026",
                email="john@kumul.pg",
            )
            add_membership(
                user=stockie, business=business, role_names=["Stock Controller"], assigned_by=owner
            )

            printop = create_user(
                username="tom",
                first_name="Tom",
                last_name="Aihi",
                password="doku-demo-2026",
                email="tom@kumul.pg",
            )
            add_membership(
                user=printop, business=business, role_names=["Printing Operator"], assigned_by=owner
            )

            # --- Stock locations -----------------------------------------
            main_store = create_stock_location(
                business=business,
                location_code="MAIN-STORE",
                name="Main Branch Store",
                branch=main_branch,
            )
            gordons_store = create_stock_location(
                business=business,
                location_code="GORD-STORE",
                name="Gordons Shop Store",
                branch=gordons_branch,
            )

            # --- Catalogue ------------------------------------------------
            cat_writing = ProductCategory.objects.create(
                business=business, name="Writing Instruments"
            )
            cat_paper = ProductCategory.objects.create(business=business, name="Paper & Pads")
            cat_office = ProductCategory.objects.create(business=business, name="Office Essentials")
            cat_print = ProductCategory.objects.create(business=business, name="Print Media")

            products = {}
            catalogue = [
                ("PEN-BLUE-01", "Ballpoint Pen Blue", cat_writing, "2.50", "8.50", "1.20", "pieces", 40),
                ("PEN-BLACK-01", "Ballpoint Pen Black", cat_writing, "2.50", "8.50", "1.20", "pieces", 40),
                ("PEN-RED-01", "Ballpoint Pen Red", cat_writing, "2.50", "8.50", "1.20", "pieces", 40),
                ("PCL-HB-01", "HB Pencil", cat_writing, "1.80", "5.00", "0.80", "pieces", 60),
                ("MRK-PERM-01", "Permanent Marker Black", cat_writing, "4.50", "14.00", "2.10", "pieces", 20),
                ("HLG-YEL-01", "Highlighter Yellow", cat_writing, "5.00", "15.50", "2.40", "pieces", 20),
                ("PPR-A4-500", "Copy Paper A4 80gsm (500 sheets)", cat_paper, "26.00", "42.00", "18.50", "ream", 30),
                ("PPR-A3-500", "Copy Paper A3 80gsm (500 sheets)", cat_paper, "52.00", "85.00", "37.00", "ream", 15),
                ("NBK-A4-200", "Exercise Book A4 200pg", cat_paper, "7.50", "15.00", "4.20", "pieces", 50),
                ("NBK-QUAD-120", "Quad Book 120pg", cat_paper, "6.80", "13.50", "3.90", "pieces", 50),
                ("ENV-DL-50", "DL Envelopes (50 pack)", cat_paper, "9.50", "18.00", "5.60", "pack", 25),
                ("ENV-A4-25", "A4 Envelopes (25 pack)", cat_paper, "8.00", "16.50", "4.80", "pack", 25),
                ("GLU-250", "Glue Stick 250ml", cat_office, "6.50", "14.00", "3.60", "pieces", 30),
                ("SCP-STD-01", "Scissors 210mm", cat_office, "12.00", "28.00", "6.50", "pieces", 12),
                ("STP-MID-01", "Stapler Mid-size", cat_office, "18.00", "42.00", "9.80", "pieces", 10),
                ("STP-LES-01", "Staples 26/6 (1000)", cat_office, "2.20", "6.00", "1.00", "box", 40),
                ("CLP-BDR-A4", "Ring Binder A4 2-ring", cat_office, "11.00", "25.00", "5.80", "pieces", 20),
                ("CRT-TAPE-01", "Correction Tape", cat_office, "4.80", "12.50", "2.20", "pieces", 25),
                ("CAL-DTP-01", "Desk Calendar 2027", cat_print, "9.00", "22.00", "4.50", "pieces", 15),
                ("PPR-ROLL-57", "Receipt Roll 57mm", cat_print, "3.50", "8.00", "1.60", "roll", 60),
            ]
            for sku, pname, category, cost, price, reorder, uom, _reorder_level in catalogue:
                products[sku] = create_product(
                    business=business,
                    sku=sku,
                    name=pname,
                    category=category,
                    purchase_cost=Decimal(cost),
                    selling_price=Decimal(price),
                    currency_code="PGK",
                    unit_of_measure=uom,
                    track_inventory=True,
                    reorder_level=Decimal(reorder),
                )

            services = {}
            service_catalogue = [
                ("SRV-PHOTO-A4", "A4 Photocopy (per page)", "0.60"),
                ("SRV-LAM-A4", "A4 Laminating (per sheet)", "4.00"),
                ("SRV-BIND-SPI", "Spiral Binding (per book)", "12.00"),
                ("SRV-SCAN-DOC", "Document Scanning (per page)", "0.80"),
                ("SRV-CARD-100", "Business Cards (100)", "65.00"),
            ]
            for code, sname, price in service_catalogue:
                services[code] = create_service(
                    business=business,
                    service_code=code,
                    name=sname,
                    standard_price=Decimal(price),
                    currency_code="PGK",
                )

            # --- Suppliers -------------------------------------------------
            supplier_paper = create_supplier(
                business=business,
                name="PNG Paper Supplies Ltd",
                contact_person="Elias Toka",
                phone_number="+675 320 1111",
                email="sales@pngpaper.pg",
                payment_terms="Net 30",
            )
            create_supplier(
                business=business,
                name="Islands Office Traders",
                contact_person="Rachel Sereva",
                phone_number="+675 321 2222",
                email="orders@islandsoffice.pg",
                payment_terms="Net 14",
            )

            # --- Customers -------------------------------------------------
            create_customer(
                business=business,
                first_name="Sarah",
                last_name="Mendi",
                phone_number="+675 7100 1234",
            )
            school = create_customer(
                business=business,
                customer_type="Organisation",
                organisation_name="Gerehu Primary School",
                phone_number="+675 7100 5678",
                email="admin@gerehups.ac.pg",
                credit_enabled=True,
            )
            company = create_customer(
                business=business,
                customer_type="Organisation",
                organisation_name="Lae Freight & Cargo Ltd",
                phone_number="+675 7100 9012",
                email="accounts@laefreight.pg",
                credit_enabled=True,
            )
            for customer in (school, company):
                ensure_account(business=business, customer=customer, currency_code="PGK")
            from modules.customers.models import CustomerAccount

            CustomerAccount.objects.filter(business=business).update(credit_limit=Decimal("5000.00"))

            # --- Opening stock ---------------------------------------------
            opening = [
                ("PEN-BLUE-01", 200), ("PEN-BLACK-01", 200), ("PEN-RED-01", 120),
                ("PCL-HB-01", 300), ("MRK-PERM-01", 60), ("HLG-YEL-01", 45),
                ("PPR-A4-500", 60), ("PPR-A3-500", 20), ("NBK-A4-200", 150),
                ("NBK-QUAD-120", 120), ("ENV-DL-50", 40), ("ENV-A4-25", 30),
                ("GLU-250", 55), ("SCP-STD-01", 18), ("STP-MID-01", 14),
                ("STP-LES-01", 80), ("CLP-BDR-A4", 35), ("CRT-TAPE-01", 48),
                ("CAL-DTP-01", 22), ("PPR-ROLL-57", 120),
            ]
            for sku, qty in opening:
                record_receipt(
                    business=business,
                    product=products[sku],
                    location=main_store,
                    quantity=Decimal(qty),
                    unit_cost=None,
                    reason="Opening stock",
                    performed_by=stockie,
                )
            for sku, qty in (
                ("PPR-A4-500", 15),
                ("PEN-BLUE-01", 50),
                ("PPR-ROLL-57", 30),
                ("NBK-QUAD-120", 60),
                ("PCL-HB-01", 80),
            ):
                record_receipt(
                    business=business,
                    product=products[sku],
                    location=gordons_store,
                    quantity=Decimal(qty),
                    unit_cost=None,
                    reason="Opening stock",
                    performed_by=stockie,
                )

            # --- Sample sales (completed, cash) ----------------------------
            sale1 = create_sale(
                business=business,
                branch=main_branch,
                cashier=cashier,
                lines=[{"product": products["PPR-A4-500"].pk, "quantity": Decimal("2")},
                       {"product": products["PEN-BLUE-01"].pk, "quantity": Decimal("5")}],
            )
            complete_sale(sale1, actor=cashier, payments=[{"payment_method": "Cash", "amount": sale1.grand_total}])

            sale2 = create_sale(
                business=business,
                branch=main_branch,
                cashier=cashier,
                lines=[{"service": services["SRV-PHOTO-A4"].pk, "quantity": Decimal("40")},
                       {"product": products["NBK-A4-200"].pk, "quantity": Decimal("3")}],
            )
            complete_sale(sale2, actor=cashier, payments=[{"payment_method": "EFTPOS", "amount": sale2.grand_total}])

            # Credit sale charged to the school's account.
            sale3 = create_sale(
                business=business,
                branch=gordons_branch,
                cashier=cashier,
                customer=school,
                lines=[{"product": products["NBK-QUAD-120"].pk, "quantity": Decimal("30")},
                       {"product": products["PCL-HB-01"].pk, "quantity": Decimal("30")}],
            )
            complete_sale(sale3, actor=cashier, payments=[])  # shortfall -> account charge

            # School settles part of its account in cash.
            record_customer_payment(
                business=business,
                customer=school,
                payment_method="Cash",
                amount=Decimal("200.00"),
                received_by=cashier,
                external_reference="Deposit 001",
            )

            # --- Printing jobs ---------------------------------------------
            job_done = create_job(
                business=business,
                branch=main_branch,
                received_by=cashier,
                job_title="500 x A4 Wedding Invitations",
                job_description="Full colour, ivory card, double-sided.",
                customer=company,
                priority="High",
                specification={
                    "document_type": "Invitation",
                    "paper_size": "A4",
                    "paper_type": "Card 250gsm",
                    "colour_mode": "Colour",
                    "orientation": "Portrait",
                    "page_count": 1,
                    "copies": 500,
                    "finishing_type": "Trimmed & boxed",
                },
            )
            quote = create_quotation(job_done, subtotal=Decimal("1450.00"), tax=Decimal("145.00"), actor=owner)
            approve_quotation(quote, actor=owner)
            transition_job(job_done, "Queued", actor=owner, notes="Paper arrived")
            assign_job(job_done, technician=printop, actor=owner)
            transition_job(job_done, "In Production", actor=owner)
            transition_job(job_done, "Quality Check", actor=owner)
            complete_job(job_done, actor=owner)

            job_active = create_job(
                business=business,
                branch=gordons_branch,
                received_by=cashier,
                job_title="Lae Freight — 2027 wall calendars",
                job_description="12-page A3 wall calendar, wire bound.",
                customer=company,
                specification={
                    "document_type": "Calendar",
                    "paper_size": "A3",
                    "colour_mode": "Colour",
                    "page_count": 12,
                    "copies": 250,
                    "finishing_type": "Wire bound with hanger",
                },
            )
            transition_job(job_active, "Quotation Pending", actor=owner)

            job_new = create_job(
                business=business,
                branch=main_branch,
                received_by=cashier,
                job_title="Gerehu Primary — report covers (100)",
                job_description="School logo, one colour.",
                customer=school,
            )

            # --- Procurement ------------------------------------------------
            po = create_purchase_order(
                business=business,
                branch=main_branch,
                supplier=supplier_paper,
                created_by=owner,
                lines=[
                    {"product": products["PPR-A4-500"].pk, "quantity_ordered": Decimal("40"), "unit_cost": Decimal("18.50")},
                    {"product": products["PPR-A3-500"].pk, "quantity_ordered": Decimal("10"), "unit_cost": Decimal("37.00")},
                ],
                notes="Monthly paper restock",
            )
            submit_purchase_order(po, actor=owner)
            approve_purchase_order(po, actor=owner)

            # --- Expense ----------------------------------------------------
            rent_account = account_by_code(business=business, code="5100")
            rent = create_expense(
                business=business,
                category_account=rent_account,
                description="Shop rent — November 2026",
                amount=Decimal("1500.00"),
                expense_date=timezone.localdate(),
                currency_code="PGK",
                recorded_by=owner,
                payment_status="Paid",
            )
            post_expense(business=business, expense=rent, actor=owner)

            # --- Summary ----------------------------------------------------
            self.stdout.write(
                self.style.SUCCESS(
                    "\n".join(
                        [
                            f"  Business      : {business.name} ({business.default_currency})",
                            f"  Branches      : {main_branch.branch_code}, {gordons_branch.branch_code}",
                            f"  Users         : {owner_username} / mary / john / tom (password {owner_password or 'doku-demo-2026'})",
                            f"  Products      : {len(products)}",
                            f"  Services      : {len(services)}",
                            "  Customers     : 3 (+2 credit accounts)",
                            "  Suppliers     : 2",
                            "  Sales         : 3 completed (1 on account)",
                            f"  Printing jobs : {job_done.job_number} completed, {job_active.job_number} in progress, {job_new.job_number} received",
                            f"  Purchase order: {po.purchase_order_number} approved",
                            f"  Expense       : {rent.expense_number} posted",
                        ]
                    )
                )
            )
