"""Read-only report aggregates over other modules' models.

This module owns no tables and never writes. It reads via the ORM and lazy
imports of the owning modules so this package stays import-safe.
"""

from collections import defaultdict
from decimal import Decimal
from typing import Any

from django.db.models import Count, F, Sum

from doku_platform.core.money import money

ZERO = money("0.00")


def _parse_date(value):
    if value is None:
        return None
    if hasattr(value, "isoformat"):
        return value
    from datetime import date as _date

    if isinstance(value, _date):
        return value
    return value


def _scope_by(business, queryset, branch_id=None):
    if branch_id:
        queryset = queryset.filter(branch_id=branch_id)
    return queryset


# --- daily sales ------------------------------------------------------------


def daily_sales(business, *, start_date=None, end_date=None, branch_id=None):
    from modules.sales.models import Sale

    qs = (
        Sale.objects.filter(
            business=business,
            sale_status__in=[
                "Completed",
                "Partially Refunded",
                "Refunded",
            ],
        )
        .select_related("branch")
        .order_by("sale_date")
    )
    qs = _scope_by(business, qs, branch_id)
    if start_date:
        qs = qs.filter(sale_date__gte=start_date)
    if end_date:
        qs = qs.filter(sale_date__lte=end_date)

    rows = (
        qs.annotate(day=F("sale_date"))
        .values("day")
        .annotate(
            gross=Sum("subtotal"),
            discounts=Sum("discount_total"),
            tax=Sum("tax_total"),
            net=Sum("grand_total"),
            count=Count("pk"),
        )
        .order_by("day")
    )
    return [
        {
            "date": row["day"],
            "gross": str(money(row["gross"] or 0)),
            "discounts": str(money(row["discounts"] or 0)),
            "tax": str(money(row["tax"] or 0)),
            "net": str(money(row["net"] or 0)),
            "transaction_count": row["count"],
        }
        for row in rows
    ]


def daily_sales_payment_breakdown(business, *, start_date=None, end_date=None,
                                   branch_id=None):
    from modules.payments.models import Payment

    qs = Payment.objects.filter(
        business=business,
        payment_status="Completed",
        sale__isnull=False,
    ).exclude(sale__sale_status="Cancelled").select_related("sale")
    qs = _scope_by(business, qs, branch_id)
    if start_date:
        qs = qs.filter(payment_date__gte=start_date)
    if end_date:
        qs = qs.filter(payment_date__lte=end_date)
    return qs.values("payment_method").annotate(total=Sum("amount")).order_by("payment_method")


# --- inventory summary -------------------------------------------------------


def inventory_summary(business, *, branch_id=None):
    from modules.inventory.models import StockBalance

    qs = StockBalance.objects.filter(business=business).select_related(
        "product", "stock_location"
    )
    qs = _scope_by(business, qs, branch_id)
    location_rows = []
    total_value = ZERO
    total_quantity = money("0.000")
    on_hand_by_product = defaultdict(Decimal)
    product_by_id = {}
    for balance in qs:
        value = money(balance.quantity_on_hand * (balance.product.purchase_cost or 0))
        total_value += value
        total_quantity += balance.quantity_on_hand
        product = balance.product
        if product is not None and product.pk is not None:
            on_hand_by_product[product.pk] += balance.quantity_on_hand
            product_by_id[product.pk] = product
        location_rows.append(
            {
                "location_id": str(balance.stock_location_id),
                "location_name": balance.stock_location.name,
                "quantity_on_hand": str(balance.quantity_on_hand),
                "stock_value": str(value),
                "product_name": product.name if product else "",
            }
        )

    # Low stock is a product-level question: aggregate the on-hand quantity
    # across every balance of a product and compare it with that product's
    # reorder level.  A reorder level of zero means inventory is not tracked
    # for the product and it is never reported as low stock.
    low_stock_rows: list[dict[str, Any]] = []
    for product_id, quantity in on_hand_by_product.items():
        product = product_by_id.get(product_id)
        reorder_level = product.reorder_level if product is not None else None
        if product is None or reorder_level is None or reorder_level <= 0:
            continue
        if quantity > reorder_level:
            continue
        low_stock_rows.append(
            {
                "product_id": str(product_id),
                "product_name": product.name or "",
                "quantity_on_hand": str(quantity),
                "reorder_level": str(reorder_level),
            }
        )
    low_stock_rows.sort(key=lambda row: Decimal(row["quantity_on_hand"]))

    return {
        "by_location": location_rows,
        "total_quantity_on_hand": str(total_quantity),
        "total_stock_value": str(total_value),
        "low_stock_count": len(low_stock_rows),
        "low_stock_products": low_stock_rows,
    }


# --- printing jobs ----------------------------------------------------------


