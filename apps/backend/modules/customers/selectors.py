"""Read-side queries for the customers domain."""

from django.db.models import Q

from modules.customers.models import (
    Customer,
    CustomerAccount,
    CustomerAccountTransaction,
    CustomerContact,
)


def _search_filter(search: str) -> Q:
    return (
        Q(customer_number__icontains=search)
        | Q(first_name__icontains=search)
        | Q(last_name__icontains=search)
        | Q(organisation_name__icontains=search)
        | Q(phone_number__icontains=search)
        | Q(email__icontains=search)
    )


def list_customers(business_id, *, search=None, status=None, customer_type=None):
    queryset = Customer.objects.filter(business_id=business_id)
    if search:
        queryset = queryset.filter(_search_filter(search))
    if status:
        queryset = queryset.filter(status=status)
    if customer_type:
        queryset = queryset.filter(customer_type=customer_type)
    return queryset.order_by("customer_number")


def get_customer(business_id, customer_id):
    return Customer.objects.filter(business_id=business_id, pk=customer_id).first()


def account_for_customer(business_id, customer_id):
    return (
        CustomerAccount.objects.select_related("customer")
        .filter(business_id=business_id, customer_id=customer_id)
        .first()
    )


def list_account_transactions(business_id, customer_id):
    return CustomerAccountTransaction.objects.filter(
        business_id=business_id, customer_account__customer_id=customer_id
    ).order_by("-transaction_date", "-created_at")


def list_contacts(business_id, customer_id):
    return CustomerContact.objects.filter(
        business_id=business_id, customer_id=customer_id
    ).order_by("-is_primary", "name")
