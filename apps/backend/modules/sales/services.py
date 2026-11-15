"""Sales domain services. All writes and calculations live here; views stay thin."""

from decimal import ROUND_HALF_UP, Decimal

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from doku_platform.api.exceptions import ConflictingState, DokuAPIError, ErrorCode
from doku_platform.core.money import money, quantity
from doku_platform.database.sequences import next_reference
from doku_platform.events.services import emit
from doku_platform.workflow import ensure_transition
from modules.customers.models import Customer
from modules.sales.models import (
    Receipt,
    Refund,
    RefundStatus,
    Sale,
    SaleItem,
    SalePaymentStatus,
    SaleStatus,
)

ZERO = Decimal("0.00")

#: Allowed sale status transitions.
TRANSITIONS: dict[str, set[str]] = {
    SaleStatus.DRAFT: {SaleStatus.PENDING_PAYMENT, SaleStatus.COMPLETED, SaleStatus.CANCELLED},
    SaleStatus.PENDING_PAYMENT: {SaleStatus.COMPLETED, SaleStatus.CANCELLED},
    SaleStatus.COMPLETED: {SaleStatus.PARTIALLY_REFUNDED, SaleStatus.REFUNDED},
    SaleStatus.PARTIALLY_REFUNDED: {SaleStatus.REFUNDED},
    SaleStatus.REFUNDED: set(),
    SaleStatus.CANCELLED: set(),
}


def _business(business) -> object:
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
    if customer in (None, ""):
        return None
    if isinstance(customer, Customer):
        return customer
    return Customer.objects.get(pk=customer, business=business)


