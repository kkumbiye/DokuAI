"""Reporting serializers: query-param validation and report output shapes."""

from rest_framework import serializers


class ReportQuerySerializer(serializers.Serializer):
    start_date = serializers.DateField(required=False)
    end_date = serializers.DateField(required=False)
    branch_id = serializers.UUIDField(required=False, allow_null=True)
    currency_code = serializers.CharField(required=False, allow_blank=True, max_length=3)


class MoneySummarySerializer(serializers.Serializer):
    label = serializers.CharField()
    value = serializers.CharField(help_text="Money serialised as a 2-decimal string.")


class DailySalesPointSerializer(serializers.Serializer):
    date = serializers.DateField()
    gross = serializers.CharField()
    discounts = serializers.CharField()
    tax = serializers.CharField()
    net = serializers.CharField()
    transaction_count = serializers.IntegerField()


class CashSummarySerializer(serializers.Serializer):
    cash_received = serializers.CharField()
    cash_refunded = serializers.CharField()
    net_cash = serializers.CharField()
    session_count = serializers.IntegerField()
    sessions_by_variance = serializers.ListField(child=serializers.DictField())


class CustomerBalanceSerializer(serializers.Serializer):
    customer_id = serializers.UUIDField()
    customer_name = serializers.CharField()
    currency_code = serializers.CharField()
    credit_limit = serializers.CharField()
    outstanding = serializers.CharField()
    over_limit = serializers.BooleanField()


class InventoryValueSerializer(serializers.Serializer):
    location_id = serializers.UUIDField()
    location_name = serializers.CharField()
    quantity_on_hand = serializers.CharField(help_text="Quantity serialised as a 3-decimal string.")
    stock_value = serializers.CharField(help_text="Money serialised as a 2-decimal string.")


class PrintingJobSummarySerializer(serializers.Serializer):
    total_jobs = serializers.IntegerField()
    by_status = serializers.DictField()
    by_priority = serializers.DictField()
    average_turnaround_hours = serializers.CharField(
        help_text="Number serialised as a string; null when no completed jobs."
    )
    jobs_completed_in_range = serializers.IntegerField()


class SalesSummarySerializer(serializers.Serializer):
    total_sales = serializers.CharField()
    total_quantity = serializers.CharField()
    top_products = serializers.ListField(child=serializers.DictField())
