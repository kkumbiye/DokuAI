"""Web views for inventory, point of sale, orders, printing and procurement."""

from datetime import datetime, time
from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from web.parsing import (
    InputError,
    decimal_value,
    optional_date,
    text,
)
from web.workspace import error_message, permission_required, render_screen


def _lines_from_post(request, *, with_cost=False):
    kinds = request.POST.getlist("line_kind")
    ids = request.POST.getlist("line_id")
    quantities = request.POST.getlist("line_quantity")
    costs = request.POST.getlist("line_cost") if with_cost else []
    if not kinds:
        kinds = ["product"] * len(ids)
    lines = []
    for index, item_id in enumerate(ids):
        item_id = (item_id or "").strip()
        if not item_id:
            continue
        kind = (kinds[index] if index < len(kinds) else "product") or "product"
        raw_quantity = (quantities[index] if index < len(quantities) else "") or "1"
        try:
            quantity = Decimal(raw_quantity.strip())
        except (InvalidOperation, ValueError):
            raise InputError("Enter each line quantity as a number.") from None
        if quantity <= 0:
            raise InputError("Each line quantity must be greater than zero.")
        line = {"quantity": quantity}
        if kind == "service":
            line["service"] = item_id
        else:
            line["product"] = item_id
        if with_cost:
            raw_cost = (costs[index] if index < len(costs) else "").strip()
            if raw_cost:
                try:
                    cost = Decimal(raw_cost)
                except (InvalidOperation, ValueError):
                    raise InputError("Enter each unit cost as a number.") from None
                if cost < 0:
                    raise InputError("Unit cost cannot be negative.")
                line["unit_cost"] = cost
                if kind != "service":
                    line["quantity_ordered"] = quantity
        lines.append(line)
    if not lines:
        raise InputError("Add at least one item.")
    return lines


def _po_lines_from_post(request):
    ids = request.POST.getlist("line_id")
    quantities = request.POST.getlist("line_quantity")
    costs = request.POST.getlist("line_cost")
    lines = []
    for index, raw_id in enumerate(ids):
        raw_id = (raw_id or "").strip()
        if not raw_id:
            continue
        raw_quantity = (quantities[index] if index < len(quantities) else "").strip()
        try:
            quantity = Decimal(raw_quantity)
        except (InvalidOperation, ValueError):
            raise InputError("Enter each order quantity as a number.") from None
        if quantity <= 0:
            raise InputError("Each order quantity must be greater than zero.")
        raw_cost = (costs[index] if index < len(costs) else "").strip()
        if not raw_cost:
            raise InputError("Enter a unit cost for each line.")
        try:
            unit_cost = Decimal(raw_cost)
        except (InvalidOperation, ValueError):
            raise InputError("Enter each unit cost as a number.") from None
        if unit_cost < 0:
            raise InputError("Unit cost cannot be negative.")
        lines.append(
            {
                "product": raw_id,
                "quantity_ordered": quantity,
                "unit_cost": unit_cost,
            }
        )
    if not lines:
        raise InputError("Add at least one item.")
    return lines


# ---------------------------------------------------------------------------
# Inventory
# ---------------------------------------------------------------------------
@permission_required("inventory.view")
def inventory_list(request):
    from modules.inventory.selectors import (
        stock_balances_for,
        stock_locations_for,
        valuation_summary,
    )

    workspace = request.workspace
    business = workspace.business
    query = (request.GET.get("q") or "").strip()
    location_id = (request.GET.get("location") or "").strip()
    low_only = request.GET.get("low") == "1"
    locations = list(stock_locations_for(business))
    selected_location = next((loc for loc in locations if str(loc.pk) == location_id), None)
    balances = stock_balances_for(
        business,
        location=selected_location,
        search=query or None,
        low_stock=low_only,
    )
    return render_screen(
        request,
        "web/inventory/stock.html",
        "Inventory",
        "inventory",
        subtitle="Stock on hand across locations.",
        breadcrumbs=[{"label": "Command Centre", "url": reverse("web:app")}, {"label": "Inventory"}],
        balances=balances,
        locations=locations,
        selected_location=selected_location,
        summary=valuation_summary(business),
        query=query,
        low_only=low_only,
    )


