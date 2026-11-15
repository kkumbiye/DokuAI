"""Serializers for the suppliers domain."""

from rest_framework import serializers

from modules.suppliers.models import Supplier, SupplierContact


class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = [
            "id",
            "supplier_number",
            "name",
            "contact_person",
            "phone_number",
            "email",
            "address",
            "tax_or_registration_number",
            "payment_terms",
            "notes",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "supplier_number", "created_at", "updated_at"]


class SupplierContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierContact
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
