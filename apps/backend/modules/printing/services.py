"""Printing domain services: job lifecycle, quotations, production, QC, files."""

from django.db import transaction
from django.utils import timezone

from doku_platform.api.exceptions import ConflictingState, DokuAPIError, ErrorCode
from doku_platform.core.money import money
from doku_platform.database.sequences import next_reference
from doku_platform.events.services import emit
from doku_platform.workflow import ensure_transition
from modules.printing.models import (
    JobStatus,
    PrintingJob,
    PrintingJobFile,
    PrintingProductionRecord,
    PrintingQualityCheck,
    PrintingQuotation,
    QuotationStatus,
)

ZERO = 0


def _business(business):
    from modules.organisation.models import Business

    if isinstance(business, Business):
        return business
    return Business.objects.get(pk=business)


def _resolve_branch(business, branch):
    from modules.organisation.models import Branch

    if isinstance(branch, Branch):
        return branch
    return Branch.objects.get(pk=branch, business=business)


@transaction.atomic
def create_job(
    *,
    business,
    branch,
    received_by,
    job_title,
    job_description="",
    customer=None,
    order=None,
    priority="Normal",
    expected_completion_at=None,
    specification=None,
) -> PrintingJob:
    business_instance = _business(business)
    branch_instance = _resolve_branch(business_instance, branch)
    job = PrintingJob.objects.create(
        business=business_instance,
        branch=branch_instance,
        order=order,
        customer=customer,
        job_number=next_reference(business_instance, "printing_job", "JOB"),
        job_title=job_title,
        job_description=job_description or "",
        job_status=JobStatus.RECEIVED,
        priority=priority or "Normal",
        received_by=received_by,
        received_at=timezone.now(),
        expected_completion_at=expected_completion_at,
    )
    if specification:
        from modules.printing.models import PrintingSpecification

        PrintingSpecification.objects.create(job=job, **specification)
    emit(
        "printing.job_received",
        "printing_job",
        job.pk,
        {"job_number": job.job_number, "job_title": job.job_title},
        business=business_instance,
    )
    return job


@transaction.atomic
def update_job(job: PrintingJob, **fields) -> PrintingJob:
    """Update editable header fields; status is only changed via transition_job."""
    allowed = {"job_title", "job_description", "priority", "expected_completion_at",
               "assigned_to"}
    for key, value in fields.items():
        if key in allowed:
            setattr(job, key, value)
    job.save()
    return job


@transaction.atomic
def assign_job(job: PrintingJob, *, technician, actor) -> PrintingJob:
    job.assigned_to = technician
    job.save(update_fields=["assigned_to", "updated_at"])
    from modules.audit.services import record_event

    record_event(
        business=job.business,
        action_code="printing.assign",
        entity_type="printing_job",
        entity_id=job.pk,
        actor=actor,
        metadata={"job_number": job.job_number, "technician_id": str(technician.pk)},
    )
    return job


@transaction.atomic
def transition_job(job: PrintingJob, new_status: str, *, actor, notes: str = "") -> PrintingJob:
    ensure_transition(job.job_status, new_status, JobStatus.transitions())
    previous = job.job_status
    job.job_status = new_status
    update_fields = ["job_status", "updated_at"]

    if new_status == JobStatus.IN_PRODUCTION:
        PrintingProductionRecord.objects.create(
            job=job, production_status=new_status,
            assigned_to=job.assigned_to, started_at=timezone.now(), notes=notes or "",
        )
    elif new_status == JobStatus.QUALITY_CHECK:
        PrintingProductionRecord.objects.create(
            job=job, production_status=new_status,
            assigned_to=job.assigned_to, notes=notes or "",
        )
    elif new_status == JobStatus.COMPLETED:
        job.completed_at = timezone.now()
        update_fields.append("completed_at")
    job.save(update_fields=update_fields)
    emit(
        "printing.job_transitioned",
        "printing_job",
        job.pk,
        {"job_number": job.job_number, "previous_status": previous, "new_status": new_status},
        business=job.business,
    )
    return job