@permission_required("inventory.receive")
def inventory_receive(request):
    from modules.inventory.selectors import stock_locations_for
    from modules.inventory.services import record_receipt
    from modules.products.selectors import list_products

    business = request.workspace.business
    error = ""
    if request.method == "POST":
        try:
            from modules.products.selectors import get_product

            product = get_product(business.pk, text(request.POST, "product", required=True, label="a product"))
            if product is None:
                raise InputError("Choose a valid product.")
            location_id = text(request.POST, "location", required=True, label="a stock location")
            location = next(
                (loc for loc in stock_locations_for(business) if str(loc.pk) == location_id),
                None,
            )
            if location is None:
                raise InputError("Choose a valid stock location.")
            quantity = decimal_value(request.POST, "quantity", label="quantity", minimum=0, allow_zero=False)
            unit_cost = decimal_value(
                request.POST, "unit_cost", required=False, default=None, minimum=0, label="unit cost"
            )
            record_receipt(
                business=business,
                product=product,
                location=location,
                quantity=quantity,
                unit_cost=unit_cost,
                reason=text(request.POST, "reason", default="Stock receipt"),
                performed_by=request.user,
            )
            messages.success(request, f"Received {quantity} × {product.name} into {location.name}.")
            return redirect("web:inventory")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/inventory/receive.html",
        "Receive stock",
        "inventory",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Inventory", "url": reverse("web:inventory")},
            {"label": "Receive stock"},
        ],
        products=list_products(business.pk),
        locations=stock_locations_for(business),
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@permission_required("inventory.view")
def inventory_adjustments(request):
    from modules.inventory.selectors import stock_locations_for
    from modules.inventory.services import create_adjustment
    from modules.products.selectors import list_products

    business = request.workspace.business
    error = ""
    if request.method == "POST":
        try:
            location_id = text(request.POST, "location", required=True, label="a stock location")
            location = next(
                (loc for loc in stock_locations_for(business) if str(loc.pk) == location_id),
                None,
            )
            if location is None:
                raise InputError("Choose a valid stock location.")
            product_id = text(request.POST, "product", required=True, label="a product")
            counted = decimal_value(request.POST, "counted_quantity", label="counted quantity", minimum=0)
            adjustment = create_adjustment(
                business=business,
                stock_location=location,
                items=[{"product": product_id, "counted_quantity": counted}],
                reason=text(request.POST, "reason", default="Stock adjustment"),
                branch=location.branch,
                requested_by=request.user,
            )
            messages.success(request, f"Adjustment {adjustment.adjustment_number} was saved for approval.")
            return redirect("web:inventory_adjustments")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    from modules.inventory.selectors import adjustments_for

    return render_screen(
        request,
        "web/inventory/adjustments.html",
        "Stock adjustments",
        "inventory",
        subtitle="Record and approve stock corrections.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Inventory", "url": reverse("web:inventory")},
            {"label": "Stock adjustments"},
        ],
        adjustments=adjustments_for(business),
        products=list_products(business.pk),
        locations=stock_locations_for(business),
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@require_POST
@permission_required("inventory.adjust")
def inventory_adjustment_approve(request, pk):
    from modules.inventory.selectors import adjustments_for
    from modules.inventory.services import approve_adjustment

    business = request.workspace.business
    try:
        adjustment = next((a for a in adjustments_for(business) if str(a.pk) == str(pk)), None)
        if adjustment is None:
            raise InputError("The adjustment could not be found.")
        approve_adjustment(adjustment, actor=request.user)
        messages.success(request, f"Adjustment {adjustment.adjustment_number} was approved and applied.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:inventory_adjustments")


@permission_required("inventory.view")
def inventory_movements(request):
    from modules.inventory.selectors import movements_for, stock_locations_for

    business = request.workspace.business
    location_id = (request.GET.get("location") or "").strip()
    locations = list(stock_locations_for(business))
    selected_location = next((loc for loc in locations if str(loc.pk) == location_id), None)
    return render_screen(
        request,
        "web/inventory/movements.html",
        "Stock movements",
        "inventory",
        subtitle="Append-only history of stock receipts, sales and adjustments.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Inventory", "url": reverse("web:inventory")},
            {"label": "Stock movements"},
        ],
        movements=movements_for(business, location=selected_location),
        locations=locations,
        selected_location=selected_location,
    )


