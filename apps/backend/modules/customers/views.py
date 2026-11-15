"""Customer API views."""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.api.views import DokuViewSet
from modules.customers import selectors, services
from modules.customers.models import Customer
from modules.customers.serializers import (
    CustomerAccountSerializer,
    CustomerAccountTransactionSerializer,
    CustomerPaymentSerializer,
    CustomerSerializer,
)


class CustomerViewSet(DokuViewSet):
    serializer_class = CustomerSerializer
    required_permission = "customers.view"
    permission_map = {
        "create": "customers.create",
        "partial_update": "customers.update",
        "update": "customers.update",
        "payments": "customers.manage_credit",
    }
    queryset = Customer.objects.all()
    http_method_names = ["get", "post", "patch", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.list_customers(
            self.business,
            search=params.get("search"),
            status=params.get("status"),
            customer_type=params.get("customer_type"),
        )

    def perform_create(self, serializer):
        serializer.instance = services.create_customer(
            business=self.business, **serializer.validated_data
        )

    def perform_update(self, serializer):
        serializer.instance = services.update_customer(
            serializer.instance, **serializer.validated_data
        )

    @action(detail=True, methods=["get"], url_path="account")
    def account(self, request, pk=None):
        customer = self.get_object()
        account = selectors.account_for_customer(customer.business_id, customer.pk)
        if account is None:
            raise DokuAPIError(
                "This customer does not have an account yet.",
                code=ErrorCode.NOT_FOUND,
                status_code=404,
                details={"customer_id": str(customer.pk)},
            )
        return Response(CustomerAccountSerializer(account).data)

    @action(detail=True, methods=["get"], url_path="transactions")
    def transactions(self, request, pk=None):
        customer = self.get_object()
        queryset = selectors.list_account_transactions(customer.business_id, customer.pk)
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = CustomerAccountTransactionSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        return Response(CustomerAccountTransactionSerializer(queryset, many=True).data)

    @action(detail=True, methods=["post"], url_path="payments")
    def payments(self, request, pk=None):
        customer = self.get_object()
        serializer = CustomerPaymentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        entry = services.record_customer_payment(
            business=self.business,
            customer=customer,
            actor=request.user,
            **serializer.validated_data,
        )
        return Response(
            CustomerAccountTransactionSerializer(entry).data,
            status=status.HTTP_201_CREATED,
        )
