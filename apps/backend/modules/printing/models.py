"""Printing domain models: jobs, specifications, quotations, production and QC."""

from django.db import models

from doku_platform.database.models import BusinessScopedModel, TimeStampedModel


class JobStatus(models.TextChoices):
    RECEIVED = "Received", "Received"
    QUOTATION_PENDING = "Quotation Pending", "Quotation Pending"
    AWAITING_APPROVAL = "Awaiting Customer Approval", "Awaiting Customer Approval"
    CONFIRMED = "Confirmed", "Confirmed"
    QUEUED = "Queued", "Queued"
    IN_PRODUCTION = "In Production", "In Production"
    QUALITY_CHECK = "Quality Check", "Quality Check"
    READY = "Ready for Collection", "Ready for Collection"
    COMPLETED = "Completed", "Completed"
    CANCELLED = "Cancelled", "Cancelled"

    @classmethod
    def transitions(cls) -> dict[str, set[str]]:
        return {
            cls.RECEIVED: {cls.QUOTATION_PENDING, cls.CANCELLED},
            cls.QUOTATION_PENDING: {cls.AWAITING_APPROVAL, cls.CANCELLED},
            cls.AWAITING_APPROVAL: {cls.CONFIRMED, cls.CANCELLED},
            cls.CONFIRMED: {cls.QUEUED, cls.CANCELLED},
            cls.QUEUED: {cls.IN_PRODUCTION, cls.CANCELLED},
            cls.IN_PRODUCTION: {cls.QUALITY_CHECK, cls.CANCELLED},
            cls.QUALITY_CHECK: {cls.IN_PRODUCTION, cls.READY},
            cls.READY: {cls.COMPLETED},
            cls.COMPLETED: set(),
            cls.CANCELLED: set(),
        }


class JobPriority(models.TextChoices):
    LOW = "Low", "Low"
    NORMAL = "Normal", "Normal"
    HIGH = "High", "High"
    URGENT = "Urgent", "Urgent"


class QuotationStatus(models.TextChoices):
    DRAFT = "Draft", "Draft"
    SENT = "Sent", "Sent"
    AWAITING_APPROVAL = "Awaiting Approval", "Awaiting Approval"
    APPROVED = "Approved", "Approved"
    REJECTED = "Rejected", "Rejected"
    EXPIRED = "Expired", "Expired"


class QualityResult(models.TextChoices):
    PASSED = "Passed", "Passed"
    FAILED = "Failed", "Failed"
    REWORK = "Passed with Rework", "Passed with Rework"


class FileRole(models.TextChoices):
    ARTWORK = "Artwork", "Artwork"
    REFERENCE = "Reference", "Reference"
    PROOF = "Proof", "Proof"
    OUTPUT = "Output", "Output"


class PrintingJob(BusinessScopedModel, TimeStampedModel):
    branch = models.ForeignKey(
        "organisation.Branch", on_delete=models.PROTECT, related_name="printing_jobs"
    )
    order = models.ForeignKey(
        "orders.Order", on_delete=models.SET_NULL, null=True, blank=True,
        related_name="printing_jobs",
    )
    customer = models.ForeignKey(
        "customers.Customer", on_delete=models.PROTECT, null=True, blank=True,
        related_name="printing_jobs",
    )
    job_number = models.CharField(max_length=32, unique=True, db_index=True)
    job_title = models.CharField(max_length=200)
    job_description = models.TextField(blank=True)
    job_status = models.CharField(
        max_length=32, choices=JobStatus.choices, default=JobStatus.RECEIVED,
        db_index=True,
    )
    priority = models.CharField(
        max_length=12, choices=JobPriority.choices, default=JobPriority.NORMAL,
        db_index=True,
    )
    received_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, related_name="printing_jobs_received"
    )
    assigned_to = models.ForeignKey(
        "identity.User", on_delete=models.SET_NULL, null=True, blank=True,
        related_name="printing_jobs_assigned",
    )
    received_at = models.DateTimeField()
    expected_completion_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "printing_jobs"
        ordering = ["-received_at"]
        indexes = [
            models.Index(fields=["business", "job_status"]),
            models.Index(fields=["business", "priority"]),
        ]

    def __str__(self) -> str:
        return f"{self.job_number}: {self.job_title} ({self.job_status})"


class PrintingSpecification(models.Model):
    job = models.OneToOneField(
        PrintingJob, on_delete=models.CASCADE, related_name="specification"
    )
    document_type = models.CharField(max_length=64, blank=True)
    paper_size = models.CharField(max_length=16, default="A4")
    paper_type = models.CharField(max_length=64, blank=True)
    colour_mode = models.CharField(
        max_length=8, choices=[("Colour", "Colour"), ("Mono", "Mono")], default="Colour"
    )
    orientation = models.CharField(
        max_length=12, choices=[("Portrait", "Portrait"), ("Landscape", "Landscape")],
        default="Portrait",
    )
    page_count = models.PositiveIntegerField(default=1)
    copies = models.PositiveIntegerField(default=1)
    finishing_type = models.CharField(max_length=64, blank=True)
    special_instructions = models.TextField(blank=True)

    class Meta:
        db_table = "printing_specifications"

    def __str__(self) -> str:
        return f"Spec for {self.job.job_number}"


class PrintingQuotation(BusinessScopedModel, TimeStampedModel):
    job = models.ForeignKey(
        PrintingJob, on_delete=models.CASCADE, related_name="quotations"
    )
    quotation_number = models.CharField(max_length=32, unique=True, db_index=True)
    subtotal = models.DecimalField(max_digits=18, decimal_places=2)
    discount = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=18, decimal_places=2)
    currency_code = models.CharField(max_length=3, default="PGK")
    quotation_status = models.CharField(
        max_length=24, choices=QuotationStatus.choices, default=QuotationStatus.DRAFT
    )
    prepared_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, related_name="quotations_prepared"
    )
    approved_by = models.ForeignKey(
        "identity.User", on_delete=models.PROTECT, null=True, blank=True,
        related_name="quotations_approved",
    )
    approved_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "printing_quotations"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.quotation_number} ({self.quotation_status})"


class PrintingProductionRecord(TimeStampedModel):
    job = models.ForeignKey(
        PrintingJob, on_delete=models.CASCADE, related_name="production_records"
    )
    production_status = models.CharField(max_length=32)
    assigned_to = models.ForeignKey(
        "identity.User", on_delete=models.SET_NULL, null=True, blank=True
    )
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        db_table = "printing_production_records"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.job.job_number} production ({self.production_status})"


class PrintingQualityCheck(TimeStampedModel):
    job = models.ForeignKey(
        PrintingJob, on_delete=models.CASCADE, related_name="quality_checks"
    )
    checked_by = models.ForeignKey("identity.User", on_delete=models.PROTECT)
    result = models.CharField(max_length=24, choices=QualityResult.choices)
    comments = models.TextField(blank=True)

    class Meta:
        db_table = "printing_quality_checks"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.job.job_number} QC: {self.result}"


class PrintingJobFile(TimeStampedModel):
    job = models.ForeignKey(PrintingJob, on_delete=models.CASCADE, related_name="job_files")
    file_reference = models.ForeignKey(
        "documents.FileReference", on_delete=models.PROTECT, related_name="printing_job_files"
    )
    file_role = models.CharField(max_length=16, choices=FileRole.choices,
                                 default=FileRole.ARTWORK)
    uploaded_by = models.ForeignKey("identity.User", on_delete=models.PROTECT)

    class Meta:
        db_table = "printing_job_files"

    def __str__(self) -> str:
        return f"{self.job.job_number} file {self.file_reference_id[:8]}"
