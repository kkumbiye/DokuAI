"""Customer domain services. All mutations go through here."""

from decimal import Decimal

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.core.money import money
from doku_platform.database.sequences import next_reference
from doku_platform.events.services import emit
from modules.customers.models import (
    Customer,
    CustomerAccount,
    CustomerAccountTransaction,
    CustomerContact,
)
from modules.organisation.models import Business

CREDIT_LIMIT_EXCEEDED = "CREDIT_LIMIT_EXCEEDED"


def _business(business) -> Business:
    """Accept a ``Business`` instance or its identifier."""
    if isinstance(business, Business):
        return business
    resolved = Business.objects.filter(pk=getattr(business, "id", business)).first()
    if resolved is None:
        raise DokuAPIError(
            "The business could not be found.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
        )
    return resolved


def _business_id(business):
    return getattr(business, "id", business)


def _default_currency(business) -> str:
    return getattr(business, "default_currency", None) or settings.DOKU_DEFAULT_CURRENCY


def _customer_payload(customer: Customer) -> dict:
    return {
        "customer_id": str(customer.id),
        "customer_number": customer.customer_number,
        "display_name": customer.display_name,
        "customer_type": customer.customer_type,
        "credit_enabled": customer.credit_enabled,
    }


@transaction.atomic
def create_customer(*, business, customer_type=Customer.TYPE_INDIVIDUAL, **fields):
    """Create a customer and allocate its ``CUS-YYYY-NNNNNN`` number."""
    business = _business(business)
    customer = Customer(business=business, customer_type=customer_type, **fields)
    customer.customer_number = next_reference(business, "customer", "CUS")
    customer.save()
    emit(
        "customer.created",
        "customer",
        customer.id,
        _customer_payload(customer),
        business=business,
    )
    return customer


@transaction.atomic
def update_customer(customer: Customer, **fields):
    """Update mutable customer fields. The customer number never changes."""
    changed = []
    for key, value in fields.items():
        if key in {"customer_number", "business", "id"}:
            continue
        setattr(customer, key, value)
        changed.append(key)
    customer.save()
    emit(
        "customer.updated",
        "customer",
        customer.id,
        {**_customer_payload(customer), "changed_fields": sorted(changed)},
        business=customer.business,
    )
    return customer


@transaction.atomic
def ensure_account(*, business, customer, currency_code=None) -> CustomerAccount:
    """Return the customer's credit account, creating it if needed."""
    business = _business(business)
    account, created = CustomerAccount.objects.get_or_create(
        customer=customer,
        defaults={
            "business_id": _business_id(business),
            "currency_code": currency_code or _default_currency(business),
            "credit_limit": Decimal("0.00"),
        },
    )
    if not created and currency_code and account.currency_code != currency_code:
        account.currency_code = currency_code
        account.save(update_fields=["currency_code", "updated_at"])
    return account


@transaction.atomic
def apply_account_transaction(
    *,
    business,
    customer,
    transaction_type,
    amount,
    currency_code=None,
    transaction_date=None,
    source_type="",
    source_id=None,
) -> CustomerAccountTransaction:
    """Append an account entry.

    Charges increase the outstanding balance, payments reduce it and
    adjustments apply as signed amounts. A charge that would push the balance
    past the account's credit limit raises ``CREDIT_LIMIT_EXCEEDED`` (409).
    """
    allowed_types = {
        CustomerAccountTransaction.CHARGE,
        CustomerAccountTransaction.PAYMENT,
        CustomerAccountTransaction.ADJUSTMENT,
    }
    if transaction_type not in allowed_types:
        raise DokuAPIError(
            "Unknown account transaction type.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"transaction_type": transaction_type, "allowed": sorted(allowed_types)},
        )

    value = money(amount)
    if transaction_type in {
        CustomerAccountTransaction.CHARGE,
        CustomerAccountTransaction.PAYMENT,
    } and value <= 0:
        raise DokuAPIError(
            "The transaction amount must be greater than zero.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"amount": str(value)},
        )
    if transaction_type == CustomerAccountTransaction.ADJUSTMENT and value == 0:
        raise DokuAPIError(
            "An adjustment cannot be zero.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )

    account = ensure_account(
        business=business, customer=customer, currency_code=currency_code
    )
    account = CustomerAccount.objects.select_for_update().get(pk=account.pk)

    if transaction_type == CustomerAccountTransaction.CHARGE:
        if not customer.credit_enabled:
            raise DokuAPIError(
                "This customer does not have credit enabled.",
                code=CREDIT_LIMIT_EXCEEDED,
                status_code=409,
                details={
                    "customer_id": str(customer.id),
                    "credit_enabled": False,
                },
            )
        limit = money(account.credit_limit)
        projected = account.outstanding_balance + value
        if projected > limit:
            raise DokuAPIError(
                "This charge exceeds the customer's credit limit.",
                code=CREDIT_LIMIT_EXCEEDED,
                status_code=409,
                details={
                    "customer_id": str(customer.id),
                    "credit_limit": str(limit),
                    "outstanding_balance": str(account.outstanding_balance),
                    "requested_amount": str(value),
                    "projected_balance": str(projected),
                },
            )

    return CustomerAccountTransaction.objects.create(
        business_id=account.business_id,
        customer_account=account,
        transaction_type=transaction_type,
        amount=value,
        currency_code=currency_code or account.currency_code,
        transaction_date=transaction_date or timezone.now(),
        source_type=source_type,
        source_id=source_id,
    )


@transaction.atomic
def record_customer_payment(
    business,
    customer,
    amount,
    payment_method="",
    reference="",
    actor=None,
) -> CustomerAccountTransaction:
    """Record a payment against a customer account.

    The authoritative payment record and financial posting belong to the
    payments and finance modules; this entry keeps the customer account
    balance consistent and carries the payment context on the event.
    """
    entry = apply_account_transaction(
        business=business,
        customer=customer,
        transaction_type=CustomerAccountTransaction.PAYMENT,
        amount=amount,
        source_type="customer_payment",
    )
    if actor is not None:
        entry.created_by = actor
        entry.save(update_fields=["created_by", "updated_at"])
    emit(
        "customer.payment_recorded",
        "customer",
        customer.id,
        {
            "customer_id": str(customer.id),
            "transaction_id": str(entry.id),
            "amount": str(entry.amount),
            "payment_method": payment_method,
            "reference": reference,
        },
        business=business,
    )
    return entry


@transaction.atomic
def add_contact(*, customer, name, **fields) -> CustomerContact:
    """Add a contact person to a customer."""
    return CustomerContact.objects.create(
        business_id=customer.business_id, customer=customer, name=name, **fields
    )