# ---------------------------------------------------------------------------
# Point of sale and sales
# ---------------------------------------------------------------------------
@permission_required("sales.view")
def pos(request):
    from modules.customers.selectors import list_customers
    from modules.products.selectors import list_products
    from modules.services_catalogue.selectors import list_services

    workspace = request.workspace
    business = workspace.business
    query = (request.GET.get("q") or "").strip()
    products = list_products(business.pk, search=query or None)
    services = list_services(business.pk, search=query or None)
    customers = list_customers(business.pk, search=(request.GET.get("customer") or "").strip() or None)
    return render_screen(
        request,
        "web/sales/pos.html",
        "Point of Sale",
        "pos",
        subtitle="Build a sale and take payment.",
        breadcrumbs=[{"label": "Command Centre", "url": reverse("web:app")}, {"label": "Point of Sale"}],
        products=products,
        services=services,
        customers=customers,
        query=query,
    )


@require_POST
@permission_required("sales.create")
def pos_checkout(request):
    from modules.customers.selectors import get_customer
    from modules.sales.services import cancel_sale, complete_sale, create_sale

    workspace = request.workspace
    business = workspace.business
    sale = None
    try:
        lines = _lines_from_post(request)
        customer_id = (request.POST.get("customer") or "").strip()
        customer = None
        if customer_id:
            customer = get_customer(business.pk, customer_id)
            if customer is None:
                raise InputError("Choose a valid customer.")
        sale = create_sale(
            business=business,
            branch=workspace.branch,
            cashier=request.user,
            lines=lines,
            customer=customer,
            notes=text(request.POST, "notes"),
        )
        method = (request.POST.get("payment_method") or "Cash").strip()
        if method not in {"Cash", "EFTPOS", "Bank Transfer", "Digital", "Customer account"}:
            raise InputError("Choose a valid payment method.")
        if method == "Customer account":
            if customer is None or not customer.credit_enabled:
                raise InputError("Choose a customer with a credit account for account sales.")
            payments = []
        else:
            if method == "Cash":
                received = decimal_value(
                    request.POST,
                    "amount_received",
                    required=False,
                    default=sale.grand_total,
                    minimum=0,
                    label="amount received",
                )
                payments = [{"payment_method": "Cash", "amount": received}]
            else:
                payments = [{"payment_method": method, "amount": sale.grand_total}]
        completed = complete_sale(sale, actor=request.user, payments=payments)
        change = Decimal("0.00")
        if payments and payments[0]["payment_method"] == "Cash":
            change = max(Decimal("0.00"), payments[0]["amount"] - completed.grand_total)
        message = f"Sale {completed.sale_number} completed and receipt issued."
        if change > 0:
            message += f" Change due: {workspace.currency} {change:,.2f}."
        messages.success(request, message)
        return redirect("web:sale_detail", pk=completed.pk)
    except Exception as exc:  # noqa: BLE001
        if sale is not None:
            try:
                cancel_sale(sale, actor=request.user, reason="Checkout not completed")
            except Exception:  # noqa: BLE001 - best-effort cleanup of the draft
                pass
        messages.error(request, error_message(exc))
        return redirect("web:pos")


@permission_required("sales.view")
def sale_list(request):
    from modules.sales.selectors import sales_for

    business = request.workspace.business
    query = (request.GET.get("q") or "").strip()
    status = (request.GET.get("status") or "").strip()
    return render_screen(
        request,
        "web/sales/list.html",
        "Sales",
        "pos",
        subtitle="Completed sales, payment status and receipts.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Point of Sale", "url": reverse("web:pos")},
            {"label": "Sales history"},
        ],
        sales=sales_for(business, status=status or None, search=query or None),
        query=query,
        status=status,
    )


@permission_required("sales.view")
def sale_detail(request, pk):
    from modules.payments.selectors import payments_for
    from modules.sales.selectors import get_sale, refunds_for

    business = request.workspace.business
    try:
        sale = get_sale(business, pk)
    except Exception:  # noqa: BLE001
        sale = None
    if sale is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Sale not found",
            "pos",
            http_status=404,
            back_url=reverse("web:sales"),
        )
    return render_screen(
        request,
        "web/sales/detail.html",
        sale.sale_number,
        "pos",
        subtitle="Sale receipt and payment details",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Point of Sale", "url": reverse("web:pos")},
            {"label": "Sales history", "url": reverse("web:sales")},
            {"label": sale.sale_number},
        ],
        sale=sale,
        items=sale.items.order_by("line_number"),
        payments=payments_for(business, sale=sale),
        refunds=refunds_for(business, sale=sale),
        receipt=getattr(sale, "receipt", None),
    )


