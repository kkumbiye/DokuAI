"""Procurement domain services: requests, purchase orders, goods receipts, payables."""

from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from doku_platform.api.exceptions import ConflictingState, DokuAPIError, ErrorCode
from doku_platform.core.money import money, quantity
from doku_platform.database.sequences import next_reference
from doku_platform.events.services import emit
from doku_platform.workflow import ensure_transition
from modules.procurement.models import (
    GoodsReceipt,
    GoodsReceiptItem,
    PurchaseOrder,
    PurchaseOrderItem,
    PurchaseOrderStatus,
    PurchaseRequest,
    ReceiptStatus,
    RequestStatus,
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


# --- Purchase requests -------------------------------------------------------


@transaction.atomic
def create_purchase_request(*, business, branch, requested_by, reason: str = "") -> PurchaseRequest:
    business_instance = _business(business)
    branch_instance = _resolve_branch(business_instance, branch)
    return PurchaseRequest.objects.create(
        business=business_instance,
        branch=branch_instance,
        request_number=next_reference(business_instance, "purchase_request", "PR"),
        requested_by=requested_by,
        reason=reason or "",
        request_status=RequestStatus.DRAFT,
    )


@transaction.atomic
def submit_purchase_request(request: PurchaseRequest, *, actor) -> PurchaseRequest:
    ensure_transition(
        request.request_status,
        RequestStatus.SUBMITTED,
        {
            RequestStatus.DRAFT: {RequestStatus.SUBMITTED, RequestStatus.CANCELLED},
            RequestStatus.SUBMITTED: {RequestStatus.APPROVED, RequestStatus.REJECTED,
                                      RequestStatus.CANCELLED},
            RequestStatus.APPROVED: {RequestStatus.CONVERTED},
            RequestStatus.REJECTED: set(),
            RequestStatus.CONVERTED: set(),
            RequestStatus.CANCELLED: set(),
        },
    )
    request.request_status = RequestStatus.SUBMITTED
    request.save(update_fields=["request_status", "updated_at"])
    return request


@transaction.atomic
def decide_purchase_request(request: PurchaseRequest, *, decision: str, actor) -> PurchaseRequest:
    ensure_transition(
        request.request_status,
        decision,
        {
            RequestStatus.DRAFT: {RequestStatus.SUBMITTED, RequestStatus.CANCELLED},
            RequestStatus.SUBMITTED: {RequestStatus.APPROVED, RequestStatus.REJECTED,
                                      RequestStatus.CANCELLED},
            RequestStatus.APPROVED: {RequestStatus.CONVERTED},
            RequestStatus.REJECTED: set(),
            RequestStatus.CONVERTED: set(),
            RequestStatus.CANCELLED: set(),
        },
    )
    request.request_status = decision
    request.save(update_fields=["request_status", "updated_at"])
    return request


# --- Purchase orders ---------------------------------------------------------


def _normalise_po_lines(business, lines) -> list[dict]:
    from modules.products.models import Product

    if not lines:
        raise DokuAPIError(
            "A purchase order requires at least one line.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    normalised: list[dict] = []
    for raw in lines:
        product = raw.get("product")
        if product is None:
            raise DokuAPIError(
                "Each purchase order line must reference a product.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
            )
        product_instance = Product.objects.get(pk=product, business=business)
        qty = quantity(raw.get("quantity_ordered"))
        if qty <= 0:
            raise DokuAPIError(
                "Purchase order quantities must be greater than zero.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
            )
        unit_cost = money(raw.get("unit_cost") or product_instance.purchase_cost)
        normalised.append(
            {
                "product": product_instance,
                "description_snapshot": raw.get("description")
                or product_instance.name,
                "quantity_ordered": qty,
                "unit_cost": unit_cost,
                "line_total": money(qty * unit_cost),
            }
        )
    return normalised


def _recalculate_po(order: PurchaseOrder) -> None:
    subtotal = sum((line.line_total for line in order.items.all()), ZERO)
    order.subtotal = money(subtotal)
    order.tax_total = money(order.tax_total or ZERO)
    order.grand_total = money(subtotal + order.tax_total)


@transaction.atomic
def create_purchase_order(
    *,
    business,
    branch,
    supplier,
    created_by,
    lines,
    order_date=None,
    expected_delivery_date=None,
    tax_total=ZERO,
    notes: str = "",
) -> PurchaseOrder:
    from modules.suppliers.models import Supplier

    business_instance = _business(business)
    branch_instance = _resolve_branch(business_instance, branch)
    supplier_instance = (
        supplier
        if isinstance(supplier, Supplier)
        else Supplier.objects.get(pk=supplier, business=business_instance)
    )
    normalised = _normalise_po_lines(business_instance, lines)
    order = PurchaseOrder.objects.create(
        business=business_instance,
        branch=branch_instance,
        supplier=supplier_instance,
        purchase_order_number=next_reference(business_instance, "purchase_order", "PO"),
        order_date=order_date or timezone.localdate(),
        expected_delivery_date=expected_delivery_date,
        status=PurchaseOrderStatus.DRAFT,
        tax_total=money(tax_total),
        currency_code=business_instance.default_currency,
        created_by=created_by,
        notes=notes or "",
    )
    PurchaseOrderItem.objects.bulk_create(
        [PurchaseOrderItem(purchase_order=order, **line) for line in normalised]
    )
    _recalculate_po(order)
    order.save(update_fields=["subtotal", "tax_total", "grand_total", "updated_at"])
    return order


@transaction.atomic
def update_draft_purchase_order(order: PurchaseOrder, *, expected_delivery_date=None,
                                notes=None, tax_total=None) -> PurchaseOrder:
    if order.status != PurchaseOrderStatus.DRAFT:
        raise ConflictingState(
            "Only draft purchase orders can be edited.",
            details={"status": order.status},
        )
    if expected_delivery_date is not None:
        order.expected_delivery_date = expected_delivery_date
    if notes is not None:
        order.notes = notes
    if tax_total is not None:
        order.tax_total = money(tax_total)
        _recalculate_po(order)
    order.save(update_fields=["expected_delivery_date", "notes", "tax_total", "subtotal",
                              "grand_total", "updated_at"])
    return order


@transaction.atomic
def submit_purchase_order(order: PurchaseOrder, *, actor) -> PurchaseOrder:
    ensure_transition(
        order.status, PurchaseOrderStatus.SUBMITTED, PurchaseOrderStatus.transitions()
    )
    order.status = PurchaseOrderStatus.SUBMITTED
    order.save(update_fields=["status", "updated_at"])
    return order


@transaction.atomic
def approve_purchase_order(order: PurchaseOrder, *, actor) -> PurchaseOrder:
    ensure_transition(
        order.status, PurchaseOrderStatus.APPROVED, PurchaseOrderStatus.transitions()
    )
    order.status = PurchaseOrderStatus.APPROVED
    order.approved_by = actor
    order.save(update_fields=["status", "approved_by", "updated_at"])
    from modules.audit.services import record_event

    record_event(
        business=order.business,
        action_code="procurement.approve_purchase_order",
        entity_type="purchase_order",
        entity_id=order.pk,
        actor=actor,
        metadata={"purchase_order_number": order.purchase_order_number,
                  "grand_total": str(order.grand_total)},
    )
    return order


@transaction.atomic
def close_purchase_order(order: PurchaseOrder, *, actor) -> PurchaseOrder:
    ensure_transition(
        order.status, PurchaseOrderStatus.CLOSED, PurchaseOrderStatus.transitions()
    )
    order.status = PurchaseOrderStatus.CLOSED
    order.save(update_fields=["status", "updated_at"])
    return order


@transaction.atomic
def cancel_purchase_order(order: PurchaseOrder, *, actor) -> PurchaseOrder:
    ensure_transition(
        order.status, PurchaseOrderStatus.CANCELLED, PurchaseOrderStatus.transitions()
    )
    order.status = PurchaseOrderStatus.CANCELLED
    order.save(update_fields=["status", "updated_at"])
    return order


# --- Goods receipts ----------------------------------------------------------


@transaction.atomic
def create_goods_receipt(
    order: PurchaseOrder,
    *,
    lines,
    actor,
    notes: str = "",
) -> GoodsReceipt:
    """Receive stock against a purchase order.

    Each line references a purchase order item and carries received/accepted/
    rejected quantities. Accepted quantities create inventory stock movements
    and the purchase order status advances automatically. A payable is created
    for the received value.
    """
    allowed = PurchaseOrderStatus.transitions().get(order.status, set())
    if not (
        PurchaseOrderStatus.PARTIALLY_RECEIVED in allowed
        or PurchaseOrderStatus.FULLY_RECEIVED in allowed
    ):
        raise ConflictingState(
            "Goods can only be received against an approved purchase order.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"current_status": order.status},
        )
    from modules.finance.models import Payable
    from modules.inventory.selectors import stock_locations_for
    from modules.inventory.services import record_movement

    if not lines:
        raise DokuAPIError(
            "A goods receipt requires at least one line.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    location = stock_locations_for(order.business, branch=order.branch_id).first()
    if location is None:
        raise DokuAPIError(
            "No stock location is configured for the order's branch.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"branch_id": str(order.branch_id)},
        )
    receipt = GoodsReceipt.objects.create(
        business=order.business,
        purchase_order=order,
        receipt_number=next_reference(order.business, "goods_receipt", "GRN"),
        received_by=actor,
        received_at=timezone.now(),
        status=ReceiptStatus.EXPECTED,
        notes=notes or "",
    )
    fully_received = True
    for raw in lines:
        po_item = order.items.filter(pk=raw.get("purchase_order_item")).first()
        if po_item is None:
            raise DokuAPIError(
                "That purchase order line does not exist.",
                code=ErrorCode.NOT_FOUND,
                status_code=404,
                details={"purchase_order_item": str(raw.get("purchase_order_item"))},
            )
        received = quantity(raw.get("quantity_received"))
        accepted = quantity(raw.get("quantity_accepted", received))
        rejected = quantity(raw.get("quantity_rejected", received - accepted))
        if received <= 0 or accepted < 0 or rejected < 0 or accepted + rejected != received:
            raise DokuAPIError(
                "Received quantities must be positive and accepted plus rejected must "
                "equal received.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"purchase_order_item": str(po_item.pk)},
            )
        outstanding = po_item.quantity_ordered - po_item.quantity_received
        if received > outstanding:
            raise DokuAPIError(
                "The received quantity exceeds the outstanding ordered quantity.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={
                    "purchase_order_item": str(po_item.pk),
                    "outstanding": str(outstanding),
                    "received": str(received),
                },
            )
        GoodsReceiptItem.objects.create(
            goods_receipt=receipt,
            purchase_order_item=po_item,
            quantity_received=received,
            quantity_accepted=accepted,
            quantity_rejected=rejected,
            notes=raw.get("notes", ""),
        )
        if accepted > 0 and po_item.product is not None:
            record_movement(
                business=order.business,
                product=po_item.product,
                location=location,
                movement_type="receipt",
                quantity=accepted,
                unit_cost=po_item.unit_cost,
                source_type="goods_receipt",
                source_id=receipt.pk,
                reason=f"GRN {receipt.receipt_number}",
                performed_by=actor,
            )
        po_item.quantity_received += received
        po_item.save(update_fields=["quantity_received", "updated_at"])
        if po_item.quantity_received < po_item.quantity_ordered:
            fully_received = False

    order.status = (
        PurchaseOrderStatus.FULLY_RECEIVED
        if fully_received
        else PurchaseOrderStatus.PARTIALLY_RECEIVED
    )
    order.save(update_fields=["status", "updated_at"])
    receipt.status = (
        ReceiptStatus.FULLY_RECEIVED if fully_received else ReceiptStatus.PARTIALLY_RECEIVED
    )
    receipt.save(update_fields=["status", "updated_at"])

    received_value = sum(
        (
            item.quantity_accepted * item.purchase_order_item.unit_cost
            for item in receipt.items.select_related("purchase_order_item")
        ),
        ZERO,
    )
    if received_value > 0:
        Payable.objects.create(
            business=order.business,
            supplier=order.supplier,
            source_type="goods_receipt",
            source_id=receipt.pk,
            original_amount=money(received_value),
            outstanding_amount=money(received_value),
            currency_code=order.currency_code,
            status="Open",
        )
    emit(
        "purchase_order.received",
        "purchase_order",
        order.pk,
        {"purchase_order_number": order.purchase_order_number,
         "receipt_number": receipt.receipt_number, "status": order.status},
        business=order.business,
    )
    return receipt
