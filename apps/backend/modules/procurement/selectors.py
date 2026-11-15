"""Read-side queries for the procurement module."""

from django.db.models import Prefetch, Q

from modules.procurement.models import (
    GoodsReceipt,
    GoodsReceiptItem,
    PurchaseOrder,
    PurchaseOrderItem,
    PurchaseRequest,
)


def purchase_requests_for(business, *, status=None, branch=None, search=None):
    queryset = PurchaseRequest.objects.filter(business=business).select_related(
        "branch", "requested_by"
    )
    if status:
        queryset = queryset.filter(request_status=status)
    if branch:
        queryset = queryset.filter(branch_id=branch)
    if search:
        queryset = queryset.filter(
            Q(request_number__icontains=search) | Q(reason__icontains=search)
        )
    return queryset


def purchase_orders_for(
    business,
    *,
    status=None,
    supplier=None,
    branch=None,
    start_date=None,
    end_date=None,
    search=None,
):
    queryset = PurchaseOrder.objects.filter(business=business).select_related(
        "branch", "supplier", "created_by", "approved_by"
    ).prefetch_related(
        Prefetch("items", queryset=PurchaseOrderItem.objects.order_by("created_at")),
        Prefetch("goods_receipts", queryset=GoodsReceipt.objects.order_by("-received_at")),
    )
    if status:
        queryset = queryset.filter(status=status)
    if supplier:
        queryset = queryset.filter(supplier_id=supplier)
    if branch:
        queryset = queryset.filter(branch_id=branch)
    if start_date:
        queryset = queryset.filter(order_date__gte=start_date)
    if end_date:
        queryset = queryset.filter(order_date__lte=end_date)
    if search:
        queryset = queryset.filter(
            Q(purchase_order_number__icontains=search)
            | Q(supplier__name__icontains=search)
        )
    return queryset


def get_purchase_order(business, pk) -> PurchaseOrder:
    return (
        PurchaseOrder.objects.filter(business=business, pk=pk)
        .select_related("branch", "supplier", "created_by", "approved_by")
        .prefetch_related(
            Prefetch("items", queryset=PurchaseOrderItem.objects.order_by("created_at")),
            Prefetch("goods_receipts", queryset=GoodsReceipt.objects.order_by("-received_at")),
        )
        .get()
    )


def goods_receipts_for(business, *, purchase_order=None, status=None):
    queryset = GoodsReceipt.objects.filter(business=business).select_related(
        "purchase_order", "received_by"
    ).prefetch_related(
        Prefetch("items", queryset=GoodsReceiptItem.objects.order_by("created_at"))
    )
    if purchase_order:
        queryset = queryset.filter(purchase_order_id=purchase_order)
    if status:
        queryset = queryset.filter(status=status)
    return queryset
