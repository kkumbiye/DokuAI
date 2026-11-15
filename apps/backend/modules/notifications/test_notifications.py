"""Notification service tests."""

from types import SimpleNamespace
from uuid import uuid4

import pytest

from modules.identity.models import User
from modules.notifications import selectors, services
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


@pytest.fixture
def other_user():
    return User.objects.create_user(
        username="manager", email="manager@example.com", password="secret-pass-123"
    )


def test_notify_and_mark_read(business, user, other_user):
    notification = services.notify(
        business=business,
        title="New task assigned",
        message="Check the paper stock.",
        notification_type="task",
        recipient=user,
        source_type="task",
        source_id=uuid4(),
    )
    assert notification.is_read is False
    assert notification.read_at is None

    # A business-wide notification is visible to everyone; another user's is not.
    services.notify(business=business, title="Business closed", message="Holiday.")
    services.notify(business=business, title="Private", message="Only me.", recipient=other_user)

    visible = selectors.notifications_for_user(business.id, user)
    assert visible.count() == 2
    assert selectors.notifications_for_user(business.id, user, is_read=False).count() == 2

    read = services.mark_read(notification)
    assert read.is_read is True
    assert read.read_at is not None

    assert services.mark_all_read(business, user) == 1


def test_notify_low_stock_uses_product_reference(business):
    product = SimpleNamespace(id=uuid4(), name="A4 Paper 80gsm")

    notification = services.notify_low_stock(business, product, available=3)

    assert notification.notification_type == "low_stock"
    assert notification.priority == "high"
    assert notification.source_type == "product"
    assert notification.source_id == product.id
    assert "A4 Paper 80gsm" in notification.message
