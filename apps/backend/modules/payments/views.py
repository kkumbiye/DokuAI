"""Payments API views. Thin: parse, delegate, respond."""

from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.api.views import DokuViewSet
from modules.payments import selectors, services
from modules.payments.models import CashSession, Payment
from modules.payments.serializers import (
    CashSessionCloseSerializer,
    CashSessionOpenSerializer,
    CashSessionSerializer,
    PaymentCreateSerializer,
    PaymentReverseSerializer,
    PaymentSerializer,
)


class PaymentViewSet(DokuViewSet):
    serializer_class = PaymentSerializer
    required_permission = "payments.view"
    permission_map = {"create": "payments.create", "reverse": "payments.reverse"}
    queryset = Payment.objects.all()
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.payments_for(
            self.business,
            sale=params.get("sale"),
            customer=params.get("customer"),
            payment_method=params.get("payment_method"),
            payment_status=params.get("status"),
            start_date=params.get("start_date"),
            end_date=params.get("end_date"),
            search=params.get("search"),
        )

    def create(self, request, *args, **kwargs):
        serializer = PaymentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        sale = None
        customer = None
        if data.get("sale"):
            from modules.sales.selectors import get_sale

            sale = get_sale(self.business, str(data["sale"]))
        elif data.get("customer"):
            from modules.customers.models import Customer

            customer = Customer.objects.get(pk=data["customer"], business=self.business)
        else:
            raise DokuAPIError(
                "A payment must reference a sale or a customer.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
            )
        if customer is not None:
            payment = services.record_customer_payment(
                business=self.business,
                customer=customer,
                payment_method=data["payment_method"],
                amount=data["amount"],
                received_by=request.user,
                external_reference=data.get("external_reference", ""),
            )
        else:
            payment = services.record_payment(
                business=self.business,
                sale=sale,
                payment_method=data["payment_method"],
                amount=data["amount"],
                received_by=request.user,
                external_reference=data.get("external_reference", ""),
            )
        return Response(PaymentSerializer(payment).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"])
    def reverse(self, request, pk=None):
        payment = self.get_object()
        serializer = PaymentReverseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        payment = services.reverse_payment(
            payment, actor=request.user, reason=serializer.validated_data.get("reason", "")
        )
        return Response(PaymentSerializer(payment).data)


class CashSessionViewSet(DokuViewSet):
    serializer_class = CashSessionSerializer
    required_permission = "payments.view"
    permission_map = {
        "create": "payments.create",
        "open": "payments.create",
        "close": "payments.create",
        "reconcile": "payments.create",
    }
    queryset = CashSession.objects.all()
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        params = self.request.query_params
        return selectors.cash_sessions_for(
            self.business,
            branch=params.get("branch"),
            status=params.get("status"),
        )

    def create(self, request, *args, **kwargs):
        serializer = CashSessionOpenSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        from modules.organisation.models import Branch

        branch = Branch.objects.get(pk=serializer.validated_data["branch"], business=self.business)
        session = services.open_cash_session(
            business=self.business,
            branch=branch,
            opening_float=serializer.validated_data.get("opening_float", 0),
            opened_by=request.user,
        )
        return Response(CashSessionSerializer(session).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["get"])
    def current(self, request):
        from modules.organisation.models import Branch

        branch_param = request.query_params.get("branch")
        if not branch_param:
            raise DokuAPIError(
                "A branch query parameter is required.",
                code=ErrorCode.VALIDATION_ERROR,
                status_code=400,
            )
        branch = Branch.objects.get(pk=branch_param, business=self.business)
        session = services.current_cash_session(self.business, branch)
        if session is None:
            return Response({"detail": "No open cash session for this branch."},
                            status=status.HTTP_404_NOT_FOUND)
        return Response(CashSessionSerializer(session).data)

    @action(detail=True, methods=["post"])
    def close(self, request, pk=None):
        session = self.get_object()
        serializer = CashSessionCloseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        session = services.close_cash_session(
            session,
            counted_cash=serializer.validated_data["counted_cash"],
            closed_by=request.user,
            notes=serializer.validated_data.get("notes", ""),
        )
        return Response(CashSessionSerializer(session).data)

    @action(detail=True, methods=["post"])
    def reconcile(self, request, pk=None):
        session = self.get_object()
        session = services.reconcile_cash_session(
            session, actor=request.user, notes=request.data.get("notes", "")
        )
        return Response(CashSessionSerializer(session).data)
