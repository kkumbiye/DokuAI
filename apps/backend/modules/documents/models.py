"""Document domain: file metadata in the database, bytes on disk."""

from django.db import models

from doku_platform.database.models import BusinessScopedModel, StatusModel


class FileReference(BusinessScopedModel, StatusModel):
    """Metadata pointing at a stored file. The bytes are never in the database."""

    original_filename = models.CharField(max_length=255)
    stored_filename = models.CharField(max_length=255)
    storage_key = models.CharField(max_length=512, unique=True)
    mime_type = models.CharField(max_length=128, blank=True)
    file_size = models.PositiveBigIntegerField(default=0)
    checksum = models.CharField(max_length=64)
    uploaded_by = models.ForeignKey(
        "identity.User",
        on_delete=models.SET_NULL,
        related_name="uploaded_file_references",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "file_references"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.original_filename


class Document(BusinessScopedModel, StatusModel):
    """A business document backed by exactly one stored file."""

    class Type(models.TextChoices):
        RECEIPT = "receipt", "Receipt"
        QUOTATION = "quotation", "Quotation"
        JOB_FILE = "job_file", "Job file"
        SUPPLIER_INVOICE = "supplier_invoice", "Supplier invoice"
        OTHER = "other", "Other"

    document_type = models.CharField(
        max_length=32, choices=Type.choices, default=Type.OTHER, db_index=True
    )
    title = models.CharField(max_length=255)
    file_reference = models.ForeignKey(
        FileReference, on_delete=models.PROTECT, related_name="documents"
    )
    related_entity_type = models.CharField(max_length=64, blank=True)
    related_entity_id = models.UUIDField(null=True, blank=True, db_index=True)
    created_by = models.ForeignKey(
        "identity.User",
        on_delete=models.SET_NULL,
        related_name="documents_created",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "documents"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.title
