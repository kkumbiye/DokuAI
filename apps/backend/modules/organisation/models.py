"""Organisation domain: businesses, legal entities, branches, departments."""

from django.db import models

from doku_platform.database.models import StatusModel, TimeStampedModel


class Business(TimeStampedModel, StatusModel):
    """A business using Doku. Every business-owned record points here."""

    BUSINESS_PROFILE_STATIONERY_PRINTING = "stationery_printing"

    name = models.CharField(max_length=200)
    trading_name = models.CharField(max_length=200, blank=True)
    registration_number = models.CharField(max_length=64, blank=True)
    business_profile = models.CharField(max_length=64, default=BUSINESS_PROFILE_STATIONERY_PRINTING)
    country_code = models.CharField(max_length=2, default="PG")
    default_currency = models.CharField(max_length=3, default="PGK")
    timezone = models.CharField(max_length=64, default="Pacific/Port_Moresby")
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)

    class Meta:
        db_table = "businesses"
        verbose_name_plural = "businesses"

    def __str__(self):
        return self.name


class LegalEntity(TimeStampedModel, StatusModel):
    business = models.ForeignKey(Business, on_delete=models.PROTECT, related_name="legal_entities")
    name = models.CharField(max_length=200)
    registration_number = models.CharField(max_length=64, blank=True)
    country_code = models.CharField(max_length=2, default="PG")

    class Meta:
        db_table = "legal_entities"
        verbose_name_plural = "legal entities"

    def __str__(self):
        return self.name


class Branch(TimeStampedModel, StatusModel):
    business = models.ForeignKey(Business, on_delete=models.PROTECT, related_name="branches")
    legal_entity = models.ForeignKey(
        LegalEntity, on_delete=models.PROTECT, related_name="branches", null=True, blank=True
    )
    branch_code = models.CharField(max_length=32)
    name = models.CharField(max_length=200)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    is_primary = models.BooleanField(default=False)

    class Meta:
        db_table = "branches"
        verbose_name_plural = "branches"
        constraints = [
            models.UniqueConstraint(
                fields=["business", "branch_code"], name="unique_branch_code_per_business"
            )
        ]

    def __str__(self):
        return f"{self.branch_code} — {self.name}"


class Department(TimeStampedModel, StatusModel):
    business = models.ForeignKey(Business, on_delete=models.PROTECT, related_name="departments")
    branch = models.ForeignKey(
        Branch, on_delete=models.PROTECT, related_name="departments", null=True, blank=True
    )
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    class Meta:
        db_table = "departments"

    def __str__(self):
        return self.name
