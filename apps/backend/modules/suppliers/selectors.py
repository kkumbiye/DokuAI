"""Read-side queries for the suppliers domain.

Supplier payables and purchase orders are owned by Finance and Procurement.
Those reads are optional: when the owning module or its tables are unavailable
the endpoint degrades to an empty list rather than failing the supplier screen.
"""

from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from django.db.models import Q

from modules.suppliers.models import Supplier, SupplierContact


def _search_filter(search: str) -> Q:
    return (
        Q(supplier_number__icontains=search)
        | Q(name__icontains=search)
        | Q(contact_person__icontains=search)
        | Q(phone_number__icontains=search)
        | Q(email__icontains=search)
    )


def list_suppliers(business_id, *, search=None, status=None):
    queryset = Supplier.objects.filter(business_id=business_id)
    if search:
        queryset = queryset.filter(_search_filter(search))
    if status:
        queryset = queryset.filter(status=status)
    return queryset.order_by("name")


def get_supplier(business_id, supplier_id):
    return Supplier.objects.filter(business_id=business_id, pk=supplier_id).first()


def list_contacts(business_id, supplier_id):
    return SupplierContact.objects.filter(
        business_id=business_id, supplier_id=supplier_id
    ).order_by("-is_primary", "name")


def _jsonable(value):
    if isinstance(value, (UUID, Decimal, datetime, date)):
        return str(value)
    return value


def supplier_transactions(supplier):
    """Payables entries for a supplier, when Finance is available."""
    try:
        from modules.finance.models import SupplierTransaction
    except Exception:
        return []
    try:
        rows = SupplierTransaction.objects.filter(supplier=supplier).values(
            "id",
            "transaction_date",
            "transaction_type",
            "amount",
            "currency_code",
            "description",
            "status",
        )
        return [{key: _jsonable(value) for key, value in row.items()} for row in rows]
    except Exception:
        return []


def supplier_purchase_orders(supplier):
    """Purchase orders raised for a supplier, when Procurement is available."""
    try:
        from modules.procurement.models import PurchaseOrder
    except Exception:
        return []
    try:
        rows = PurchaseOrder.objects.filter(supplier=supplier).values(
            "id",
            "order_number",
            "status",
            "order_date",
            "total_amount",
            "currency_code",
        )
        return [{key: _jsonable(value) for key, value in row.items()} for row in rows]
    except Exception:
        return []
