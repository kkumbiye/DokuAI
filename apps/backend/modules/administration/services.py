"""Administration services. All task and checklist mutations go through here."""

from django.db import transaction
from django.utils import timezone

from doku_platform.api.exceptions import ConflictingState, DokuAPIError, ErrorCode
from doku_platform.workflow import ensure_transition
from modules.administration.models import Checklist, ChecklistItem, Task

#: Status moves a task may make. A completed or cancelled task is final.
TASK_TRANSITIONS: dict[str, set[str]] = {
    Task.Status.OPEN: {
        Task.Status.IN_PROGRESS,
        Task.Status.COMPLETED,
        Task.Status.CANCELLED,
    },
    Task.Status.IN_PROGRESS: {Task.Status.COMPLETED, Task.Status.CANCELLED},
    Task.Status.COMPLETED: set(),
    Task.Status.CANCELLED: set(),
}

TASK_FIELDS = {
    "title",
    "description",
    "assigned_to",
    "due_date",
    "priority",
    "status",
}


def _business_id(business):
    return getattr(business, "id", business)


def _validate_priority(priority: str) -> str:
    allowed = {choice for choice, _ in Task.Priority.choices}
    if priority not in allowed:
        raise DokuAPIError(
            "Invalid task priority.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"priority": priority, "allowed": sorted(allowed)},
        )
    return priority


def _validate_status(status: str) -> str:
    allowed = {choice for choice, _ in Task.Status.choices}
    if status not in allowed:
        raise DokuAPIError(
            "Invalid task status.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"status": status, "allowed": sorted(allowed)},
        )
    return status


@transaction.atomic
def create_task(
    *,
    business,
    title,
    description="",
    assigned_to=None,
    due_date=None,
    priority="normal",
    created_by=None,
    status=None,
) -> Task:
    title = (title or "").strip()
    if not title:
        raise DokuAPIError(
            "A task title is required.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    _validate_priority(priority)
    status = _validate_status(status or Task.Status.OPEN)
    task = Task.objects.create(
        business_id=_business_id(business),
        title=title,
        description=description or "",
        assigned_to=assigned_to,
        created_by=created_by,
        due_date=due_date,
        priority=priority,
        status=status,
        completed_at=timezone.now() if status == Task.Status.COMPLETED else None,
    )
    return task


@transaction.atomic
def update_task(task, **fields) -> Task:
    if fields.get("priority") is not None:
        _validate_priority(fields["priority"])
    if fields.get("status") is not None:
        new_status = _validate_status(fields["status"])
        if new_status != task.status:
            ensure_transition(task.status, new_status, TASK_TRANSITIONS)

    for key, value in fields.items():
        if key in TASK_FIELDS:
            setattr(task, key, value)

    if task.status == Task.Status.COMPLETED and task.completed_at is None:
        task.completed_at = timezone.now()
    if task.status != Task.Status.COMPLETED:
        task.completed_at = None

    task.save()
    return task


@transaction.atomic
def assign_task(task, user, actor=None) -> Task:
    if task.status in {Task.Status.COMPLETED, Task.Status.CANCELLED}:
        raise ConflictingState(
            message="A finished task cannot be reassigned.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"status": task.status},
        )
    task.assigned_to = user
    task.save(update_fields=["assigned_to", "updated_at"])
    return task


@transaction.atomic
def complete_task(task, actor=None) -> Task:
    ensure_transition(task.status, Task.Status.COMPLETED, TASK_TRANSITIONS)
    task.status = Task.Status.COMPLETED
    task.completed_at = timezone.now()
    task.save(update_fields=["status", "completed_at", "updated_at"])
    return task


@transaction.atomic
def create_checklist(
    *, business, name, description="", created_by=None, status=None
) -> Checklist:
    name = (name or "").strip()
    if not name:
        raise DokuAPIError(
            "A checklist name is required.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    fields = {}
    if status:
        fields["status"] = status
    return Checklist.objects.create(
        business_id=_business_id(business),
        name=name,
        description=description or "",
        created_by=created_by,
        **fields,
    )


@transaction.atomic
def update_checklist(checklist, **fields) -> Checklist:
    for key in ("name", "description", "status"):
        if fields.get(key) is not None:
            setattr(checklist, key, fields[key])
    checklist.save()
    return checklist


@transaction.atomic
def add_checklist_item(
    *, checklist, title, position=0, is_required=True
) -> ChecklistItem:
    title = (title or "").strip()
    if not title:
        raise DokuAPIError(
            "A checklist item title is required.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    if not position:
        last = checklist.items.order_by("-position").first()
        position = (last.position + 1) if last else 1
    return ChecklistItem.objects.create(
        checklist=checklist,
        title=title,
        position=position,
        is_required=is_required,
    )


@transaction.atomic
def toggle_checklist_item(item, is_completed=None) -> ChecklistItem:
    item.is_completed = (not item.is_completed) if is_completed is None else is_completed
    item.save(update_fields=["is_completed", "updated_at"])
    return item
