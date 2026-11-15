"""Serializers for the sales module. Validation only — no calculations here."""

from rest_framework import serializers

from modules.sales.models import Receipt, Refund, RefundStatus, Sale, SaleItem


class SaleItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True, default=None)
    service_name = serializers.CharField(source="service.name", read_only=True, default=None)

    class Meta:
        model = SaleItem
        fields = [
            "id", "product", "product_name", "service", "service_name",
            "description_snapshot", "quantity", "unit_price", "discount_amount",
            "tax_amount", "line_total", "line_number",
        ]
        read_only_fields = fields


class SaleSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.name", read_only=True)
    customer_name = serializers.SerializerMethodField()
    cashier_name = serializers.CharField(source="cashier.get_full_name", read_only=True)
    amount_paid = serializers.CharField(read_only=True)
    amount_refunded = serializers.CharField(read_only=True)
    receipt_number = serializers.CharField(source="receipt.receipt_number", read_only=True, default=None)
    items = SaleItemSerializer(many=True, read_only=True)

    class Meta:
        model = Sale
        fields = [
            "id", "sale_number", "branch", "branch_name", "customer", "customer_name",
            "cashier", "cashier_name", "sale_date", "subtotal", "discount_total",
            "tax_total", "grand_total", "currency_code", "payment_status", "sale_status",
            "journal_reference", "notes", "amount_paid", "amount_refunded",
            "receipt_number", "items", "created_at",
        ]
        read_only_fields = fields

    def get_customer_name(self, sale) -> str | None:
        if sale.customer is None:
            return None
        return sale.customer.display_name


class SaleLineInputSerializer(serializers.Serializer):
    product = serializers.UUIDField(required=False, allow_null=True)
    service = serializers.UUIDField(required=False, allow_null=True)
    quantity = serializers.DecimalField(max_digits=18, decimal_places=3)
    unit_price = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, allow_null=True
    )
    discount_amount = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, default="0.00"
    )
    tax_amount = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, default="0.00"
    )
    description = serializers.CharField(required=False, allow_blank=True, max_length=255)


class SaleCreateSerializer(serializers.ModelSerializer):
    lines = SaleLineInputSerializer(many=True)
    sale_date = serializers.DateField(required=False)
    currency_code = serializers.CharField(required=False, allow_blank=True, max_length=3)
    discount_total = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, default="0.00"
    )

    class Meta:
        model = Sale
        fields = ["branch", "customer", "sale_date", "discount_total", "currency_code", "notes", "lines"]

    def validate_lines(self, value):
        if not value:
            raise serializers.ValidationError("A sale requires at least one line.")
        return value


class SaleUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = ["customer", "discount_total", "notes", "sale_date"]

    def validate_discount_total(self, value):
        if value > self.instance.subtotal:
            raise serializers.ValidationError("The discount exceeds the sale subtotal.")
        return value


class SalePaymentInputSerializer(serializers.Serializer):
    payment_method = serializers.ChoiceField(
        choices=["Cash", "Bank Transfer", "EFTPOS", "Digital"]
    )
    amount = serializers.DecimalField(max_digits=18, decimal_places=2)
    external_reference = serializers.CharField(required=False, allow_blank=True, max_length=128)


class SaleCompleteSerializer(serializers.Serializer):
    payments = SalePaymentInputSerializer(many=True, required=False)


class RefundSerializer(serializers.ModelSerializer):
    sale_number = serializers.CharField(source="sale.sale_number", read_only=True)
    requested_by_name = serializers.CharField(source="requested_by.get_full_name", read_only=True)
    approved_by_name = serializers.CharField(source="approved_by.get_full_name", read_only=True, default=None)

    class Meta:
        model = Refund
        fields = [
            "id", "sale", "sale_number", "refund_number", "amount", "reason",
            "requested_by", "requested_by_name", "approved_by", "approved_by_name",
            "refund_status", "completed_at", "created_at",
        ]
        read_only_fields = fields


class RefundCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Refund
        fields = ["sale", "amount", "reason"]

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("The refund amount must be greater than zero.")
        return value


class RefundDecisionSerializer(serializers.Serializer):
    decision = serializers.ChoiceField(choices=[RefundStatus.APPROVED, RefundStatus.REJECTED])


class ReceiptSerializer(serializers.ModelSerializer):
    issued_by_name = serializers.CharField(source="issued_by.get_full_name", read_only=True)
    sale_number = serializers.CharField(source="sale.sale_number", read_only=True)

    class Meta:
        model = Receipt
        fields = [
            "id", "sale", "sale_number", "receipt_number", "issued_at",
            "issued_by", "issued_by_name", "document_reference",
        ]
        read_only_fields = fields