@require_POST
@permission_required("sales.refund")
def sale_refund(request, pk):
    from modules.sales.selectors import get_sale
    from modules.sales.services import approve_refund, complete_refund, create_refund

    business = request.workspace.business
    try:
        sale = get_sale(business, pk)
        amount = decimal_value(request.POST, "amount", label="refund amount", minimum=0, allow_zero=False)
        refund = create_refund(
            sale,
            amount=amount,
            reason=text(request.POST, "reason", label="a refund reason", required=True),
            actor=request.user,
        )
        approve_refund(refund, actor=request.user, decision="Approved")
        complete_refund(refund, actor=request.user)
        messages.success(request, f"Refund {refund.refund_number} was completed.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:sale_detail", pk=pk)


# ---------------------------------------------------------------------------
# Orders
# ---------------------------------------------------------------------------
@permission_required("orders.view")
def order_list(request):
    from modules.orders.selectors import orders_for

    business = request.workspace.business
    query = (request.GET.get("q") or "").strip()
    status = (request.GET.get("status") or "").strip()
    return render_screen(
        request,
        "web/orders/list.html",
        "Orders",
        "orders",
        subtitle="Customer orders and their progress.",
        breadcrumbs=[{"label": "Command Centre", "url": reverse("web:app")}, {"label": "Orders"}],
        orders=orders_for(business, status=status or None, search=query or None),
        query=query,
        status=status,
    )


@permission_required("orders.create")
def order_new(request):
    from modules.customers.selectors import list_customers
    from modules.orders.services import create_order
    from modules.products.selectors import list_products
    from modules.services_catalogue.selectors import list_services

    workspace = request.workspace
    business = workspace.business
    error = ""
    if request.method == "POST":
        try:
            from modules.customers.selectors import get_customer

            customer = get_customer(
                business.pk, text(request.POST, "customer", required=True, label="a customer")
            )
            if customer is None:
                raise InputError("Choose a valid customer.")
            order_type = text(request.POST, "order_type", default="Retail")
            if order_type not in {"Retail", "Printing", "Wholesale", "Service", "Special Order"}:
                raise InputError("Choose a valid order type.")
            order = create_order(
                business=business,
                branch=workspace.branch,
                customer=customer,
                created_by=request.user,
                lines=_lines_from_post(request),
                order_type=order_type,
                required_date=optional_date(request.POST, "required_date", "required date"),
                notes=text(request.POST, "notes"),
            )
            messages.success(request, f"Order {order.order_number} was created.")
            return redirect("web:order_detail", pk=order.pk)
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/orders/form.html",
        "New order",
        "orders",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Orders", "url": reverse("web:orders")},
            {"label": "New order"},
        ],
        customers=list_customers(business.pk),
        products=list_products(business.pk),
        services=list_services(business.pk),
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@permission_required("orders.view")
def order_detail(request, pk):
    from modules.orders.selectors import get_order

    business = request.workspace.business
    order = get_order(business, pk)
    if order is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Order not found",
            "orders",
            http_status=404,
            back_url=reverse("web:orders"),
        )
    next_statuses = {
        "Draft": ["Confirmed"],
        "Confirmed": ["In Progress"],
        "In Progress": ["Ready"],
        "Ready": ["Fulfilled"],
    }.get(order.order_status, [])
    return render_screen(
        request,
        "web/orders/detail.html",
        order.order_number,
        "orders",
        subtitle=f"{order.get_order_type_display()} order for {order.customer.display_name}",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Orders", "url": reverse("web:orders")},
            {"label": order.order_number},
        ],
        order=order,
        items=order.items.order_by("line_number"),
        history=order.status_history.order_by("created_at"),
        next_statuses=next_statuses,
    )


