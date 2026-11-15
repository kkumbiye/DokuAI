"""Read-side queries for the printing module."""

from django.db.models import Count, Q

from modules.printing.models import (
    JobStatus,
    PrintingJob,
    PrintingQuotation,
)


def jobs_for(
    business,
    *,
    status=None,
    priority=None,
    assigned_to=None,
    customer=None,
    branch=None,
    search=None,
):
    queryset = PrintingJob.objects.filter(business=business).select_related(
        "branch", "customer", "received_by", "assigned_to", "order", "specification"
    ).prefetch_related("quotations", "job_files__file_reference")
    if status:
        queryset = queryset.filter(job_status=status)
    if priority:
        queryset = queryset.filter(priority=priority)
    if assigned_to:
        queryset = queryset.filter(assigned_to_id=assigned_to)
    if customer:
        queryset = queryset.filter(customer_id=customer)
    if branch:
        queryset = queryset.filter(branch_id=branch)
    if search:
        queryset = queryset.filter(
            Q(job_number__icontains=search) | Q(job_title__icontains=search)
        )
    return queryset


def get_job(business, pk) -> PrintingJob:
    return (
        PrintingJob.objects.filter(business=business, pk=pk)
        .select_related("branch", "customer", "received_by", "assigned_to", "order",
                        "specification")
        .prefetch_related("quotations", "job_files__file_reference",
                          "quality_checks", "production_records")
        .get()
    )


def quotations_for(business, *, job=None, status=None):
    queryset = PrintingQuotation.objects.filter(business=business).select_related(
        "job", "prepared_by", "approved_by"
    )
    if job:
        queryset = queryset.filter(job_id=job)
    if status:
        queryset = queryset.filter(quotation_status=status)
    return queryset


def job_board_summary(business):
    """Counts per status for the printing overview screen."""
    rows = (
        PrintingJob.objects.filter(business=business)
        .values("job_status")
        .annotate(count=Count("pk"))
    )
    return {row["job_status"]: row["count"] for row in rows}


def turnaround_summary(business, *, start_date=None, end_date=None):
    """Counts and average turnaround for completed jobs (avg returned as hours)."""
    from django.db.models import F
    from django.db.models.functions import Avg

    queryset = PrintingJob.objects.filter(
        business=business, job_status=JobStatus.COMPLETED,
        completed_at__isnull=False,
    )
    if start_date:
        queryset = queryset.filter(received_at__date__gte=start_date)
    if end_date:
        queryset = queryset.filter(received_at__date__lte=end_date)
    summary = queryset.aggregate(
        completed_jobs=Count("pk"),
        average_turnaround=Avg(F("completed_at") - F("received_at")),
    )
    average = summary.pop("average_turnaround", None)
    summary["average_turnaround_hours"] = (
        round(average.total_seconds() / 3600, 2) if average else None
    )
    return summary
