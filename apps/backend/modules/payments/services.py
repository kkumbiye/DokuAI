"""Payments domain services: payment records and cash-session reconciliation."""

from decimal import Decimal

from django.db import transaction
from django.db.models import Q, Sum
from django.utils import timezone

from doku_platform.api.exceptions import ConflictingState, DokuAPIError, ErrorCode
from doku_platform.core.money import money
from doku_platform.database.sequences import next_reference
from doku_platform.events.services import emit
from modules.payments.models import (
    CashSession,
    CashSessionStatus,
    Payment,
    PaymentMethod,
    PaymentStatus,
)

ZERO = Decimal("0.00")


def completed_payments_total(sale) -> Decimal:
    """Sum of completed (non-reversed) payments applied to a sale."""
    total = Payment.objects.filter(
        sale=sale, payment_status=PaymentStatus.COMPLETED
    ).aggregate(total=Sum("amount"))["total"]
    return total or ZERO


def _business(business):
    from modules.organisation.models import Business

    if isinstance(business, Business):
        return business
    return Business.objects.get(pk=business)


@transaction.atomic
def record_payment(
    *,
    business,
    sale=None,
    customer=None,
    payment_method=PaymentMethod.CASH,
    amount,
    received_by,
    external_reference: str = "",
    payment_status: str = PaymentStatus.COMPLETED,
) -> Payment:
    """Record a payment against a draft/pending sale or a customer account."""
    business_instance = _business(business)
    amount = money(amount)
    if amount <= 0:
        raise DokuAPIError(
            "The payment amount must be greater than zero.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    if sale is not None:
        if sale.sale_status == "Cancelled":
            raise ConflictingState(
                "Payments cannot be recorded against a cancelled sale.",
                details={"sale_number": sale.sale_number},
            )
        if sale.sale_status == "Completed":
            raise ConflictingState(
                "This sale is already completed. Use refunds or account payments instead.",
                details={"sale_number": sale.sale_number},
            )
    payment = Payment.objects.create(
        business=business_instance,
        sale=sale,
        customer=customer or (sale.customer if sale is not None else None),
        payment_number=next_reference(business_instance, "payment", "PMT"),
        payment_method=payment_method,
        amount=amount,
        currency_code=sale.currency_code if sale is not None else business_instance.default_currency,
        payment_status=payment_status,
        received_by=received_by,
        external_reference=external_reference or "",
    )
    if sale is not None:
        status_fields = ["payment_status", "updated_at"]
        if sale.sale_status == "Draft":
            sale.sale_status = "Pending Payment"
            status_fields.append("sale_status")
        sale.recompute_payment_status()
        sale.save(update_fields=status_fields)
        emit(
            "payment.received",
            "payment",
            payment.pk,
            {"payment_number": payment.payment_number, "sale_number": sale.sale_number,
             "amount": str(amount), "payment_method": payment_method},
            business=business_instance,
        )
    return payment


@transaction.atomic
def record_customer_payment(
    *,
    business,
    customer,
    payment_method: str = PaymentMethod.CASH,
    amount,
    received_by,
    external_reference: str = "",
) -> Payment:
    """Record a payment on a customer account and post the receipt journal."""
    from modules.customers.services import apply_account_transaction
    from modules.finance.services import post_customer_payment

    business_instance = _business(business)
    amount = money(amount)
    if amount <= 0:
        raise DokuAPIError(
            "The payment amount must be greater than zero.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    payment = Payment.objects.create(
        business=business_instance,
        customer=customer,
        payment_number=next_reference(business_instance, "payment", "PMT"),
        payment_method=payment_method,
        amount=amount,
        currency_code=customer_account_currency(business_instance, customer),
        payment_status=PaymentStatus.COMPLETED,
        received_by=received_by,
        external_reference=external_reference or "",
    )
    apply_account_transaction(
        business=business_instance,
        customer=customer,
        transaction_type="payment",
        amount=amount,
        currency_code=payment.currency_code,
        source_type="payment",
        source_id=payment.pk,
    )
    post_customer_payment(business=business_instance, payment=payment, actor=received_by)
    emit(
        "payment.received",
        "payment",
        payment.pk,
        {"payment_number": payment.payment_number, "customer_id": str(customer.pk),
         "amount": str(amount), "payment_method": payment_method},
        business=business_instance,
    )
    return payment


def customer_account_currency(business, customer) -> str:
    from modules.customers.services import ensure_account

    return ensure_account(business=business, customer=customer).currency_code


@transaction.atomic
def reverse_payment(payment: Payment, *, actor, reason: str = "") -> Payment:
    if payment.payment_status == PaymentStatus.REVERSED:
        raise ConflictingState(
            "This payment has already been reversed.",
            code=ErrorCode.PAYMENT_ALREADY_PROCESSED,
            details={"payment_number": payment.payment_number},
        )
    if payment.payment_status != PaymentStatus.COMPLETED:
        raise ConflictingState(
            "Only completed payments can be reversed.",
            details={"payment_status": payment.payment_status},
        )
    payment.payment_status = PaymentStatus.REVERSED
    payment.reversal_reason = reason
    payment.reversed_by = actor
    payment.save(update_fields=["payment_status", "reversal_reason", "reversed_by", "updated_at"])
    sale = payment.sale
    if sale is not None:
        sale.recompute_payment_status()
        sale.save(update_fields=["payment_status", "updated_at"])
    emit(
        "payment.reversed",
        "payment",
        payment.pk,
        {"payment_number": payment.payment_number, "reason": reason},
        business=payment.business,
    )
    from modules.audit.services import record_event

    record_event(
        business=payment.business,
        action_code="payments.reverse",
        entity_type="payment",
        entity_id=payment.pk,
        actor=actor,
        metadata={"payment_number": payment.payment_number, "reason": reason},
    )
    return payment


# --- Cash sessions -----------------------------------------------------------


def open_cash_session(*, business, branch, opening_float, opened_by) -> CashSession:
    business_instance = _business(business)
    if CashSession.objects.filter(
        business=business_instance, branch=branch, cash_session_status=CashSessionStatus.OPEN
    ).exists():
        raise ConflictingState(
            "A cash session is already open for this branch.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            details={"branch_id": str(getattr(branch, "pk", branch))},
        )
    return CashSession.objects.create(
        business=business_instance,
        branch=branch,
        session_number=next_reference(business_instance, "cash_session", "CSH"),
        opened_by=opened_by,
        opening_float=money(opening_float),
        cash_session_status=CashSessionStatus.OPEN,
    )


def current_cash_session(business, branch):
    return (
        CashSession.objects.filter(
            business=business, branch=branch, cash_session_status=CashSessionStatus.OPEN
        )
        .order_by("-opened_at")
        .first()
    )


@transaction.atomic
def close_cash_session(session: CashSession, *, counted_cash, closed_by, notes: str = "") -> CashSession:
    if session.cash_session_status != CashSessionStatus.OPEN:
        raise ConflictingState(
            "This cash session is not open.",
            details={"cash_session_status": session.cash_session_status},
        )
    counted_cash = money(counted_cash)
    expected = _expected_cash(session)
    variance = money(counted_cash - expected)
    session.counted_cash = counted_cash
    session.expected_cash = expected
    session.variance = variance
    session.closed_by = closed_by
    session.closed_at = timezone.now()
    session.cash_session_status = CashSessionStatus.CLOSED
    if notes:
        session.notes = notes
    session.save(
        update_fields=[
            "counted_cash", "expected_cash", "variance", "closed_by", "closed_at",
            "cash_session_status", "notes", "updated_at",
        ]
    )
    emit(
        "payment.cash_session_closed",
        "cash_session",
        session.pk,
        {"session_number": session.session_number, "variance": str(variance)},
        business=session.business,
    )
    from modules.audit.services import record_event

    record_event(
        business=session.business,
        action_code="payments.close_cash_session",
        entity_type="cash_session",
        entity_id=session.pk,
        actor=closed_by,
        outcome="success" if variance == 0 else "success",
        metadata={"variance": str(variance), "session_number": session.session_number},
    )
    return session


def _expected_cash(session: CashSession) -> Decimal:
    """Opening float plus completed cash payments taken during the session."""
    window = Q(payment_date__gte=session.opened_at.date())
    end_date = session.closed_at.date() if session.closed_at else timezone.localdate()
    window &= Q(payment_date__lte=end_date)
    branch_scope = window & Q(sale__branch=session.branch)
    cash_total = Payment.objects.filter(
        branch_scope,
        business=session.business,
        payment_method=PaymentMethod.CASH,
        payment_status=PaymentStatus.COMPLETED,
    ).aggregate(total=Sum("amount"))["total"]
    return money(session.opening_float + (cash_total or ZERO))


@transaction.atomic
def reconcile_cash_session(session: CashSession, *, actor, notes: str = "") -> CashSession:
    if session.cash_session_status != CashSessionStatus.CLOSED:
        raise ConflictingState(
            "Only a closed cash session can be reconciled.",
            details={"cash_session_status": session.cash_session_status},
        )
    session.cash_session_status = CashSessionStatus.RECONCILED
    if notes:
        session.notes = f"{session.notes}\n{notes}".strip()
    session.save(update_fields=["cash_session_status", "notes", "updated_at"])
    from modules.audit.services import record_event

    record_event(
        business=session.business,
        action_code="payments.reconcile_cash_session",
        entity_type="cash_session",
        entity_id=session.pk,
        actor=actor,
        metadata={"session_number": session.session_number},
    )
    return session
