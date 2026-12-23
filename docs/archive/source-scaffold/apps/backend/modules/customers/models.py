"""
Customers Models

Customer and related models.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator, MaxValueValidator

from doku_backend.modules.identity.models import User


class CustomerGroup(models.Model):
    """
    Customer groups for categorization and pricing.
    """

    name = models.CharField(_("name"), max_length=100)
    description = models.TextField(_("description"), blank=True)
    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.CASCADE,
        related_name="customer_groups",
    )
    # Pricing
    discount_percentage = models.DecimalField(
        _("discount percentage"),
        max_digits=5,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )
    # Credit
    credit_limit = models.DecimalField(
        _("credit limit"),
        max_digits=15,
        decimal_places=2,
        default=0,
    )
    payment_terms_days = models.PositiveIntegerField(
        _("payment terms (days)"),
        default=30,
    )
    # Status
    is_active = models.BooleanField(_("active"), default=True)
    created_at = models.DateTimeField(_("created at"), auto_now_add=True)
    updated_at = models.DateTimeField(_("updated at"), auto_now=True)

    class Meta:
        verbose_name = _("customer group")
        verbose_name_plural = _("customer groups")
        ordering = ["name"]
        unique_together = [["business", "name"]]

    def __str__(self):
        return self.name


class Customer(models.Model):
    """
    Customer model.

    Represents a business or individual customer.
    """

    class CustomerType(models.TextChoices):
        INDIVIDUAL = "individual", _("Individual")
        COMPANY = "company", _("Company")
        GOVERNMENT = "government", _("Government")
        NONPROFIT = "nonprofit", _("Non-Profit")

    class CustomerStatus(models.TextChoices):
        ACTIVE = "active", _("Active")
        INACTIVE = "inactive", _("Inactive")
        BLOCKED = "blocked", _("Blocked")
        PROSPECT = "prospect", _("Prospect")

    # Basic info
    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.CASCADE,
        related_name="customers",
    )
    branch = models.ForeignKey(
        "organisation.Branch",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="customers",
    )
    customer_group = models.ForeignKey(
        CustomerGroup,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="customers",
    )

    # Identity
    customer_type = models.CharField(
        _("customer type"),
        max_length=20,
        choices=CustomerType.choices,
        default=CustomerType.COMPANY,
    )
    status = models.CharField(
        _("status"),
        max_length=20,
        choices=CustomerStatus.choices,
        default=CustomerStatus.ACTIVE,
    )

    # Company info
    company_name = models.CharField(_("company name"), max_length=255, blank=True)
    trade_name = models.CharField(_("trade name"), max_length=255, blank=True)
    tax_id = models.CharField(_("tax ID"), max_length=50, blank=True)
    registration_number = models.CharField(_("registration number"), max_length=50, blank=True)

    # Contact person
    contact_first_name = models.CharField(_("contact first name"), max_length=150, blank=True)
    contact_last_name = models.CharField(_("contact last name"), max_length=150, blank=True)
    contact_email = models.EmailField(_("contact email"), blank=True)
    contact_phone = models.CharField(_("contact phone"), max_length=50, blank=True)
    contact_mobile = models.CharField(_("contact mobile"), max_length=50, blank=True)

    # Addresses
    billing_address = models.JSONField(_("billing address"), default=dict, blank=True)
    shipping_address = models.JSONField(_("shipping address"), default=dict, blank=True)

    # Financial
    credit_limit = models.DecimalField(
        _("credit limit"),
        max_digits=15,
        decimal_places=2,
        default=0,
    )
    payment_terms_days = models.PositiveIntegerField(
        _("payment terms (days)"),
        default=30,
    )
    currency = models.CharField(_("currency"), max_length=3, default="USD")

    # Account
    account_number = models.CharField(_("account number"), max_length=50, blank=True, unique=True)
    notes = models.TextField(_("notes"), blank=True)

    # Metadata
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_customers",
    )
    updated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="updated_customers",
    )
    created_at = models.DateTimeField(_("created at"), auto_now_add=True)
    updated_at = models.DateTimeField(_("updated at"), auto_now=True)

    class Meta:
        verbose_name = _("customer")
        verbose_name_plural = _("customers")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["business", "status"]),
            models.Index(fields=["business", "customer_type"]),
            models.Index(fields=["account_number"]),
            models.Index(fields=["contact_email"]),
            models.Index(fields=["company_name"]),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "account_number"],
                name="unique_account_number_per_business",
            ),
        ]

    def __str__(self):
        if self.company_name:
            return f"{self.company_name} ({self.account_number})"
        return f"{self.contact_first_name} {self.contact_last_name} ({self.account_number})"

    @property
    def display_name(self):
        """Get display name for customer."""
        if self.company_name:
            return self.company_name
        return f"{self.contact_first_name} {self.contact_last_name}".strip()

    @property
    def full_name(self):
        """Get full name for individual customers."""
        return f"{self.contact_first_name} {self.contact_last_name}".strip()

    def get_billing_address(self) -> dict:
        """Get formatted billing address."""
        return self.billing_address or {}

    def get_shipping_address(self) -> dict:
        """Get formatted shipping address."""
        return self.shipping_address or self.get_billing_address()


class CustomerContact(models.Model):
    """
    Additional contacts for a customer.
    """

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="contacts",
    )
    first_name = models.CharField(_("first name"), max_length=150)
    last_name = models.CharField(_("last name"), max_length=150)
    email = models.EmailField(_("email"), blank=True)
    phone = models.CharField(_("phone"), max_length=50, blank=True)
    mobile = models.CharField(_("mobile"), max_length=50, blank=True)
    position = models.CharField(_("position"), max_length=100, blank=True)
    department = models.CharField(_("department"), max_length=100, blank=True)
    is_primary = models.BooleanField(_("primary contact"), default=False)
    is_billing = models.BooleanField(_("billing contact"), default=False)
    is_shipping = models.BooleanField(_("shipping contact"), default=False)
    notes = models.TextField(_("notes"), blank=True)
    created_at = models.DateTimeField(_("created at"), auto_now_add=True)
    updated_at = models.DateTimeField(_("updated at"), auto_now=True)

    class Meta:
        verbose_name = _("customer contact")
        verbose_name_plural = _("customer contacts")
        ordering = ["-is_primary", "last_name", "first_name"]
        indexes = [
            models.Index(fields=["customer", "is_primary"]),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.customer})"


class CustomerNote(models.Model):
    """
    Notes and activity log for customers.
    """

    class NoteType(models.TextChoices):
        NOTE = "note", _("Note")
        CALL = "call", _("Call")
        MEETING = "meeting", _("Meeting")
        EMAIL = "email", _("Email")
        TASK = "task", _("Task")
        SYSTEM = "system", _("System")

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="notes",
    )
    note_type = models.CharField(
        _("note type"),
        max_length=20,
        choices=NoteType.choices,
        default=NoteType.NOTE,
    )
    title = models.CharField(_("title"), max_length=255)
    content = models.TextField(_("content"))
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="customer_notes",
    )
    is_private = models.BooleanField(_("private"), default=False)
    created_at = models.DateTimeField(_("created at"), auto_now_add=True)
    updated_at = models.DateTimeField(_("updated at"), auto_now=True)

    class Meta:
        verbose_name = _("customer note")
        verbose_name_plural = _("customer notes")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["customer", "created_at"]),
        ]

    def __str__(self):
        return f"{self.title} - {self.customer}"