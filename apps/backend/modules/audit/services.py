"""Audit services. Every module records significant actions through here."""

import uuid

from django.db import transaction

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from modules.audit.models import AuditEvent


def _business_id(business):
    if business is None:
        return None
    return getattr(business, "id", business)


def _actor_id(actor):
    if actor is None:
        return None
    value = getattr(actor, "id", actor)
    if isinstance(value, uuid.UUID):
        return value
    try:
        return uuid.UUID(str(value))
    except (TypeError, ValueError):
        return None


def _request_correlation_id() -> str:
    from doku_platform.monitoring.context import get_request_id

    correlation = get_request_id()
    return str(correlation) if correlation else ""


@transaction.atomic
def record_event(
    *,
    action_code,
    entity_type,
    entity_id,
    business=None,
    actor=None,
    actor_type="human",
    outcome="success",
    metadata=None,
    correlation_id=None,
) -> AuditEvent:
    """Append an immutable audit event.

    Never pass passwords, tokens or other secrets in ``metadata``.
    """
    action_code = (action_code or "").strip()
    entity_type = (entity_type or "").strip()
    if not action_code or not entity_type:
        raise DokuAPIError(
            "An audit event needs an action code and an entity type.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )

    allowed_actor_types = {choice for choice, _ in AuditEvent.ActorType.choices}
    if actor_type not in allowed_actor_types:
        raise DokuAPIError(
            "Invalid audit actor type.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"actor_type": actor_type, "allowed": sorted(allowed_actor_types)},
        )

    allowed_outcomes = {choice for choice, _ in AuditEvent.Outcome.choices}
    if outcome not in allowed_outcomes:
        raise DokuAPIError(
            "Invalid audit outcome.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"outcome": outcome, "allowed": sorted(allowed_outcomes)},
        )

    if metadata is None:
        metadata = {}
    if not isinstance(metadata, dict):
        raise DokuAPIError(
            "Audit metadata must be an object.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )

    return AuditEvent.objects.create(
        business_id=_business_id(business),
        actor_type=actor_type,
        actor_id=_actor_id(actor),
        actor=actor if hasattr(actor, "pk") else None,
        action_code=action_code,
        entity_type=entity_type,
        entity_id=entity_id,
        outcome=outcome,
        correlation_id=(correlation_id or _request_correlation_id())[:64],
        metadata=metadata,
    )
