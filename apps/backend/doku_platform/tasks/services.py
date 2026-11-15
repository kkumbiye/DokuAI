"""Durable background task state.

V1 has no message broker (ADR-0xx transactional outbox only), so long-running
work is represented by a row in ``background_tasks``. A worker command claims
pending rows; the desktop polls this API for progress. Requests never block on
the work itself.
"""

from django.db import transaction

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.database.models import BackgroundTask

TERMINAL_STATUSES = {
    BackgroundTask.STATUS_SUCCEEDED,
    BackgroundTask.STATUS_FAILED,
    BackgroundTask.STATUS_CANCELLED,
}


def submit(*, business, task_type, payload=None, actor=None, max_retries=3) -> BackgroundTask:
    return BackgroundTask.objects.create(
        business=business,
        task_type=task_type,
        payload=payload or {},
        requested_by=actor,
        max_retries=max_retries,
    )


def cancel(task: BackgroundTask, *, actor=None) -> BackgroundTask:
    if task.task_status in TERMINAL_STATUSES:
        raise DokuAPIError(
            "This task has already finished and cannot be cancelled.",
            code=ErrorCode.CONFLICT,
            status_code=409,
        )
    with transaction.atomic():
        task.task_status = BackgroundTask.STATUS_CANCELLED
        from django.utils import timezone

        task.completed_at = timezone.now()
        task.save(update_fields=["task_status", "completed_at"])
    return task


def claim_next(*, task_type=None) -> BackgroundTask | None:
    """Mark the oldest pending task as running. Returns ``None`` when idle."""
    with transaction.atomic():
        queryset = BackgroundTask.objects.select_for_update().filter(
            task_status=BackgroundTask.STATUS_PENDING
        )
        if task_type:
            queryset = queryset.filter(task_type=task_type)
        task = queryset.order_by("created_at").first()
        if task is None:
            return None
        from django.utils import timezone

        task.task_status = BackgroundTask.STATUS_RUNNING
        task.started_at = timezone.now()
        task.save(update_fields=["task_status", "started_at"])
    return task


def finish(task: BackgroundTask, *, error: str = "") -> BackgroundTask:
    from django.utils import timezone

    task.task_status = BackgroundTask.STATUS_FAILED if error else BackgroundTask.STATUS_SUCCEEDED
    task.error_message = error
    task.completed_at = timezone.now()
    if error:
        task.retry_count += 1
    task.save(update_fields=["task_status", "error_message", "completed_at", "retry_count"])
    return task
