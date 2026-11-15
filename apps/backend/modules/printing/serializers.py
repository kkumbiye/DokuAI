"""Serializers for the printing module."""

from rest_framework import serializers

from modules.printing.models import (
    FileRole,
    JobStatus,
    PrintingJob,
    PrintingJobFile,
    PrintingProductionRecord,
    PrintingQualityCheck,
    PrintingQuotation,
    PrintingSpecification,
    QualityResult,
)


class SpecificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrintingSpecification
        fields = [
            "document_type", "paper_size", "paper_type", "colour_mode", "orientation",
            "page_count", "copies", "finishing_type", "special_instructions",
        ]


class SpecificationWriteSerializer(SpecificationSerializer):
    class Meta(SpecificationSerializer.Meta):
        read_only_fields = []


class QuotationSerializer(serializers.ModelSerializer):
    job_number = serializers.CharField(source="job.job_number", read_only=True)
    prepared_by_name = serializers.CharField(source="prepared_by.get_full_name", read_only=True)
    approved_by_name = serializers.CharField(
        source="approved_by.get_full_name", read_only=True, default=None
    )

    class Meta:
        model = PrintingQuotation
        fields = [
            "id", "job", "job_number", "quotation_number", "subtotal", "discount", "tax",
            "total", "currency_code", "quotation_status", "prepared_by", "prepared_by_name",
            "approved_by", "approved_by_name", "approved_at", "notes", "created_at",
        ]
        read_only_fields = fields


class QuotationCreateSerializer(serializers.Serializer):
    job = serializers.UUIDField()
    subtotal = serializers.DecimalField(max_digits=18, decimal_places=2)
    discount = serializers.DecimalField(
        max_digits=18, decimal_places=2, required=False, default="0.00"
    )
    tax = serializers.DecimalField(max_digits=18, decimal_places=2, required=False, default="0.00")
    notes = serializers.CharField(required=False, allow_blank=True)


class QuotationDecisionSerializer(serializers.Serializer):
    decision = serializers.ChoiceField(choices=["Approved", "Rejected"])
    reason = serializers.CharField(required=False, allow_blank=True)


class JobFileSerializer(serializers.ModelSerializer):
    original_filename = serializers.CharField(
        source="file_reference.original_filename", read_only=True
    )

    class Meta:
        model = PrintingJobFile
        fields = ["id", "job", "file_reference", "original_filename", "file_role",
                  "uploaded_by", "created_at"]
        read_only_fields = fields


class QualityCheckSerializer(serializers.ModelSerializer):
    checked_by_name = serializers.CharField(source="checked_by.get_full_name", read_only=True)

    class Meta:
        model = PrintingQualityCheck
        fields = ["id", "job", "checked_by", "checked_by_name", "result", "comments",
                  "created_at"]
        read_only_fields = fields


class ProductionRecordSerializer(serializers.ModelSerializer):
    assigned_to_name = serializers.CharField(
        source="assigned_to.get_full_name", read_only=True, default=None
    )

    class Meta:
        model = PrintingProductionRecord
        fields = ["id", "production_status", "assigned_to", "assigned_to_name",
                  "started_at", "completed_at", "notes", "created_at"]
        read_only_fields = fields


class PrintingJobSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source="branch.name", read_only=True)
    customer_name = serializers.CharField(
        source="customer.display_name", read_only=True, default=None
    )
    received_by_name = serializers.CharField(source="received_by.get_full_name", read_only=True)
    assigned_to_name = serializers.CharField(
        source="assigned_to.get_full_name", read_only=True, default=None
    )
    order_number = serializers.CharField(source="order.order_number", read_only=True, default=None)
    specification = SpecificationSerializer(read_only=True)
    quotations = QuotationSerializer(many=True, read_only=True)

    class Meta:
        model = PrintingJob
        fields = [
            "id", "job_number", "branch", "branch_name", "order", "order_number",
            "customer", "customer_name", "job_title", "job_description", "job_status",
            "priority", "received_by", "received_by_name", "assigned_to",
            "assigned_to_name", "received_at", "expected_completion_at", "completed_at",
            "specification", "quotations", "created_at",
        ]
        read_only_fields = fields


class PrintingJobCreateSerializer(serializers.ModelSerializer):
    specification = SpecificationWriteSerializer(required=False)

    class Meta:
        model = PrintingJob
        fields = [
            "branch", "order", "customer", "job_title", "job_description", "priority",
            "expected_completion_at", "specification",
        ]

    def validate_job_title(self, value):
        if not value.strip():
            raise serializers.ValidationError("A job title is required.")
        return value


class PrintingJobUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrintingJob
        fields = ["job_title", "job_description", "priority", "expected_completion_at"]


class JobAssignSerializer(serializers.Serializer):
    assigned_to = serializers.UUIDField()


class JobTransitionSerializer(serializers.Serializer):
    new_status = serializers.ChoiceField(choices=JobStatus.values)
    notes = serializers.CharField(required=False, allow_blank=True)


class QualityCheckCreateSerializer(serializers.Serializer):
    result = serializers.ChoiceField(choices=QualityResult.values)
    comments = serializers.CharField(required=False, allow_blank=True)


class JobFileAttachSerializer(serializers.Serializer):
    file_reference = serializers.UUIDField()
    file_role = serializers.ChoiceField(
        choices=FileRole.values, required=False, default="Artwork"
    )
