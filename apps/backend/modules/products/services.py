"""Product and service catalogue services. All mutations go through here."""

from django.db import transaction

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.core.money import money
from doku_platform.events.services import emit
from modules.organisation.models import Business
from modules.products.models import Product, ProductBarcode, ProductCategory, Service

MONEY_FIELDS = {"purchase_cost", "selling_price", "standard_price"}


def _business(business) -> Business:
    """Accept a ``Business`` instance or its identifier."""
    if isinstance(business, Business):
        return business
    resolved = Business.objects.filter(pk=getattr(business, "id", business)).first()
    if resolved is None:
        raise DokuAPIError(
            "The business could not be found.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
        )
    return resolved


def _normalise_money(fields: dict) -> dict:
    for key in MONEY_FIELDS & fields.keys():
        fields[key] = money(fields[key])
    return fields


@transaction.atomic
def create_product(*, business, sku, name, category=None, **fields):
    """Create a product. SKUs are unique within a business."""
    business = _business(business)
    if Product.objects.filter(business=business, sku=sku).exists():
        raise DokuAPIError(
            "A product with this SKU already exists.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"sku": sku},
        )
    product = Product.objects.create(
        business=business,
        sku=sku,
        name=name,
        category=category,
        **_normalise_money(fields),
    )
    emit(
        "product.created",
        "product",
        product.id,
        {
            "product_id": str(product.id),
            "sku": product.sku,
            "name": product.name,
            "category_id": str(product.category_id) if product.category_id else None,
            "selling_price": str(product.selling_price),
        },
        business=business,
    )
    return product


@transaction.atomic
def update_product(product: Product, **fields):
    """Update mutable product fields."""
    for key, value in fields.items():
        if key in {"id", "business", "sku"}:
            continue
        setattr(product, key, value)
    product.save()
    return product


@transaction.atomic
def create_category(*, business, name, parent=None, description=""):
    """Create a product category. Names are unique per business and parent."""
    business = _business(business)
    if ProductCategory.objects.filter(business=business, name=name, parent=parent).exists():
        raise DokuAPIError(
            "A category with this name already exists at this level.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"name": name, "parent_id": str(parent.id) if parent else None},
        )
    return ProductCategory.objects.create(
        business=business, name=name, parent=parent, description=description
    )


@transaction.atomic
def update_category(category: ProductCategory, **fields):
    for key, value in fields.items():
        if key in {"id", "business"}:
            continue
        setattr(category, key, value)
    category.save()
    return category


@transaction.atomic
def create_service(*, business, service_code, name, category=None, **fields):
    """Create a priced service. Service codes are unique per business."""
    business = _business(business)
    if Service.objects.filter(business=business, service_code=service_code).exists():
        raise DokuAPIError(
            "A service with this code already exists.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"service_code": service_code},
        )
    service = Service.objects.create(
        business=business,
        service_code=service_code,
        name=name,
        category=category,
        **_normalise_money(fields),
    )
    emit(
        "service.created",
        "service",
        service.id,
        {
            "service_id": str(service.id),
            "service_code": service.service_code,
            "name": service.name,
            "standard_price": str(service.standard_price),
        },
        business=business,
    )
    return service


@transaction.atomic
def update_service(service: Service, **fields):
    for key, value in fields.items():
        if key in {"id", "business", "service_code"}:
            continue
        setattr(service, key, value)
    service.save()
    return service


def find_by_barcode(business, barcode):
    """Resolve a product by its primary barcode field or any registered barcode.

    Returns ``None`` when no product matches.
    """
    value = (barcode or "").strip()
    if not value:
        return None
    product = Product.objects.filter(business=business, barcode=value).first()
    if product is not None:
        return product
    link = (
        ProductBarcode.objects.filter(business=business, barcode_value=value)
        .select_related("product")
        .first()
    )
    return link.product if link is not None else None
