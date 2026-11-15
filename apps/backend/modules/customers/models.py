"""Customer records, contacts and credit accounts."""

from decimal import Decimal

from django.conf import settings
from django.db import models
from django.db.models import Q, Sum
from django.utils import timezone

from doku_platform.core.money import money
from doku_platform.database.models import BusinessScopedModel, StatusModel


class Customer(BusinessScopedModel, StatusModel):
    """A person or organisation that buys from the business."""

    TYPE_INDIVIDUAL = "individual"
    TYPE_ORGANISATION = "organisation"
    TYPE_CHOICES = [
        (TYPE_INDIVIDUAL, "Individual"),
        (TYPE_ORGANISATION, "Organisation"),
    ]

    customer_number = models.CharField(max_length=32, db_index=True)
    customer_type = models.CharField(
        max_length=20, choices=TYPE_CHOICES, default=TYPE_INDIVIDUAL
    )
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    organisation_name = models.CharField(max_length=200, blank=True)
    phone_number = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    credit_enabled = models.BooleanField(default=False)

    class Meta:
        db_table = "customers"
        ordering = ["customer_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "customer_number"],
                name="unique_customer_number_per_business",
            )
        ]
        indexes = [
            models.Index(fields=["business", "customer_type"], name="customers_business_type_idx"),
            models.Index(fields=["business", "phone_number"], name="customers_business_phone_idx"),
        ]

    def __str__(self):
        return f"{self.customer_number} — {self.display_name}"

    @property
    def is_organisation(self) -> bool:
        return self.customer_type == self.TYPE_ORGANISATION

    @property
    def display_name(self) -> str:
        person = f"{self.first_name} {self.last_name}".strip()
        if self.is_organisation:
            return self.organisation_name or person or self.customer_number
        return person or self.organisation_name or self.customer_number


class CustomerContact(BusinessScopedModel):
    """A named contact person at a customer."""

    customer = models.ForeignKey(
        Customer, on_delete=models.CASCADE, related_name="contacts"
    )
    name = models.CharField(max_length=150)
    position = models.CharField(max_length=100, blank=True)
    phone_number = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    is_primary = models.BooleanField(default=False)

    class Meta:
        db_table = "customer_contacts"
        ordering = ["-is_primary", "name"]
        indexes = [
            models.Index(fields=["customer", "is_primary"], name="customer_contacts_primary_idx")
        ]

    def __str__(self):
        return f"{self.name} ({self.customer_id})"


class CustomerAccount(BusinessScopedModel, StatusModel):
    """Credit account for a customer. Balances derive from transactions."""

    customer = models.OneToOneField(
        Customer, on_delete=models.CASCADE, related_name="account"
    )
    currency_code = models.CharField(max_length=3, default="PGK")
    credit_limit = models.DecimalField(
        max_digits=18, decimal_places=2, default=Decimal("0.00")
    )

    class Meta:
        db_table = "customer_accounts"
        ordering = ["customer__customer_number"]

    def __str__(self):
        return f"Account for {self.customer_id}"

    @property
    def outstanding_balance(self) -> Decimal:
        """Charges less payments (adjustments applied as signed amounts).

        Computed with a single aggregate query so list views stay cheap.
        """
        totals = self.transactions.aggregate(
            charges=Sum("amount", filter=Q(transaction_type=CustomerAccountTransaction.CHARGE)),
            payments=Sum("amount", filter=Q(transaction_type=CustomerAccountTransaction.PAYMENT)),
            adjustments=Sum(
                "amount", filter=Q(transaction_type=CustomerAccountTransaction.ADJUSTMENT)
            ),
        )
        charges = totals["charges"] or Decimal("0.00")
        payments = totals["payments"] or Decimal("0.00")
        adjustments = totals["adjustments"] or Decimal("0.00")
        return money(charges + adjustments - payments)


class CustomerAccountTransaction(BusinessScopedModel):
    """An immutable entry on a customer account.

    The authoritative financial ledger remains in Finance; this is the customer
    account activity that drives the outstanding balance.
    """

    CHARGE = "charge"
    PAYMENT = "payment"
    ADJUSTMENT = "adjustment"
    TRANSACTION_TYPE_CHOICES = [
        (CHARGE, "Charge"),
        (PAYMENT, "Payment"),
        (ADJUSTMENT, "Adjustment"),
    ]

    customer_account = models.ForeignKey(
        CustomerAccount, on_delete=models.CASCADE, related_name="transactions"
    )
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPE_CHOICES)
    source_type = models.CharField(max_length=64, blank=True)
    source_id = models.UUIDField(null=True, blank=True)
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    currency_code = models.CharField(max_length=3, default="PGK")
    transaction_date = models.DateTimeField(default=timezone.now)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
    )

    class Meta:
        db_table = "customer_account_transactions"
        ordering = ["-transaction_date", "-created_at"]
        indexes = [
            models.Index(
                fields=["customer_account", "transaction_date"],
                name="cust_acct_tx_date_idx",
            ),
            models.Index(
                fields=["business", "transaction_type"],
                name="cust_acct_tx_type_idx",
            ),
        ]

    def __str__(self):
        return f"{self.transaction_type} {self.amount} ({self.customer_account_id})"
