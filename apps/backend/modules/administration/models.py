"""Administration domain: tasks and checklists."""

from django.db import models

from doku_platform.database.models import (
    BusinessScopedModel,
    StatusModel,
    TimeStampedModel,
)


class Task(BusinessScopedModel):
    """An operational task owned by a business and optionally assigned."""

    class Priority(models.TextChoices):
        LOW = "low", "Low"
        NORMAL = "normal", "Normal"
        HIGH = "high", "High"
        URGENT = "urgent", "Urgent"

    class Status(models.TextChoices):
        OPEN = "open", "Open"
        IN_PROGRESS = "in_progress", "In progress"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    assigned_to = models.ForeignKey(
        "identity.User",
        on_delete=models.SET_NULL,
        related_name="assigned_tasks",
        null=True,
        blank=True,
    )
    created_by = models.ForeignKey(
        "identity.User",
        on_delete=models.SET_NULL,
        related_name="tasks_created",
        null=True,
        blank=True,
    )
    due_date = models.DateField(null=True, blank=True, db_index=True)
    priority = models.CharField(
        max_length=16, choices=Priority.choices, default=Priority.NORMAL, db_index=True
    )
    status = models.CharField(
        max_length=32, choices=Status.choices, default=Status.OPEN, db_index=True
    )
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "tasks"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.title


class Checklist(BusinessScopedModel, StatusModel):
    """A reusable checklist, for example a printing quality check."""

    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(
        "identity.User",
        on_delete=models.SET_NULL,
        related_name="checklists_created",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "checklists"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class ChecklistItem(TimeStampedModel):
    """An ordered entry inside a checklist."""

    checklist = models.ForeignKey(
        Checklist, on_delete=models.CASCADE, related_name="items"
    )
    title = models.CharField(max_length=200)
    position = models.PositiveIntegerField(default=0)
    is_required = models.BooleanField(default=True)
    is_completed = models.BooleanField(default=False)

    class Meta:
        db_table = "checklist_items"
        ordering = ["position"]

    def __str__(self) -> str:
        return self.title
