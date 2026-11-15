"""Audit service tests: recording and immutability."""

from uuid import uuid4

import pytest

from doku_platform.api.exceptions import ImmutableRecord
from modules.audit import selectors, services
from modules.audit.models import AuditEvent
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


def test_record_event_captures_actor_and_business(business, user):
    entity_id = uuid4()

    event = services.record_event(
        action_code="sale.create",
        entity_type="sale",
        entity_id=entity_id,
        business=business,
        actor=user,
        metadata={"total": "120.00"},
        correlation_id="req-123",
    )

    assert event.business_id == business.id
    assert event.actor_id == user.id
    assert event.actor_type == AuditEvent.ActorType.HUMAN
    assert event.outcome == AuditEvent.Outcome.SUCCESS
    assert event.correlation_id == "req-123"
    assert event.metadata == {"total": "120.00"}
    assert event.event_timestamp is not None


def test_record_event_allows_system_events_without_business():
    event = services.record_event(
        action_code="system.backup",
        entity_type="system",
        entity_id=None,
        actor_type="system",
    )

    assert event.business_id is None
    assert event.actor_id is None


def test_audit_events_are_immutable(business, user):
    event = services.record_event(
        action_code="sale.create",
        entity_type="sale",
        entity_id=uuid4(),
        business=business,
        actor=user,
    )

    event.action_code = "sale.update"
    with pytest.raises(ImmutableRecord):
        event.save()

    with pytest.raises(ImmutableRecord):
        event.delete()


def test_selectors_filter_events(business, user):
    services.record_event(
        action_code="sale.create",
        entity_type="sale",
        entity_id=uuid4(),
        business=business,
        actor=user,
    )
    services.record_event(
        action_code="sale.cancel",
        entity_type="sale",
        entity_id=uuid4(),
        business=business,
        actor=user,
        outcome="failure",
    )

    assert selectors.list_events(business.id).count() == 2
    assert (
        selectors.list_events(business.id, action_code="sale.create").count() == 1
    )
    assert selectors.list_events(business.id, outcome="failure").count() == 1
    assert selectors.list_events(business.id, actor_type="system").count() == 0