@require_POST
@permission_required("orders.update")
def order_transition(request, pk):
    from modules.orders.selectors import get_order
    from modules.orders.services import cancel_order, complete_order, transition_order

    business = request.workspace.business
    try:
        order = get_order(business, pk)
        if order is None:
            raise InputError("The order could not be found.")
        action = text(request.POST, "action", required=True, label="an action")
        notes = text(request.POST, "notes")
        if action == "cancel":
            cancel_order(order, actor=request.user, reason=notes or "Cancelled")
            messages.success(request, f"Order {order.order_number} was cancelled.")
        elif action == "Fulfilled":
            fulfilment_type = text(request.POST, "fulfilment_type", default="Collection")
            complete_order(order, actor=request.user, fulfilment_type=fulfilment_type)
            messages.success(request, f"Order {order.order_number} was fulfilled.")
        else:
            transition_order(order, action, actor=request.user, notes=notes)
            messages.success(request, f"Order {order.order_number} is now {action}.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:order_detail", pk=pk)


# ---------------------------------------------------------------------------
# Printing jobs
# ---------------------------------------------------------------------------
@permission_required("printing.view")
def printing_list(request):
    from modules.printing.selectors import job_board_summary, jobs_for

    business = request.workspace.business
    query = (request.GET.get("q") or "").strip()
    status = (request.GET.get("status") or "").strip()
    return render_screen(
        request,
        "web/printing/list.html",
        "Printing Jobs",
        "printing",
        subtitle="Printing production board and job history.",
        breadcrumbs=[{"label": "Command Centre", "url": reverse("web:app")}, {"label": "Printing Jobs"}],
        jobs=jobs_for(business, status=status or None, search=query or None),
        board=job_board_summary(business),
        query=query,
        status=status,
    )


@permission_required("printing.create")
def printing_new(request):
    from modules.customers.selectors import list_customers
    from modules.printing.services import create_job

    workspace = request.workspace
    business = workspace.business
    error = ""
    if request.method == "POST":
        try:
            from modules.customers.selectors import get_customer

            customer_id = (request.POST.get("customer") or "").strip()
            customer = None
            if customer_id:
                customer = get_customer(business.pk, customer_id)
                if customer is None:
                    raise InputError("Choose a valid customer.")
            priority = text(request.POST, "priority", default="Normal")
            if priority not in {"Low", "Normal", "High", "Urgent"}:
                raise InputError("Choose a valid priority.")
            expected_date = optional_date(request.POST, "expected_completion_date", "expected completion date")
            expected_at = None
            if expected_date is not None:
                expected_at = timezone.make_aware(datetime.combine(expected_date, time(17, 0)))
            specification = {}
            for key in (
                "document_type",
                "paper_size",
                "paper_type",
                "colour_mode",
                "orientation",
                "finishing_type",
                "special_instructions",
            ):
                value = text(request.POST, key)
                if value:
                    specification[key] = value
            for key in ("page_count", "copies"):
                raw = (request.POST.get(key) or "").strip()
                if raw:
                    try:
                        number = int(raw)
                    except ValueError:
                        raise InputError("Enter page count and copies as whole numbers.") from None
                    if number < 1:
                        raise InputError("Page count and copies must be at least 1.")
                    specification[key] = number
            job = create_job(
                business=business,
                branch=workspace.branch,
                received_by=request.user,
                job_title=text(request.POST, "job_title", required=True, label="a job title"),
                job_description=text(request.POST, "job_description"),
                customer=customer,
                priority=priority,
                expected_completion_at=expected_at,
                specification=specification or None,
            )
            messages.success(request, f"Printing job {job.job_number} was created.")
            return redirect("web:printing_detail", pk=job.pk)
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/printing/form.html",
        "New printing job",
        "printing",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Printing Jobs", "url": reverse("web:printing")},
            {"label": "New job"},
        ],
        customers=list_customers(business.pk),
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


_NEXT_JOB_STATUS = {
    "Received": ["Quotation Pending", "Cancelled"],
    "Quotation Pending": ["Awaiting Customer Approval", "Cancelled"],
    "Awaiting Customer Approval": ["Confirmed", "Cancelled"],
    "Confirmed": ["Queued", "Cancelled"],
    "Queued": ["In Production", "Cancelled"],
    "In Production": ["Quality Check", "Cancelled"],
    "Quality Check": ["In Production", "Ready for Collection"],
    "Ready for Collection": ["Completed"],
}


