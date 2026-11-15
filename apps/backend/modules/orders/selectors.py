"""Read-side queries for the orders module."""

from django.db.models import Prefetch, Q

from modules.orders.models import FulfilmentRecord, Order, OrderItem, OrderStatusHistory


def orders_for(
    business,
    *,
    status=None,
    order_type=None,
    customer=None,
    branch=None,
    start_date=None,
    end_date=None,
    search=None,
):
    queryset = Order.objects.filter(business=business).select_related(
        "branch", "customer", "created_by"
    ).prefetch_related(
        Prefetch("items", queryset=OrderItem.objects.order_by("line_number"))
    )
    if status:
        queryset = queryset.filter(order_status=status)
    if order_type:
        queryset = queryset.filter(order_type=order_type)
    if customer:
        queryset = queryset.filter(customer_id=customer)
    if branch:
        queryset = queryset.filter(branch_id=branch)
    if start_date:
        queryset = queryset.filter(order_date__gte=start_date)
    if end_date:
        queryset = queryset.filter(order_date__lte=end_date)
    if search:
        queryset = queryset.filter(
            Q(order_number__icontains=search)
            | Q(customer__first_name__icontains=search)
            | Q(customer__last_name__icontains=search)
            | Q(customer__organisation_name__icontains=search)
        )
    return queryset


def get_order(business, pk) -> Order:
    return (
        Order.objects.filter(business=business, pk=pk)
        .select_related("branch", "customer", "created_by")
        .prefetch_related(
            Prefetch("items", queryset=OrderItem.objects.order_by("line_number")),
            Prefetch("status_history", queryset=OrderStatusHistory.objects.order_by("created_at")),
            Prefetch("fulfilments", queryset=FulfilmentRecord.objects.order_by("-created_at")),
        )
        .get()
    )
