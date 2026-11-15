"""Read-side queries for the sales module."""

from django.db.models import Count, Prefetch, Q, Sum

from modules.sales.models import Refund, Sale, SaleItem


def sales_for(
    business,
    *,
    status=None,
    payment_status=None,
    customer=None,
    branch=None,
    cashier=None,
    start_date=None,
    end_date=None,
    search=None,
):
    queryset = (
        Sale.objects.filter(business=business)
        .select_related("branch", "customer", "cashier", "receipt")
        .prefetch_related(Prefetch("items", queryset=SaleItem.objects.order_by("line_number")))
    )
    if status:
        queryset = queryset.filter(sale_status=status)
    if payment_status:
        queryset = queryset.filter(payment_status=payment_status)
    if customer:
        queryset = queryset.filter(customer_id=customer)
    if branch:
        queryset = queryset.filter(branch_id=branch)
    if cashier:
        queryset = queryset.filter(cashier_id=cashier)
    if start_date:
        queryset = queryset.filter(sale_date__gte=start_date)
    if end_date:
        queryset = queryset.filter(sale_date__lte=end_date)
    if search:
        queryset = queryset.filter(
            Q(sale_number__icontains=search)
            | Q(customer__first_name__icontains=search)
            | Q(customer__last_name__icontains=search)
            | Q(customer__organisation_name__icontains=search)
        )
    return queryset


def get_sale(business, pk) -> Sale:
    return (
        Sale.objects.filter(business=business, pk=pk)
        .select_related("branch", "customer", "cashier", "receipt")
        .prefetch_related(Prefetch("items", queryset=SaleItem.objects.order_by("line_number")))
        .get()
    )


def refunds_for(business, *, sale=None, status=None):
    queryset = Refund.objects.filter(sale__business=business).select_related(
        "sale", "requested_by", "approved_by"
    )
    if sale:
        queryset = queryset.filter(sale_id=sale)
    if status:
        queryset = queryset.filter(refund_status=status)
    return queryset


def sales_summary_for(business, *, start_date=None, end_date=None):
    """Aggregate used by dashboards: counts and totals for completed sales."""
    queryset = Sale.objects.filter(
        business=business, sale_status__in=["Completed", "Partially Refunded", "Refunded"]
    )
    if start_date:
        queryset = queryset.filter(sale_date__gte=start_date)
    if end_date:
        queryset = queryset.filter(sale_date__lte=end_date)
    return queryset.aggregate(
        sale_count=Count("pk"),
        subtotal=Sum("subtotal"),
        discount_total=Sum("discount_total"),
        tax_total=Sum("tax_total"),
        grand_total=Sum("grand_total"),
    )
