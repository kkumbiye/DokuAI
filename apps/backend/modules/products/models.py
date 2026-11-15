"""Product catalogue: categories, products, barcodes and priced services."""

from decimal import Decimal

from django.db import models

from doku_platform.database.models import BusinessScopedModel, StatusModel


class ProductCategory(BusinessScopedModel, StatusModel):
    """Hierarchical product category."""

    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        related_name="children",
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)

    class Meta:
        db_table = "product_categories"
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "name", "parent"],
                name="unique_category_name_per_business_parent",
            )
        ]
        indexes = [
            models.Index(fields=["business", "parent"], name="categories_business_parent_idx")
        ]

    def __str__(self):
        return self.full_path

    @property
    def full_path(self) -> str:
        """Slash-separated path from the root category, cycle-safe."""
        parts = [self.name]
        node = self.parent
        depth = 0
        while node is not None and depth < 20:
            parts.append(node.name)
            node = node.parent
            depth += 1
        return " / ".join(reversed(parts))


class Product(BusinessScopedModel, StatusModel):
    """A physical item the business buys and sells."""

    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.SET_NULL,
        related_name="products",
        null=True,
        blank=True,
    )
    sku = models.CharField(max_length=64, db_index=True)
    barcode = models.CharField(max_length=64, blank=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    unit_of_measure = models.CharField(max_length=32, default="unit")
    purchase_cost = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    selling_price = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    currency_code = models.CharField(max_length=3, default="PGK")
    track_inventory = models.BooleanField(default=True)
    reorder_level = models.DecimalField(max_digits=18, decimal_places=3, default=Decimal("0.000"))

    class Meta:
        db_table = "products"
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "sku"], name="unique_sku_per_business"
            )
        ]
        indexes = [
            models.Index(fields=["business", "name"], name="products_business_name_idx"),
            models.Index(fields=["business", "barcode"], name="products_business_barcode_idx"),
            models.Index(fields=["business", "category"], name="products_business_category_idx"),
        ]

    def __str__(self):
        return f"{self.sku} — {self.name}"


class ProductBarcode(BusinessScopedModel):
    """An additional barcode representation for a product."""

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="barcodes")
    barcode_value = models.CharField(max_length=128, db_index=True)
    barcode_type = models.CharField(max_length=32, default="EAN13")
    is_primary = models.BooleanField(default=False)

    class Meta:
        db_table = "product_barcodes"
        ordering = ["-is_primary", "barcode_value"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "barcode_value"],
                name="unique_barcode_per_business",
            )
        ]
        indexes = [
            models.Index(fields=["product", "is_primary"], name="product_barcodes_primary_idx")
        ]

    def __str__(self):
        return self.barcode_value


class Service(BusinessScopedModel, StatusModel):
    """A priced service such as photocopying, printing or design."""

    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.SET_NULL,
        related_name="services",
        null=True,
        blank=True,
    )
    service_code = models.CharField(max_length=32, db_index=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    standard_price = models.DecimalField(max_digits=18, decimal_places=2, default=Decimal("0.00"))
    currency_code = models.CharField(max_length=3, default="PGK")

    class Meta:
        db_table = "services"
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["business", "service_code"],
                name="unique_service_code_per_business",
            )
        ]
        indexes = [
            models.Index(fields=["business", "name"], name="services_business_name_idx"),
            models.Index(fields=["business", "category"], name="services_business_category_idx"),
        ]

    def __str__(self):
        return f"{self.service_code} — {self.name}"
