"""Finance API serializers.

Serializers shape data; every rule lives in ``services`` or ``selectors``.
Money is always rendered as a two-decimal string (ADR-014).
"""

from decimal import Decimal

from rest_framework import serializers

from doku_platform.core.money import money
from modules.finance.models import Account, Expense, Journal, JournalLine, Payable, Receivable


def _status_choices():
    from doku_platform.database.models import StatusModel

    return [StatusModel.STATUS_ACTIVE, StatusModel.STATUS_INACTIVE, StatusModel.STATUS_ARCHIVED]


class MoneyField(serializers.DecimalField):
    """Decimal money field that reads and writes currency-safe strings."""

    def __init__(self, **kwargs):
        kwargs.setdefault("max_digits", 18)
        kwargs.setdefault("decimal_places", 2)
        super().__init__(**kwargs)

    def to_representation(self, value):
        if value is None:
            return None
        return format(money(value), "f")


class AccountSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)
    parent_account_name = serializers.CharField(
        source="parent_account.account_name", read_only=True, default=None
    )

    class Meta:
        model = Account
        fields = [
            "id",
            "account_code",
            "account_name",
            "account_type",
            "parent_account",
            "parent_account_name",
            "currency_code",
            "is_control_account",
            "status",
            "full_name",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "full_name", "created_at", "updated_at"]

    def validate_status(self, value):
        allowed = _status_choices()
        if value not in allowed:
            raise serializers.ValidationError(f"Status must be one of {', '.join(allowed)}.")
        return value

    def validate_parent_account(self, value):
        if value is None:
            return value
        business_id = self.context.get("business_id")
        if business_id is not None and value.business_id != business_id:
            raise serializers.ValidationError("The parent account belongs to another business.")
        return value


class ExpenseSerializer(serializers.ModelSerializer):
    amount = MoneyField(min_value=Decimal("0.01"))
    category_account_name = serializers.CharField(
        source="category_account.account_name", read_only=True
    )
    journal_number = serializers.CharField(
        source="journal.journal_number", read_only=True, default=None
    )
    recorded_by_name = serializers.CharField(
        source="recorded_by.display_name", read_only=True, default=None
    )

    class Meta:
        model = Expense
        fields = [
            "id",
            "expense_number",
            "branch",
            "supplier",
            "category_account",
            "category_account_name",
            "description",
            "amount",
            "currency_code",
            "expense_date",
            "payment_status",
            "payment_reference",
            "recorded_by",
            "recorded_by_name",
            "journal",
            "journal_number",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "expense_number",
            "recorded_by",
            "journal",
            "status",
            "created_at",
            "updated_at",
        ]

    def validate_branch(self, value):
        business_id = self.context.get("business_id")
        if value is not None and business_id is not None and value.business_id != business_id:
            raise serializers.ValidationError("The branch belongs to another business.")
        return value

    def validate_supplier(self, value):
        business_id = self.context.get("business_id")
        supplier_business = getattr(value, "business_id", None)
        if (
            value is not None
            and business_id is not None
            and supplier_business not in (None, business_id)
        ):
            raise serializers.ValidationError("The supplier belongs to another business.")
        return value

    def validate_category_account(self, value):
        business_id = self.context.get("business_id")
        if business_id is not None and value.business_id != business_id:
            raise serializers.ValidationError("The category account belongs to another business.")
        return value


class ExpensePaymentSerializer(serializers.Serializer):
    payment_reference = serializers.CharField(required=False, allow_blank=True, max_length=128)


class JournalLineSerializer(serializers.ModelSerializer):
    debit_amount = MoneyField(read_only=True)
    credit_amount = MoneyField(read_only=True)
    account_code = serializers.CharField(source="account.account_code", read_only=True)
    account_name = serializers.CharField(source="account.account_name", read_only=True)

    class Meta:
        model = JournalLine
        fields = [
            "id",
            "line_number",
            "account",
            "account_code",
            "account_name",
            "debit_amount",
            "credit_amount",
            "description",
        ]
        read_only_fields = fields


class JournalLineInputSerializer(serializers.Serializer):
    account = serializers.CharField(help_text="Account UUID or account code.")
    debit = MoneyField(required=False, default=Decimal("0.00"), min_value=Decimal("0.00"))
    credit = MoneyField(required=False, default=Decimal("0.00"), min_value=Decimal("0.00"))
    description = serializers.CharField(required=False, allow_blank=True, max_length=255)


