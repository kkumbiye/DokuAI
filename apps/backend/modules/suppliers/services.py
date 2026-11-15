"""Supplier domain services. All mutations go through here."""

from django.db import transaction

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.database.sequences import next_reference
from doku_platform.events.services import emit
from modules.organisation.models import Business
from modules.suppliers.models import Supplier, SupplierContact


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


@transaction.atomic
def create_supplier(*, business, name, **fields):
    """Create a supplier and allocate its ``SUP-YYYY-NNNNNN`` number."""
    business = _business(business)
    supplier = Supplier(business=business, name=name, **fields)
    supplier.supplier_number = next_reference(business, "supplier", "SUP")
    supplier.save()
    emit(
        "supplier.created",
        "supplier",
        supplier.id,
        {
            "supplier_id": str(supplier.id),
            "supplier_number": supplier.supplier_number,
            "name": supplier.name,
        },
        business=business,
    )
    return supplier


@transaction.atomic
def update_supplier(supplier: Supplier, **fields):
    """Update mutable supplier fields. The supplier number never changes."""
    for key, value in fields.items():
        if key in {"id", "business", "supplier_number"}:
            continue
        setattr(supplier, key, value)
    supplier.save()
    return supplier


@transaction.atomic
def add_contact(*, supplier, name, **fields) -> SupplierContact:
    """Add a contact person to a supplier."""
    return SupplierContact.objects.create(
        business_id=supplier.business_id, supplier=supplier, name=name, **fields
    )
