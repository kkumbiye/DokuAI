"""Read-side queries for the payments module."""

from django.db.models import Q

from modules.payments.models import CashSession, Payment


def payments_for(
    business,
    *,
    sale=None,
    customer=None,
    payment_method=None,
    payment_status=None,
    start_date=None,
    end_date=None,
    search=None,
):
    queryset = Payment.objects.filter(business=business).select_related(
        "sale", "customer", "received_by"
    )
    if sale:
        queryset = queryset.filter(sale_id=sale)
    if customer:
        queryset = queryset.filter(customer_id=customer)
    if payment_method:
        queryset = queryset.filter(payment_method=payment_method)
    if payment_status:
        queryset = queryset.filter(payment_status=payment_status)
    if start_date:
        queryset = queryset.filter(payment_date__gte=start_date)
    if end_date:
        queryset = queryset.filter(payment_date__lte=end_date)
    if search:
        queryset = queryset.filter(
            Q(payment_number__icontains=search)
            | Q(external_reference__icontains=search)
        )
    return queryset


def cash_sessions_for(business, *, branch=None, status=None):
    queryset = CashSession.objects.filter(business=business).select_related(
        "branch", "opened_by", "closed_by"
    )
    if branch:
        queryset = queryset.filter(branch_id=branch)
    if status:
        queryset = queryset.filter(cash_session_status=status)
    return queryset