class JournalSerializer(serializers.ModelSerializer):
    lines = JournalLineSerializer(many=True, read_only=True)
    posted_by_name = serializers.CharField(
        source="posted_by.display_name", read_only=True, default=None
    )
    reversed_by_number = serializers.CharField(
        source="reversed_by.journal_number", read_only=True, default=None
    )

    class Meta:
        model = Journal
        fields = [
            "id",
            "journal_number",
            "branch",
            "journal_type",
            "transaction_date",
            "description",
            "source_type",
            "source_id",
            "currency_code",
            "status",
            "posted_by",
            "posted_by_name",
            "posted_at",
            "reversed_by",
            "reversed_by_number",
            "lines",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class JournalCreateSerializer(serializers.Serializer):
    journal_type = serializers.ChoiceField(choices=Journal.JournalType.choices)
    transaction_date = serializers.DateField()
    description = serializers.CharField(required=False, allow_blank=True)
    source_type = serializers.CharField(required=False, allow_blank=True, max_length=64)
    source_id = serializers.UUIDField(required=False, allow_null=True)
    currency_code = serializers.CharField(required=False, allow_blank=True, max_length=3)
    branch_id = serializers.UUIDField(required=False, allow_null=True)
    lines = JournalLineInputSerializer(many=True)

    def validate_lines(self, value):
        if len(value) < 2:
            raise serializers.ValidationError("A journal entry requires at least two lines.")
        return value


class JournalFilterSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=Journal.Status.choices, required=False)
    journal_type = serializers.ChoiceField(choices=Journal.JournalType.choices, required=False)
    source_type = serializers.CharField(required=False, allow_blank=True, max_length=64)
    start_date = serializers.DateField(required=False)
    end_date = serializers.DateField(required=False)

    def validate(self, attrs):
        start, end = attrs.get("start_date"), attrs.get("end_date")
        if start and end and start > end:
            raise serializers.ValidationError(
                {"end_date": "end_date must be on or after start_date."}
            )
        return attrs


class ReceivableSerializer(serializers.ModelSerializer):
    original_amount = MoneyField(read_only=True)
    outstanding_amount = MoneyField(read_only=True)
    customer_name = serializers.SerializerMethodField()

    class Meta:
        model = Receivable
        fields = [
            "id",
            "customer",
            "customer_name",
            "source_type",
            "source_id",
            "original_amount",
            "outstanding_amount",
            "currency_code",
            "due_date",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields

    def get_customer_name(self, obj):
        customer = getattr(obj, "customer", None)
        if customer is None:
            return None
        return (
            getattr(customer, "display_name", None)
            or getattr(customer, "name", None)
            or str(customer)
        )


class PayableSerializer(serializers.ModelSerializer):
    original_amount = MoneyField(read_only=True)
    outstanding_amount = MoneyField(read_only=True)
    supplier_name = serializers.SerializerMethodField()

    class Meta:
        model = Payable
        fields = [
            "id",
            "supplier",
            "supplier_name",
            "source_type",
            "source_id",
            "original_amount",
            "outstanding_amount",
            "currency_code",
            "due_date",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields

    def get_supplier_name(self, obj):
        supplier = getattr(obj, "supplier", None)
        if supplier is None:
            return None
        return getattr(supplier, "name", None) or str(supplier)


class DateRangeQuerySerializer(serializers.Serializer):
    """Report window; defaults to the current month to date."""

    start_date = serializers.DateField(required=False)
    end_date = serializers.DateField(required=False)

    def validate(self, attrs):
        from django.utils import timezone

        today = timezone.localdate()
        start = attrs.get("start_date") or today.replace(day=1)
        end = attrs.get("end_date") or today
        if start > end:
            raise serializers.ValidationError(
                {"end_date": "end_date must be on or after start_date."}
            )
        return {"start_date": start, "end_date": end}


class AsOfQuerySerializer(serializers.Serializer):
    as_of = serializers.DateField(required=False)

    def validate(self, attrs):
        from django.utils import timezone

        return {"as_of": attrs.get("as_of") or timezone.localdate()}