def _normalise_lines(business, lines) -> list[dict]:
    """Validate and price sale lines. Totals are always computed server-side."""
    from modules.products.models import Product, Service

    if not lines:
        raise DokuAPIError(
            "A sale requires at least one line.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    normalised: list[dict] = []
    for index, raw in enumerate(lines, start=1):
        product = raw.get("product")
        service = raw.get("service")
        if bool(product) == bool(service):
            raise DokuAPIError(
                "Each sale line must reference a product or a service, not both.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"line": index},
            )
        qty = quantity(raw.get("quantity"))
        if qty <= 0:
            raise DokuAPIError(
                "Sale line quantity must be greater than zero.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"line": index},
            )
        product_instance = None
        service_instance = None
        if product:
            product_instance = Product.objects.get(pk=product, business=business)
        else:
            service_instance = Service.objects.get(pk=service, business=business)
        unit_price = raw.get("unit_price")
        if unit_price is None or unit_price == "":
            unit_price = (
                product_instance.selling_price
                if product_instance
                else service_instance.standard_price
            )
        unit_price = money(unit_price)
        discount_amount = money(raw.get("discount_amount") or ZERO)
        tax_amount = money(raw.get("tax_amount") or ZERO)
        if discount_amount < 0 or tax_amount < 0:
            raise DokuAPIError(
                "Sale line discounts and tax cannot be negative.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"line": index},
            )
        if discount_amount > qty * unit_price:
            raise DokuAPIError(
                "The line discount exceeds the line value.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
                details={"line": index},
            )
        if product_instance:
            description = raw.get("description") or product_instance.name
        else:
            description = raw.get("description") or service_instance.name
        line_total = money(qty * unit_price - discount_amount + tax_amount)
        normalised.append(
            {
                "product": product_instance,
                "service": service_instance,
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


def _totals(lines: list[dict], discount_total: Decimal) -> dict[str, Decimal]:
    subtotal = sum((line["quantity"] * line["unit_price"] for line in lines), ZERO)
    discount_lines = sum((line["discount_amount"] for line in lines), ZERO)
    discount_total = money(discount_total) + discount_lines
    tax_total = sum((line["tax_amount"] for line in lines), ZERO)
    return {
        "subtotal": money(subtotal),
        "discount_total": money(discount_total),
        "tax_total": money(tax_total),
        "grand_total": money(subtotal - discount_total + tax_total),
    }


@transaction.atomic
def create_sale(
    *,
    business,
    branch,
    cashier,
    lines,
    customer=None,
    sale_date=None,
    discount_total=ZERO,
    currency_code=None,
    notes="",
) -> Sale:
    """Create a Draft sale with priced lines."""
    business_instance = _business(business)
    branch_instance = _resolve_branch(business_instance, branch)
    customer_instance = _resolve_customer(business_instance, customer)
    normalised = _normalise_lines(business_instance, lines)
    totals = _totals(normalised, discount_total)
    sale = Sale.objects.create(
        business=business_instance,
        branch=branch_instance,
        sale_number=next_reference(business_instance, "sale", "SALE"),
        customer=customer_instance,
        cashier=cashier,
        sale_date=sale_date or timezone.localdate(),
        currency_code=currency_code or business_instance.default_currency,
        notes=notes or "",
        sale_status=SaleStatus.DRAFT,
        payment_status=SalePaymentStatus.UNPAID,
        **totals,
    )
    SaleItem.objects.bulk_create(
        [SaleItem(sale=sale, **line) for line in normalised]
    )
    emit(
        "sale.created",
        "sale",
        sale.pk,
        {"sale_number": sale.sale_number, "grand_total": str(sale.grand_total)},
        business=business_instance,
    )
    return sale


def _editable_or_raise(sale: Sale) -> None:
    if sale.sale_status != SaleStatus.DRAFT:
        raise ConflictingState(
            "Only draft sales can be edited.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"sale_number": sale.sale_number, "sale_status": sale.sale_status},
        )


@transaction.atomic
def replace_sale_lines(sale: Sale, lines) -> Sale:
    """Replace all lines of a draft sale and recompute totals."""
    _editable_or_raise(sale)
    normalised = _normalise_lines(sale.business, lines)
    sale.items.all().delete()
    SaleItem.objects.bulk_create([SaleItem(sale=sale, **line) for line in normalised])
    totals = _totals(normalised, sale.discount_total)
    for field, value in totals.items():
        setattr(sale, field, value)
    sale.save(update_fields=list(totals) + ["updated_at"])
    return sale


@transaction.atomic
def update_draft_sale(sale: Sale, *, customer=None, discount_total=None, notes=None,
                      sale_date=None) -> Sale:
    """Update draft header fields only."""
    _editable_or_raise(sale)
    if customer is not None:
        sale.customer = _resolve_customer(sale.business, customer)
    if discount_total is not None:
        sale.discount_total = money(discount_total)
    if notes is not None:
        sale.notes = notes
    if sale_date is not None:
        sale.sale_date = sale_date
    if sale.discount_total > sale.subtotal:
        raise DokuAPIError(
            "The sale discount exceeds its subtotal.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    sale.save(update_fields=["customer", "discount_total", "notes", "sale_date", "updated_at"])
    return sale


def _primary_location(business, branch):
    from modules.inventory.models import StockLocation

    location = StockLocation.objects.filter(business=business, branch=branch).first()
    if location is None:
        raise DokuAPIError(
            "No stock location is configured for this branch.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"branch_id": str(branch.pk)},
        )
    return location


@transaction.atomic
def complete_sale(sale: Sale, *, actor, payments=None) -> Sale:
    """Complete a sale: take payment, move stock, post the journal, issue a receipt."""
    ensure_transition(sale.sale_status, SaleStatus.COMPLETED, TRANSITIONS)
    grand_total = sale.grand_total
    if grand_total <= 0:
        raise DokuAPIError(
            "A sale with no value cannot be completed.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )

    from modules.payments.services import record_payment

    change_due = ZERO
    applied_total = ZERO
    if payments:
        received = sum((money(p["amount"]) for p in payments), ZERO)
        if received < grand_total:
            remainder = money(grand_total - received)
            customer = sale.customer
            if customer is None or not customer.credit_enabled:
                raise DokuAPIError(
                    "The payments provided do not cover the sale total.",
                    code=ErrorCode.VALIDATION_ERROR,
                    status_code=400,
                    details={"received": str(received), "grand_total": str(grand_total)},
                )
            _charge_customer_account(sale, remainder, actor)
            applied_total = grand_total
        elif received > grand_total:
            over = money(received - grand_total)
            if len(payments) != 1 or payments[0].get("payment_method") != "Cash":
                raise DokuAPIError(
                    "Multiple payments must add up to the sale total exactly.",
                    code=ErrorCode.VALIDATION_ERROR,
                    status_code=400,
                    details={"received": str(received), "grand_total": str(grand_total)},
                )
            change_due = over
            applied_total = grand_total
        else:
            applied_total = grand_total
        for entry in payments:
            amount = money(entry["amount"])
            if applied_total == grand_total and received > grand_total and amount > grand_total:
                amount = grand_total
            record_payment(
                business=sale.business,
                sale=sale,
                payment_method=entry.get("payment_method", "Cash"),
                amount=amount,
                received_by=actor,
                external_reference=entry.get("external_reference", ""),
            )
    elif sale.customer is not None and sale.customer.credit_enabled:
        _charge_customer_account(sale, grand_total, actor)
        applied_total = grand_total
    else:
        raise DokuAPIError(
            "A payment is required to complete this sale.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )

    _move_stock_for_sale(sale, actor)
    sale.refresh_from_db()
    sale.recompute_payment_status()
    sale.sale_status = SaleStatus.COMPLETED
    sale.save(update_fields=["payment_status", "sale_status", "updated_at"])

    from modules.finance.services import post_sale

    post_sale(business=sale.business, sale=sale, actor=actor)

    receipt_number = next_reference(sale.business, "receipt", "RCPT")
    Receipt.objects.create(
        sale=sale,
        receipt_number=receipt_number,
        issued_at=timezone.now(),
        issued_by=actor,
        document_reference=f"change:{change_due}" if change_due > 0 else "",
    )
    sale.refresh_from_db()
    emit(
        "sale.completed",
        "sale",
        sale.pk,
        {
            "sale_number": sale.sale_number,
            "grand_total": str(sale.grand_total),
            "receipt_number": receipt_number,
            "change_due": str(change_due),
        },
        business=sale.business,
    )
    from modules.audit.services import record_event

    record_event(
        business=sale.business,
        action_code="sales.complete",
        entity_type="sale",
        entity_id=sale.pk,
        actor=actor,
        metadata={"sale_number": sale.sale_number},
    )
    return sale


def _charge_customer_account(sale: Sale, amount: Decimal, actor) -> None:
    from modules.customers.services import apply_account_transaction

    apply_account_transaction(
        business=sale.business,
        customer=sale.customer,
        transaction_type="charge",
        amount=amount,
        currency_code=sale.currency_code,
        source_type="sale",
        source_id=sale.pk,
    )


def _move_stock_for_sale(sale: Sale, actor) -> None:
    """Issue stock for every tracked product line (lazy import, V1 single location)."""
    from modules.inventory.services import record_movement

    tracked = [
        line for line in sale.items.select_related("product") if line.product and line.product.track_inventory
    ]
    if not tracked:
        return
    location = _primary_location(sale.business, sale.branch)
    for line in tracked:
        record_movement(
            business=sale.business,
            product=line.product,
            location=location,
            movement_type="sale",
            quantity=line.quantity,
            unit_cost=line.product.purchase_cost,
            source_type="sale",
            source_id=sale.pk,
            reason=f"Sale {sale.sale_number}",
            performed_by=actor,
        )


@transaction.atomic
def cancel_sale(sale: Sale, *, actor, reason: str = "") -> Sale:
    ensure_transition(sale.sale_status, SaleStatus.CANCELLED, TRANSITIONS)
    sale.sale_status = SaleStatus.CANCELLED
    if reason:
        sale.notes = f"{sale.notes}\nCancelled: {reason}".strip()
    sale.save(update_fields=["sale_status", "notes", "updated_at"])
    emit(
        "sale.cancelled",
        "sale",
        sale.pk,
        {"sale_number": sale.sale_number, "reason": reason},
        business=sale.business,
    )
    return sale


@transaction.atomic
def create_refund(sale: Sale, *, amount, reason: str = "", actor=None) -> Refund:
    if sale.sale_status not in {SaleStatus.COMPLETED, SaleStatus.PARTIALLY_REFUNDED}:
        raise ConflictingState(
            "Only completed sales can be refunded.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"sale_status": sale.sale_status},
        )
    amount = money(amount)
    if amount <= 0:
        raise DokuAPIError(
            "The refund amount must be greater than zero.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    refundable = sale.amount_paid - sale.amount_refunded
    if amount > refundable:
        raise DokuAPIError(
            "The refund exceeds the amount paid on this sale.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"refundable": str(refundable)},
        )
    refund = Refund.objects.create(
        sale=sale,
        refund_number=next_reference(sale.business, "refund", "REF"),
        amount=amount,
        reason=reason,
        requested_by=actor,
        refund_status=RefundStatus.REQUESTED,
    )
    emit(
        "sale.refund_requested",
        "refund",
        refund.pk,
        {"refund_number": refund.refund_number, "sale_number": sale.sale_number,
         "amount": str(amount)},
        business=sale.business,
    )
    return refund


@transaction.atomic
def approve_refund(refund: Refund, *, actor, decision: str = "Approved") -> Refund:
    if refund.refund_status != RefundStatus.REQUESTED:
        raise ConflictingState(
            "This refund has already been decided.",
            details={"refund_status": refund.refund_status},
        )
    if decision not in {RefundStatus.APPROVED, RefundStatus.REJECTED}:
        raise DokuAPIError(
            "The refund decision must be Approved or Rejected.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    refund.refund_status = decision
    refund.approved_by = actor
    refund.save(update_fields=["refund_status", "approved_by", "updated_at"])
    from modules.audit.services import record_event

    record_event(
        business=refund.sale.business,
        action_code="sales.refund_approve",
        entity_type="refund",
        entity_id=refund.pk,
        actor=actor,
        outcome="success",
        metadata={"refund_number": refund.refund_number, "decision": decision},
    )
    return refund


@transaction.atomic
def complete_refund(refund: Refund, *, actor) -> Refund:
    ensure_transition(
        refund.refund_status,
        RefundStatus.COMPLETED,
        {
            RefundStatus.REQUESTED: set(),
            RefundStatus.APPROVED: {RefundStatus.COMPLETED},
            RefundStatus.REJECTED: set(),
            RefundStatus.COMPLETED: set(),
        },
    )
    sale = refund.sale
    full_refund = refund.amount >= sale.amount_paid
    _restock_for_refund(sale, refund, full_refund, actor)
    _reverse_sale_journal(sale, refund, actor)

    refund.refund_status = RefundStatus.COMPLETED
    refund.completed_at = timezone.now()
    refund.save(update_fields=["refund_status", "completed_at", "updated_at"])

    if full_refund:
        sale.payment_status = SalePaymentStatus.REFUNDED
        sale.sale_status = SaleStatus.REFUNDED
    else:
        sale.sale_status = SaleStatus.PARTIALLY_REFUNDED
    sale.save(update_fields=["payment_status", "sale_status", "updated_at"])
    emit(
        "sale.refunded",
        "refund",
        refund.pk,
        {"refund_number": refund.refund_number, "sale_number": sale.sale_number,
         "amount": str(refund.amount)},
        business=sale.business,
    )
    from modules.audit.services import record_event

    record_event(
        business=sale.business,
        action_code="sales.refund_complete",
        entity_type="refund",
        entity_id=refund.pk,
        actor=actor,
        metadata={"refund_number": refund.refund_number},
    )
    return refund


def _restock_for_refund(sale: Sale, refund: Refund, full_refund: bool, actor) -> None:
    from modules.inventory.services import record_movement

    tracked = [
        line for line in sale.items.select_related("product") if line.product and line.product.track_inventory
    ]
    if not tracked:
        return
    location = _primary_location(sale.business, sale.branch)
    ratio = Decimal("1.0") if full_refund else (refund.amount / sale.grand_total)
    for line in tracked:
        restock = (line.quantity * ratio).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
        if restock <= 0:
            continue
        record_movement(
            business=sale.business,
            product=line.product,
            location=location,
            movement_type="return",
            quantity=restock,
            unit_cost=line.product.purchase_cost,
            source_type="refund",
            source_id=refund.pk,
            reason=f"Refund {refund.refund_number}",
            performed_by=actor,
        )


def _reverse_sale_journal(sale: Sale, refund: Refund, actor) -> None:
    from modules.finance.models import Journal
    from modules.finance.services import reverse_journal

    reference = (sale.journal_reference or "").strip()
    if not reference:
        return
    journal = None
    try:
        # post_sale stores the journal number in journal_reference; a UUID pk
        # is also tolerated for robustness.
        journal = Journal.objects.get(journal_number=reference, business=sale.business)
    except (Journal.DoesNotExist, ValueError, TypeError, ValidationError):
        try:
            journal = Journal.objects.get(pk=reference, business=sale.business)
        except (Journal.DoesNotExist, ValueError, TypeError, ValidationError):
            return
    reverse_journal(journal=journal, actor=actor, reason=f"Refund {refund.refund_number}")