@transaction.atomic
def complete_job(job: PrintingJob, *, actor) -> PrintingJob:
    """Quality Check / Ready for Collection -> Completed; also advance a linked order to Ready."""
    if job.job_status == JobStatus.QUALITY_CHECK:
        transition_job(job, JobStatus.READY, actor=actor)
    transition_job(job, JobStatus.COMPLETED, actor=actor)
    if job.order is not None and job.order.order_status == "In Progress":
        from modules.orders.services import transition_order

        transition_order(job.order, "Ready", actor=actor, notes=f"Printing job {job.job_number} completed")
    emit(
        "printing.job_completed",
        "printing_job",
        job.pk,
        {"job_number": job.job_number},
        business=job.business,
    )
    return job


@transaction.atomic
def create_quotation(
    job: PrintingJob,
    *,
    subtotal,
    discount=ZERO,
    tax=ZERO,
    actor,
    notes: str = "",
) -> PrintingQuotation:
    if job.job_status not in {JobStatus.RECEIVED, JobStatus.QUOTATION_PENDING}:
        raise ConflictingState(
            "A quotation can only be prepared while the job is awaiting one.",
            details={"job_status": job.job_status},
        )
    subtotal = money(subtotal)
    discount = money(discount)
    tax = money(tax)
    total = money(subtotal - discount + tax)
    quotation = PrintingQuotation.objects.create(
        business=job.business,
        job=job,
        quotation_number=next_reference(job.business, "quotation", "QUO"),
        subtotal=subtotal,
        discount=discount,
        tax=tax,
        total=total,
        currency_code=job.business.default_currency,
        quotation_status=QuotationStatus.AWAITING_APPROVAL,
        prepared_by=actor,
        notes=notes or "",
    )
    if job.job_status == JobStatus.RECEIVED:
        transition_job(job, JobStatus.QUOTATION_PENDING, actor=actor,
                       notes="Quotation requested")
    transition_job(job, JobStatus.AWAITING_APPROVAL, actor=actor,
                   notes=f"Quotation {quotation.quotation_number}")
    return quotation


@transaction.atomic
def approve_quotation(quotation: PrintingQuotation, *, actor, decision: str = "Approved",
                      reason: str = "") -> PrintingQuotation:
    if quotation.quotation_status != QuotationStatus.AWAITING_APPROVAL:
        raise ConflictingState(
            "This quotation is not awaiting approval.",
            details={"quotation_status": quotation.quotation_status},
        )
    if decision not in {QuotationStatus.APPROVED, QuotationStatus.REJECTED}:
        raise DokuAPIError(
            "The quotation decision must be Approved or Rejected.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    quotation.quotation_status = decision
    quotation.approved_by = actor
    quotation.approved_at = timezone.now()
    quotation.save(update_fields=["quotation_status", "approved_by", "approved_at",
                                  "updated_at"])
    if decision == QuotationStatus.APPROVED:
        transition_job(quotation.job, JobStatus.CONFIRMED, actor=actor,
                       notes=f"Quotation {quotation.quotation_number} approved")
    else:
        transition_job(quotation.job, JobStatus.CANCELLED, actor=actor,
                       notes=reason or "Quotation rejected")
    from modules.audit.services import record_event

    record_event(
        business=quotation.business,
        action_code="printing.approve_quotation",
        entity_type="printing_quotation",
        entity_id=quotation.pk,
        actor=actor,
        metadata={"quotation_number": quotation.quotation_number, "decision": decision},
    )
    return quotation


@transaction.atomic
def add_quality_check(job: PrintingJob, *, actor, result: str, comments: str = "") -> PrintingQualityCheck:
    if job.job_status != JobStatus.QUALITY_CHECK:
        raise ConflictingState(
            "Quality checks are recorded while the job is in quality check.",
            details={"job_status": job.job_status},
        )
    check = PrintingQualityCheck.objects.create(
        job=job, checked_by=actor, result=result,
        comments=comments or "",
    )
    if result == "Failed":
        transition_job(job, JobStatus.IN_PRODUCTION, actor=actor, notes="QC failed")
    elif result == "Passed":
        transition_job(job, JobStatus.READY, actor=actor, notes="QC passed")
    return check


@transaction.atomic
def attach_file(job: PrintingJob, *, file_reference, actor, file_role: str = "Artwork") -> PrintingJobFile:
    return PrintingJobFile.objects.create(
        job=job, file_reference=file_reference,
        file_role=file_role, uploaded_by=actor,
    )
