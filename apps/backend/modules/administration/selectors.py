"""Read-side queries for the administration domain."""

from modules.administration.models import Checklist, Task


def tasks_for_business(business_id, *, status=None, assigned_to=None):
    queryset = Task.objects.filter(business_id=business_id).select_related(
        "assigned_to", "created_by"
    )
    if status:
        queryset = queryset.filter(status=status)
    if assigned_to is not None:
        queryset = queryset.filter(assigned_to=assigned_to)
    return queryset.order_by("-created_at")


def tasks_for_user(business_id, user_id):
    return tasks_for_business(business_id, assigned_to=user_id)


def get_task(business_id, task_id):
    return Task.objects.filter(business_id=business_id, pk=task_id).first()


def checklists_for_business(business_id):
    return (
        Checklist.objects.filter(business_id=business_id)
        .prefetch_related("items")
        .order_by("name")
    )


def checklist_items(checklist):
    return checklist.items.order_by("position")
