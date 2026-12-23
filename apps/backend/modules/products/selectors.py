"""Read-side queries for the product and service catalogue."""

from decimal import Decimal

from django.db.models import Q, Sum

from modules.products.models import Product, ProductBarcode, ProductCategory, Service


def list_products(
    business_id,
    *,
    search=None,
    category_id=None,
    status=None,
    low_stock=False,
):
    queryset = Product.objects.select_related("category").filter(business_id=business_id)
    if search:
        queryset = queryset.filter(
            Q(name__icontains=search)
            | Q(sku__icontains=search)
            | Q(barcode__icontains=search)
            | Q(barcodes__barcode_value__icontains=search)
        ).distinct()
    if category_id:
        queryset = queryset.filter(category_id=category_id)
    if status:
        queryset = queryset.filter(status=status)
    queryset = queryset.order_by("name")
    if low_stock:
        queryset = _filter_low_stock(business_id, queryset)
    return queryset


def _filter_low_stock(business_id, queryset):
    """Narrow products to those at or below their reorder level.

    Inventory owns stock tables. When the inventory capability is unavailable
    (module not installed, tables not migrated) the filter degrades to an empty
    result rather than failing the product screen.
    """
    try:
        from modules.inventory.models import StockBalance
    except Exception:
        return queryset.none()

    totals = None
    for field in ("quantity_on_hand", "quantity_available"):
        try:
            rows = (
                StockBalance.objects.filter(business_id=business_id)
                .values("product_id")
                .annotate(total=Sum(field))
            )
            totals = {row["product_id"]: row["total"] for row in rows}
            break
        except Exception:
            continue
    if totals is None:
        return queryset.none()

    low_ids = [
        product_id
        for product_id, reorder_level in queryset.filter(
            track_inventory=True
        ).values_list("id", "reorder_level")
        if reorder_level is not None
        and reorder_level > 0
        and totals.get(product_id, Decimal("0.000")) <= reorder_level
    ]
    return queryset.filter(id__in=low_ids)


def get_product(business_id, product_id):
    return Product.objects.select_related("category").filter(
        business_id=business_id, pk=product_id
    ).first()


def list_categories(business_id, *, search=None, status=None):
    queryset = ProductCategory.objects.select_related("parent").filter(
        business_id=business_id
    )
    if search:
        queryset = queryset.filter(name__icontains=search)
    if status:
        queryset = queryset.filter(status=status)
    return queryset.order_by("name")


def get_category(business_id, category_id):
    return ProductCategory.objects.filter(business_id=business_id, pk=category_id).first()


def list_services(business_id, *, search=None, status=None):
    queryset = Service.objects.select_related("category").filter(business_id=business_id)
    if search:
        queryset = queryset.filter(
            Q(name__icontains=search)
            | Q(service_code__icontains=search)
            | Q(description__icontains=search)
        )
    if status:
        queryset = queryset.filter(status=status)
    return queryset.order_by("name")


def get_service(business_id, service_id):
    return Service.objects.select_related("category").filter(
        business_id=business_id, pk=service_id
    ).first()


def barcodes_for_product(business_id, product_id):
    return ProductBarcode.objects.filter(
        business_id=business_id, product_id=product_id
    ).order_by("-is_primary", "barcode_value")
