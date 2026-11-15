"""Supplier records and contacts."""

from django.db import models

from doku_platform.database.models import BusinessScopedModel, StatusModel


class Supplier(BusinessScopedModel, StatusModel):
    """A business that supplies stock or services to Doku's business."""

    supplier_number = models.CharField(max_length=32, db_index=True)
    name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=150, blank=True)
    phone_number = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    tax_or_registration_number = models.CharField(max_length=64, blank=True)
    payment_terms = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "suppliers"
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "supplier_number"],
                name="unique_supplier_number_per_business",
            )
        ]
        indexes = [
            models.Index(fields=["business", "name"], name="suppliers_business_name_idx"),
        ]

    def __str__(self):
        return f"{self.supplier_number} — {self.name}"


class SupplierContact(BusinessScopedModel):
    """A named contact person at a supplier."""

    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name="contacts")
    name = models.CharField(max_length=150)
    position = models.CharField(max_length=100, blank=True)
    phone_number = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    is_primary = models.BooleanField(default=False)

    class Meta:
        db_table = "supplier_contacts"
        ordering = ["-is_primary", "name"]
        indexes = [
            models.Index(fields=["supplier", "is_primary"], name="supplier_contacts_primary_idx")
        ]

    def __str__(self):
        return f"{self.name} ({self.supplier_id})"
