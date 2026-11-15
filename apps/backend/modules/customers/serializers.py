"""Serializers for the customers domain."""

from decimal import Decimal

from rest_framework import serializers

from modules.customers.models import (
    Customer,
    CustomerAccount,
    CustomerAccountTransaction,
    CustomerContact,
)


class CustomerSerializer(serializers.ModelSerializer):
    display_name = serializers.CharField(read_only=True)
    is_organisation = serializers.BooleanField(read_only=True)

    class Meta:
        model = Customer
        fields = [
            "id",
            "customer_number",
            "customer_type",
            "first_name",
            "last_name",
            "organisation_name",
            "phone_number",
            "email",
            "address",
            "notes",
            "credit_enabled",
            "display_name",
            "is_organisation",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "customer_number", "created_at", "updated_at"]

    def validate(self, attrs):
        instance = self.instance
        customer_type = attrs.get(
            "customer_type", getattr(instance, "customer_type", Customer.TYPE_INDIVIDUAL)
        )
        organisation_name = attrs.get(
            "organisation_name", getattr(instance, "organisation_name", "")
        ).strip()
        first_name = attrs.get("first_name", getattr(instance, "first_name", "")).strip()
        last_name = attrs.get("last_name", getattr(instance, "last_name", "")).strip()

        if customer_type == Customer.TYPE_ORGANISATION and not organisation_name:
            raise serializers.ValidationError(
                {"organisation_name": "An organisation customer needs a name."}
            )
        if customer_type == Customer.TYPE_INDIVIDUAL and not (first_name or last_name):
            raise serializers.ValidationError(
                {"first_name": "An individual customer needs a first or last name."}
            )
        return attrs


class CustomerContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerContact
        fields = [
            "id",
            "name",
            "position",
            "phone_number",
            "email",
            "is_primary",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class CustomerAccountSerializer(serializers.ModelSerializer):
    outstanding_balance = serializers.DecimalField(
        max_digits=18, decimal_places=2, read_only=True
    )

    class Meta:
        model = CustomerAccount
        fields = [
            "id",
            "customer",
            "currency_code",
            "credit_limit",
            "outstanding_balance",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class CustomerAccountTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerAccountTransaction
        fields = [
            "id",
            "transaction_type",
            "source_type",
            "source_id",
            "amount",
            "currency_code",
            "transaction_date",
            "created_by",
            "created_at",
        ]
        read_only_fields = fields


class CustomerPaymentSerializer(serializers.Serializer):
    """Input for recording a payment against a customer account."""

    amount = serializers.DecimalField(
        max_digits=18, decimal_places=2, min_value=Decimal("0.01")
    )
    payment_method = serializers.CharField(
        max_length=40, required=False, allow_blank=True, default="cash"
    )
    reference = serializers.CharField(
        max_length=100, required=False, allow_blank=True, default=""
    )