def printing_jobs_report(business, *, start_date=None, end_date=None):
    from modules.printing.models import PrintingJob

    qs = PrintingJob.objects.filter(business=business)
    if start_date:
        qs = qs.filter(received_at__date__gte=start_date)
    if end_date:
        qs = qs.filter(received_at__date__lte=end_date)

    by_status = dict(
        qs.values("job_status").annotate(n=Count("pk")).order_by().values_list(
            "job_status", "n"
        )
    )
    by_priority = dict(
        qs.values("priority").annotate(n=Count("pk")).order_by().values_list(
            "priority", "n"
        )
    )
    completed = qs.filter(job_status="Completed", completed_at__isnull=False)
    total_jobs = qs.count()
    jobs_completed_in_range = completed.count()
    average_hours = None
    if completed.exists():
        diffs = completed.annotate(
            delta=F("completed_at") - F("received_at")
        ).aggregate(total_seconds=Sum(F("delta")))["total_seconds"]
        if diffs:
            average_hours = str(round(diffs.total_seconds() / 3600, 2))
    return {
        "total_jobs": total_jobs,
        "by_status": by_status,
        "by_priority": by_priority,
        "average_turnaround_hours": average_hours,
        "jobs_completed_in_range": jobs_completed_in_range,
    }


# --- cash summary -----------------------------------------------------------


def cash_summary(business, *, start_date=None, end_date=None, branch_id=None):
    from modules.payments.models import CashSession, Payment

    cash_in = Payment.objects.filter(
        business=business,
        payment_method="Cash",
        payment_status="Completed",
    )
    cash_refunds = Payment.objects.filter(
        business=business,
        payment_method="Cash",
        payment_status="Reversed",
    )
    sessions_qs = CashSession.objects.filter(
        business=business,
        cash_session_status__in=["Closed", "Reconciled"],
    )
    cash_in = _scope_by(business, cash_in, branch_id)
    cash_refunds = _scope_by(business, cash_refunds, branch_id)
    sessions_qs = _scope_by(business, sessions_qs, branch_id)
    if start_date:
        cash_in = cash_in.filter(payment_date__gte=start_date)
        cash_refunds = cash_refunds.filter(payment_date__gte=start_date)
        sessions_qs = sessions_qs.filter(opened_at__date__gte=start_date)
    if end_date:
        cash_in = cash_in.filter(payment_date__lte=end_date)
        cash_refunds = cash_refunds.filter(payment_date__lte=end_date)
        sessions_qs = sessions_qs.filter(opened_at__date__lte=end_date)

    sessions_by_variance = list(
        sessions_qs.values("session_number", "variance", "cash_session_status").order_by(
            "-opened_at"
        )
    )
    for row in sessions_by_variance:
        row["variance"] = str(row["variance"] or 0)
    return {
        "cash_received": str(money(cash_in.aggregate(total=Sum("amount"))["total"] or 0)),
        "cash_refunded": str(
            money(cash_refunds.aggregate(total=Sum("amount"))["total"] or 0)
        ),
        "net_cash": str(
            money(
                cash_in.aggregate(total=Sum("amount"))["total"] or 0
                - cash_refunds.aggregate(total=Sum("amount"))["total"]
                or 0
            )
        ),
        "session_count": sessions_qs.count(),
        "sessions_by_variance": sessions_by_variance,
    }


# --- customer balances ------------------------------------------------------


def customer_balances(business, *, branch_id=None):
    from modules.customers.models import CustomerAccount

    accounts = CustomerAccount.objects.filter(
        business=business, customer__isnull=False
    ).select_related("customer")
    if branch_id:
        accounts = accounts.filter(customer__branch_id=branch_id)
    result = []
    for account in accounts:
        outstanding = account.outstanding_balance
        credit_limit = account.credit_limit or 0
        result.append(
            {
                "customer_id": str(account.customer_id),
                "customer_name": account.customer.display_name,
                "currency_code": account.currency_code,
                "credit_limit": str(money(credit_limit)),
                "outstanding": str(money(outstanding)),
                "over_limit": outstanding > credit_limit,
            }
        )
    return result


# --- sales summary (top products) -------------------------------------------


def sales_summary(business, *, start_date=None, end_date=None):
    from modules.sales.models import SaleItem

    qs = SaleItem.objects.filter(
        sale__business=business,
        sale__sale_status__in=[
            "Completed",
            "Partially Refunded",
            "Refunded",
        ],
    ).select_related("product", "service", "sale")
    if start_date:
        qs = qs.filter(sale__sale_date__gte=start_date)
    if end_date:
        qs = qs.filter(sale__sale_date__lte=end_date)

    top = (
        qs.values("product__name")
        .annotate(
            revenue=Sum("line_total"),
            quantity=Sum("quantity"),
            sales=Count("sale", distinct=True),
        )
        .order_by("-revenue")[:10]
    )
    total_sales = qs.aggregate(total=Sum("line_total"))["total"] or 0
    total_quantity = qs.aggregate(total=Sum("quantity"))["total"] or 0
    return {
        "total_sales": str(money(total_sales)),
        "total_quantity": str(money("0.000") if total_quantity == 0 else total_quantity),
        "top_products": [
            {
                "product_name": row["product__name"] or "Untitled",
                "revenue": str(money(row["revenue"] or 0)),
                "quantity": str(row["quantity"] or 0),
                "sales": row["sales"],
            }
            for row in top
        ],
    }
