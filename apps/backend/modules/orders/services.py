"""Orders domain services: lifecycle, lines, history and fulfilment."""

from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from doku_platform.api.exceptions import ConflictingState, DokuAPIError, ErrorCode
from doku_platform.core.money import money, quantity
from doku_platform.database.sequences import next_reference
from doku_platform.events.services import emit
from doku_platform.workflow import ensure_transition
from modules.customers.models import Customer
from modules.orders.models import (
    FulfilmentRecord,
    FulfilmentStatus,
    Order,
    OrderItem,
    OrderStatus,
    OrderStatusHistory,
    OrderType,
)

ZERO = Decimal("0.00")


def _business(business):
    from modules.organisation.models import Business

    if isinstance(business, Business):
        return business
    return Business.objects.get(pk=business)


def _resolve_branch(business, branch):
    from modules.organisation.models import Branch

    if isinstance(branch, Branch):
        return branch
    return Branch.objects.get(pk=branch, business=business)


def _resolve_customer(business, customer):
    if isinstance(customer, Customer):
        return customer
    return Customer.objects.get(pk=customer, business=business)


def _normalise_lines(business, lines) -> list[dict]:
    from modules.products.models import Product, Service

    if not lines:
        raise DokuAPIError(
            "An order requires at least one line.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    normalised: list[dict] = []
    for index, raw in enumerate(lines, start=1):
        product = raw.get("product")
        service = raw.get("service")
        if bool(product) == bool(service):
            raise DokuAPIError(
                "Each order line must reference a product or a service, not both.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"line": index},
            )
        qty = quantity(raw.get("quantity"))
        if qty <= 0:
            raise DokuAPIError(
                "Order line quantity must be greater than zero.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"line": index},
            )
        unit_price = raw.get("unit_price")
        if product is not None and not isinstance(product, Product):
            product = Product.objects.get(pk=product, business=business)
        if service is not None and not isinstance(service, Service):
            service = Service.objects.get(pk=service, business=business)
        if unit_price in (None, ""):
            if product:
                unit_price = product.selling_price
            else:
                unit_price = service.standard_price
        unit_price = money(unit_price)
        discount_amount = money(raw.get("discount_amount") or ZERO)
        tax_amount = money(raw.get("tax_amount") or ZERO)
        line_total = money(qty * unit_price - discount_amount + tax_amount)
        if product:
            description = raw.get("description") or product.name
        else:
            description = raw.get("description") or service.name
        normalised.append(
            {
                "product": product,
                "service": service,
                "description_snapshot": description,
                "quantity": qty,
                "unit_price": unit_price,
                "discount_amount": discount_amount,
                "tax_amount": tax_amount,
                "line_total": line_total,
                "line_number": index,
            }
        )
    return normalised


def _recalculate(order: Order) -> None:
    subtotal = sum((line.quantity * line.unit_price for line in order.items.all()), ZERO)
    discount_total = sum((line.discount_amount for line in order.items.all()), ZERO)
    tax_total = sum((line.tax_amount for line in order.items.all()), ZERO)
    order.subtotal = money(subtotal)
    order.discount_total = money(discount_total)
    order.tax_total = money(tax_total)
    order.grand_total = money(subtotal - discount_total + tax_total)


@transaction.atomic
def create_order(
    *,
    business,
    branch,
    customer,
    created_by,
    lines,
    order_type=OrderType.RETAIL,
    order_date=None,
    required_date=None,
    notes="",
) -> Order:
    business_instance = _business(business)
    branch_instance = _resolve_branch(business_instance, branch)
    customer_instance = _resolve_customer(business_instance, customer)
    normalised = _normalise_lines(business_instance, lines)
    order = Order.objects.create(
        business=business_instance,
        branch=branch_instance,
        order_number=next_reference(business_instance, "order", "ORD"),
        customer=customer_instance,
        order_type=order_type,
        order_status=OrderStatus.DRAFT,
        order_date=order_date or timezone.localdate(),
        required_date=required_date,
        currency_code=business_instance.default_currency,
        created_by=created_by,
        notes=notes or "",
    )
    OrderItem.objects.bulk_create([OrderItem(order=order, **line) for line in normalised])
    _recalculate(order)
    order.save(update_fields=["subtotal", "discount_total", "tax_total", "grand_total",
                              "updated_at"])
    OrderStatusHistory.objects.create(
        order=order, previous_status="",
        new_status=OrderStatus.DRAFT, changed_by=created_by, notes="Order created",
    )
    emit(
        "order.created",
        "order",
        order.pk,
        {"order_number": order.order_number, "grand_total": str(order.grand_total)},
        business=business_instance,
    )
    return order


def _editable_or_raise(order: Order) -> None:
    if order.order_status != OrderStatus.DRAFT:
        raise ConflictingState(
            "Only draft orders can be edited.",
            code=ErrorCode.INVALID_ORDER_STATUS,
            details={"order_number": order.order_number, "order_status": order.order_status},
        )


@transaction.atomic
def replace_order_lines(order: Order, lines) -> Order:
    _editable_or_raise(order)
    normalised = _normalise_lines(order.business, lines)
    order.items.all().delete()
    OrderItem.objects.bulk_create([OrderItem(order=order, **line) for line in normalised])
    _recalculate(order)
    order.save(update_fields=["subtotal", "discount_total", "tax_total", "grand_total",
                              "updated_at"])
    return order


@transaction.atomic
def add_order_item(order: Order, *, product=None, service=None, quantity_qty=None, **line) -> OrderItem:
    _editable_or_raise(order)
    payload = dict(line)
    payload["product"] = product
    payload["service"] = service
    payload["quantity"] = quantity_qty or payload.get("quantity")
    normalised = _normalise_lines(order.business, [payload])[0]
    last = order.items.order_by("-line_number").values_list("line_number", flat=True).first()
    normalised["line_number"] = (last or 0) + 1
    item = OrderItem.objects.create(order=order, **normalised)
    _recalculate(order)
    order.save(update_fields=["subtotal", "discount_total", "tax_total", "grand_total",
                              "updated_at"])
    return item


@transaction.atomic
def remove_order_item(order: Order, item_id) -> None:
    _editable_or_raise(order)
    item = order.items.filter(pk=item_id).first()
    if item is None:
        raise DokuAPIError(
            "That order line does not exist.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
        )
    item.delete()
    _recalculate(order)
    order.save(update_fields=["subtotal", "discount_total", "tax_total", "grand_total",
                              "updated_at"])


@transaction.atomic
def update_order(order: Order, *, required_date=None, notes=None, order_type=None) -> Order:
    if required_date is not None:
        order.required_date = required_date
    if notes is not None:
        order.notes = notes
    if order_type is not None:
        order.order_type = order_type
    order.save(update_fields=["required_date", "notes", "order_type", "updated_at"])
    return order


@transaction.atomic
def transition_order(order: Order, new_status: str, *, actor, notes: str = "") -> Order:
    allowed = OrderStatus.transitions()
    ensure_transition(order.order_status, new_status, allowed)
    previous = order.order_status
    order.order_status = new_status
    order.save(update_fields=["order_status", "updated_at"])
    OrderStatusHistory.objects.create(
        order=order, previous_status=previous,
        new_status=new_status, changed_by=actor, notes=notes or "",
    )
    if new_status == OrderStatus.CONFIRMED:
        emit(
            "order.confirmed",
            "order",
            order.pk,
            {"order_number": order.order_number},
            business=order.business,
        )
    return order


@transaction.atomic
def record_fulfilment(order: Order, *, fulfilment_type: str = "Collection", actor,
                      notes: str = "") -> FulfilmentRecord:
    if order.order_status not in {OrderStatus.READY, OrderStatus.IN_PROGRESS}:
        raise ConflictingState(
            "Fulfilment can only be recorded once the order is in progress or ready.",
            code=ErrorCode.INVALID_ORDER_STATUS,
            details={"order_status": order.order_status},
        )
    record = FulfilmentRecord.objects.create(
        order=order, fulfilment_type=fulfilment_type,
        status=FulfilmentStatus.PENDING, notes=notes or "",
    )
    return record


@transaction.atomic
def complete_order(order: Order, *, actor, fulfilment_type: str = "Collection") -> Order:
    """Mark the pending fulfilment complete and fulfil the order."""
    ensure_transition(order.order_status, OrderStatus.FULFILLED, OrderStatus.transitions())
    record = order.fulfilments.filter(status=FulfilmentStatus.PENDING).order_by("created_at").first()
    if record is not None:
        record.status = FulfilmentStatus.COMPLETED
        record.completed_by = actor
        record.completed_at = timezone.now()
        record.save(update_fields=["status", "completed_by", "completed_at", "updated_at"])
    else:
        FulfilmentRecord.objects.create(
            order=order, fulfilment_type=fulfilment_type,
            status=FulfilmentStatus.COMPLETED, completed_by=actor,
            completed_at=timezone.now(),
        )
    previous = order.order_status
    order.order_status = OrderStatus.FULFILLED
    order.save(update_fields=["order_status", "updated_at"])
    OrderStatusHistory.objects.create(
        order=order, previous_status=previous,
        new_status=OrderStatus.FULFILLED, changed_by=actor, notes="Order fulfilled",
    )
    emit(
        "order.completed",
        "order",
        order.pk,
        {"order_number": order.order_number},
        business=order.business,
    )
    return order


@transaction.atomic
def cancel_order(order: Order, *, actor, reason: str = "") -> Order:
    return transition_order(order, OrderStatus.CANCELLED, actor=actor,
                            notes=reason or "Cancelled")
