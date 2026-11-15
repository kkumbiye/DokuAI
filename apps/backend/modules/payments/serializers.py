"""Serializers for the payments module."""

from rest_framework import serializers

from modules.payments.models import CashSession, Payment, PaymentMethod


class PaymentSerializer(serializers.ModelSerializer):
    sale_number = serializers.CharField(source="sale.sale_number", read_only=True, default=None)
    customer_name = serializers.SerializerMethodField()
    received_by_name = serializers.CharField(source="received_by.get_full_name", read_only=True)

    class Meta:
        model = Payment
        fields = [
            "id", "payment_number", "sale", "sale_number", "customer", "customer_name",
            "payment_method", "amount", "currency_code", "payment_date", "payment_status",
            "received_by", "received_by_name", "external_reference", "reversal_reason",
            "created_at",
        ]
        read_only_fields = fields

    def get_customer_name(self, payment) -> str | None:
        if payment.customer is None:
            return None
        return payment.customer.display_name


class PaymentCreateSerializer(serializers.Serializer):
    sale = serializers.UUIDField(required=False, allow_null=True)
    customer = serializers.UUIDField(required=False, allow_null=True)
    payment_method = serializers.ChoiceField(choices=PaymentMethod.choices)
    amount = serializers.DecimalField(max_digits=18, decimal_places=2)
    external_reference = serializers.CharField(required=False, allow_blank=True, max_length=128)


class PaymentReverseSerializer(serializers.Serializer):
    reason = serializers.CharField(required=False, allow_blank=True)


class CashSessionSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.name", read_only=True)
    opened_by_name = serializers.CharField(source="opened_by.get_full_name", read_only=True)
    closed_by_name = serializers.CharField(
        source="closed_by.get_full_name", read_only=True, default=None
    )

    class Meta:
        model = CashSession
        fields = [
            "id", "session_number", "branch", "branch_name", "opened_by", "opened_by_name",
            "opened_at", "opening_float", "counted_cash", "expected_cash", "variance",
            "closed_by", "closed_by_name", "closed_at", "cash_session_status", "notes",
        ]
        read_only_fields = fields


class CashSessionOpenSerializer(serializers.Serializer):
    branch = serializers.UUIDField()
    opening_float = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, default="0.00"
    )


class CashSessionCloseSerializer(serializers.Serializer):
    counted_cash = serializers.DecimalField(max_digits=18, decimal_places=2)
    notes = serializers.CharField(required=False, allow_blank=True)