@permission_required("printing.view")
def printing_detail(request, pk):
    from modules.printing.selectors import get_job, quotations_for, turnaround_summary

    business = request.workspace.business
    job = get_job(business, pk)
    if job is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Printing job not found",
            "printing",
            http_status=404,
            back_url=reverse("web:printing"),
        )
    return render_screen(
        request,
        "web/printing/detail.html",
        job.job_number,
        "printing",
        subtitle=job.job_title,
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Printing Jobs", "url": reverse("web:printing")},
            {"label": job.job_number},
        ],
        job=job,
        specification=getattr(job, "specification", None),
        quotations=quotations_for(business, job=job),
        quality_checks=job.quality_checks.order_by("-created_at") if hasattr(job, "quality_checks") else [],
        next_statuses=_NEXT_JOB_STATUS.get(job.job_status, []),
        turnaround=turnaround_summary(business),
    )


@require_POST
@permission_required("printing.assign")
def printing_transition(request, pk):
    from modules.printing.selectors import get_job
    from modules.printing.services import complete_job, transition_job

    business = request.workspace.business
    try:
        job = get_job(business, pk)
        if job is None:
            raise InputError("The printing job could not be found.")
        new_status = text(request.POST, "status", required=True, label="a status")
        notes = text(request.POST, "notes")
        if new_status == "Completed":
            complete_job(job, actor=request.user)
        else:
            transition_job(job, new_status, actor=request.user, notes=notes)
        messages.success(request, f"Job {job.job_number} is now {new_status}.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:printing_detail", pk=pk)


@require_POST
@permission_required("printing.create")
def printing_quotation(request, pk):
    from modules.printing.selectors import get_job
    from modules.printing.services import create_quotation

    business = request.workspace.business
    try:
        job = get_job(business, pk)
        if job is None:
            raise InputError("The printing job could not be found.")
        quotation = create_quotation(
            job,
            subtotal=decimal_value(request.POST, "subtotal", label="subtotal", minimum=0),
            discount=decimal_value(
                request.POST, "discount", required=False, default=Decimal("0"), minimum=0, label="discount"
            ),
            tax=decimal_value(
                request.POST, "tax", required=False, default=Decimal("0"), minimum=0, label="tax"
            ),
            actor=request.user,
            notes=text(request.POST, "notes"),
        )
        messages.success(request, f"Quotation {quotation.quotation_number} was prepared.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:printing_detail", pk=pk)


@require_POST
@permission_required("printing.approve")
def printing_quotation_decide(request, pk, quotation_pk):
    from modules.printing.selectors import quotations_for
    from modules.printing.services import approve_quotation

    business = request.workspace.business
    try:
        quotation = next((q for q in quotations_for(business) if str(q.pk) == str(quotation_pk)), None)
        if quotation is None:
            raise InputError("The quotation could not be found.")
        decision = text(request.POST, "decision", default="Approved")
        if decision not in {"Approved", "Rejected"}:
            raise InputError("Choose Approved or Rejected.")
        approve_quotation(quotation, actor=request.user, decision=decision, reason=text(request.POST, "reason"))
        messages.success(request, f"Quotation {quotation.quotation_number} was {decision.lower()}.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:printing_detail", pk=pk)


# ---------------------------------------------------------------------------
# Procurement
# ---------------------------------------------------------------------------
@permission_required("procurement.view")
def procurement_list(request):
    from modules.procurement.selectors import goods_receipts_for, purchase_orders_for

    business = request.workspace.business
    query = (request.GET.get("q") or "").strip()
    status = (request.GET.get("status") or "").strip()
    return render_screen(
        request,
        "web/procurement/list.html",
        "Procurement",
        "procurement",
        subtitle="Purchase orders and goods receiving.",
        breadcrumbs=[{"label": "Command Centre", "url": reverse("web:app")}, {"label": "Procurement"}],
        orders=purchase_orders_for(business, status=status or None, search=query or None),
        receipts=goods_receipts_for(business)[:10],
        query=query,
        status=status,
    )


