"""Administration service tests."""

import pytest

from doku_platform.api.exceptions import DokuAPIError
from modules.administration import services
from modules.administration.models import ChecklistItem, Task
from modules.identity.models import User
from modules.organisation.models import Business

pytestmark = pytest.mark.django_db


@pytest.fixture
def business():
    return Business.objects.create(name="Doku Stationery")


@pytest.fixture
def user():
    return User.objects.create_user(
        username="clerk", email="clerk@example.com", password="secret-pass-123"
    )


def test_task_lifecycle_completes_and_records_timestamp(business, user):
    task = services.create_task(
        business=business,
        title="Check paper stock",
        description="Confirm reams before the school order.",
        created_by=user,
    )
    assert task.status == Task.Status.OPEN
    assert task.priority == Task.Priority.NORMAL

    assigned = services.assign_task(task, user, actor=user)
    assert assigned.assigned_to_id == user.id

    completed = services.complete_task(task, actor=user)
    assert completed.status == Task.Status.COMPLETED
    assert completed.completed_at is not None

    task.refresh_from_db()
    assert task.status == Task.Status.COMPLETED

    with pytest.raises(DokuAPIError):
        services.complete_task(task, actor=user)


def test_update_task_rejects_unknown_priority(business, user):
    task = services.create_task(business=business, title="Till float", created_by=user)

    with pytest.raises(DokuAPIError):
        services.update_task(task, priority="immediate")


def test_checklist_items_are_ordered_and_toggle(business, user):
    checklist = services.create_checklist(
        business=business, name="Print quality check", created_by=user
    )
    first = services.add_checklist_item(checklist=checklist, title="Check toner")
    second = services.add_checklist_item(checklist=checklist, title="Test sheet")

    assert (first.position, second.position) == (1, 2)
    assert list(ChecklistItem.objects.filter(checklist=checklist)) == [first, second]

    toggled = services.toggle_checklist_item(first)
    assert toggled.is_completed is True

    toggled = services.toggle_checklist_item(toggled, is_completed=False)
    assert toggled.is_completed is False