@permission_required("procurement.create")
def procurement_new(request):
    from modules.procurement.services import create_purchase_order
    from modules.products.selectors import list_products
    from modules.suppliers.selectors import list_suppliers

    workspace = request.workspace
    business = workspace.business
    error = ""
    if request.method == "POST":
        try:
            from modules.suppliers.selectors import get_supplier

            supplier = get_supplier(
                business.pk, text(request.POST, "supplier", required=True, label="a supplier")
            )
            if supplier is None:
                raise InputError("Choose a valid supplier.")
            order = create_purchase_order(
                business=business,
                branch=workspace.branch,
                supplier=supplier,
                created_by=request.user,
                lines=_po_lines_from_post(request),
                expected_delivery_date=optional_date(
                    request.POST, "expected_delivery_date", "expected delivery date"
                ),
                notes=text(request.POST, "notes"),
            )
            messages.success(request, f"Purchase order {order.purchase_order_number} was created as a draft.")
            return redirect("web:procurement_detail", pk=order.pk)
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/procurement/form.html",
        "New purchase order",
        "procurement",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Procurement", "url": reverse("web:procurement")},
            {"label": "New purchase order"},
        ],
        suppliers=list_suppliers(business.pk),
        products=list_products(business.pk),
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@permission_required("procurement.view")
def procurement_detail(request, pk):
    from modules.procurement.selectors import get_purchase_order, goods_receipts_for

    business = request.workspace.business
    order = get_purchase_order(business, pk)
    if order is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Purchase order not found",
            "procurement",
            http_status=404,
            back_url=reverse("web:procurement"),
        )
    items = list(order.items.all())
    for item in items:
        item.remaining = max(Decimal("0"), item.quantity_ordered - item.quantity_received)
    return render_screen(
        request,
        "web/procurement/detail.html",
        order.purchase_order_number,
        "procurement",
        subtitle=f"Purchase order for {order.supplier.name}",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Procurement", "url": reverse("web:procurement")},
            {"label": order.purchase_order_number},
        ],
        order=order,
        items=items,
        receipts=goods_receipts_for(business, purchase_order=order),
        can_receive=order.status in {"Approved", "Partially Received"},
    )


@require_POST
@permission_required("procurement.update")
def procurement_transition(request, pk):
    from modules.procurement.selectors import get_purchase_order
    from modules.procurement.services import (
        approve_purchase_order,
        cancel_purchase_order,
        close_purchase_order,
        submit_purchase_order,
    )

    business = request.workspace.business
    try:
        order = get_purchase_order(business, pk)
        if order is None:
            raise InputError("The purchase order could not be found.")
        action = text(request.POST, "action", required=True, label="an action")
        if action == "submit":
            submit_purchase_order(order, actor=request.user)
            messages.success(request, f"{order.purchase_order_number} was submitted for approval.")
        elif action == "approve":
            approve_purchase_order(order, actor=request.user)
            messages.success(request, f"{order.purchase_order_number} was approved.")
        elif action == "close":
            close_purchase_order(order, actor=request.user)
            messages.success(request, f"{order.purchase_order_number} was closed.")
        elif action == "cancel":
            cancel_purchase_order(order, actor=request.user)
            messages.success(request, f"{order.purchase_order_number} was cancelled.")
        else:
            raise InputError("Choose a valid action.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:procurement_detail", pk=pk)


@require_POST
@permission_required("procurement.receive")
def procurement_receive(request, pk):
    from modules.procurement.selectors import get_purchase_order
    from modules.procurement.services import create_goods_receipt

    business = request.workspace.business
    try:
        order = get_purchase_order(business, pk)
        if order is None:
            raise InputError("The purchase order could not be found.")
        items = list(order.items.all())
        lines = []
        for item in items:
            raw = (request.POST.get(f"received_{item.pk}") or "").strip()
            if not raw:
                continue
            try:
                quantity = Decimal(raw)
            except (InvalidOperation, ValueError):
                raise InputError("Enter received quantities as numbers.") from None
            if quantity < 0:
                raise InputError("Received quantities cannot be negative.")
            if quantity > 0:
                lines.append({"purchase_order_item": item.pk, "quantity_received": quantity})
        if not lines:
            raise InputError("Enter a received quantity for at least one line.")
        receipt = create_goods_receipt(
            order,
            lines=lines,
            actor=request.user,
            notes=text(request.POST, "notes"),
        )
        messages.success(request, f"Goods receipt {receipt.receipt_number} was recorded.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:procurement_detail", pk=pk)


# ---------------------------------------------------------------------------
# Stocktakes
# ---------------------------------------------------------------------------
def _stocktake_for(business, pk):
    from django.http import Http404

    from modules.inventory.selectors import stocktakes_for

    stocktake = next((s for s in stocktakes_for(business) if str(s.pk) == str(pk)), None)
    if stocktake is None:
        raise Http404("Stocktake not found")
    return stocktake


@permission_required("inventory.view")
def inventory_stocktakes(request):
    from modules.inventory.selectors import stock_locations_for, stocktakes_for

    workspace = request.workspace
    business = workspace.business
    return render_screen(
        request,
        "web/inventory/stocktakes.html",
        "Stocktakes",
        "inventory",
        subtitle="Physical counts that reconcile stock on hand to what is on the shelf.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Inventory", "url": reverse("web:inventory")},
            {"label": "Stocktakes"},
        ],
        stocktakes=list(stocktakes_for(business)),
        locations=list(stock_locations_for(business)),
        can_stocktake=workspace.can("inventory.stocktake"),
    )


@require_POST
@permission_required("inventory.stocktake")
def inventory_stocktake_start(request):
    from modules.inventory.selectors import stock_locations_for
    from modules.inventory.services import start_stocktake

    business = request.workspace.business
    try:
        location_id = text(request.POST, "location", required=True, label="a stock location")
        location = next(
            (loc for loc in stock_locations_for(business) if str(loc.pk) == location_id),
            None,
        )
        if location is None:
            raise InputError("Choose a valid stock location.")
        stocktake = start_stocktake(business, location, actor=request.user)
        messages.success(request, f"Stocktake {stocktake.stocktake_number} was started.")
        return redirect("web:inventory_stocktake_detail", pk=stocktake.pk)
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
        return redirect("web:inventory_stocktakes")


@permission_required("inventory.view")
def inventory_stocktake_detail(request, pk):

    workspace = request.workspace
    business = workspace.business
    try:
        stocktake = _stocktake_for(business, pk)
    except Exception:  # noqa: BLE001
        return render_screen(
            request,
            "web/not_found.html",
            "Stocktake not found",
            "inventory",
            http_status=404,
            back_url=reverse("web:inventory_stocktakes"),
        )
    items = list(stocktake.items.select_related("product").order_by("product__name"))
    return render_screen(
        request,
        "web/inventory/stocktake_detail.html",
        stocktake.stocktake_number,
        "inventory",
        subtitle=f"Physical count at {stocktake.stock_location.name}.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Inventory", "url": reverse("web:inventory")},
            {"label": "Stocktakes", "url": reverse("web:inventory_stocktakes")},
            {"label": stocktake.stocktake_number},
        ],
        stocktake=stocktake,
        items=items,
        can_stocktake=workspace.can("inventory.stocktake"),
    )


@require_POST
@permission_required("inventory.stocktake")
def inventory_stocktake_complete(request, pk):
    from decimal import Decimal, InvalidOperation

    from modules.inventory.services import complete_stocktake

    business = request.workspace.business
    try:
        stocktake = _stocktake_for(business, pk)
        if stocktake.status != "in_progress":
            raise InputError("Only a stocktake in progress can be completed.")
        payload = []
        for item in stocktake.items.select_related("product"):
            raw = (request.POST.get(f"count_{item.pk}") or "").strip()
            if raw == "":
                raw = str(item.counted_quantity)
            try:
                counted = Decimal(raw)
            except (InvalidOperation, ValueError):
                raise InputError(f"Enter a counted quantity for {item.product.name}.") from None
            if counted < 0:
                raise InputError(f"Counted quantities cannot be negative ({item.product.name}).")
            payload.append({"product": item.product_id, "counted_quantity": counted})
        complete_stocktake(stocktake, actor=request.user, items=payload)
        messages.success(request, f"Stocktake {stocktake.stocktake_number} was completed and variances posted.")
        return redirect("web:inventory_stocktake_detail", pk=stocktake.pk)
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
        return redirect("web:inventory_stocktake_detail", pk=pk)


@require_POST
@permission_required("inventory.stocktake")
def inventory_stocktake_cancel(request, pk):
    from modules.inventory.services import cancel_stocktake

    business = request.workspace.business
    try:
        stocktake = _stocktake_for(business, pk)
        cancel_stocktake(stocktake, actor=request.user)
        messages.success(request, f"Stocktake {stocktake.stocktake_number} was cancelled.")
        return redirect("web:inventory_stocktake_detail", pk=stocktake.pk)
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
        return redirect("web:inventory_stocktake_detail", pk=pk)
