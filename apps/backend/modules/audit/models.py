"""Audit domain: append-only trust records."""

from django.db import models
from django.utils import timezone

from doku_platform.api.exceptions import ImmutableRecord
from doku_platform.database.models import TimeStampedModel


class ActorUserReference(models.ForeignKey):
    """Link to a Doku user without claiming the ``actor_id`` attribute.

    ``AuditEvent.actor_id`` is the authoritative identifier for every actor
    type; this foreign key is a convenience relation used when the actor happens
    to be a Doku user, so it stores itself in ``actor_user_id``.
    """

    def get_attname(self):
        return "actor_user_id"


class AuditEvent(TimeStampedModel):
    """An immutable record of a significant action.

    System events (startup, scheduled work) have no business. Rows may be
    created but never updated or deleted.
    """

    class ActorType(models.TextChoices):
        HUMAN = "human", "Human"
        SYSTEM = "system", "System"
        AI = "ai", "AI"
        INTEGRATION = "integration", "Integration"

    class Outcome(models.TextChoices):
        SUCCESS = "success", "Success"
        FAILURE = "failure", "Failure"
        DENIED = "denied", "Denied"

    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.PROTECT,
        related_name="+",
        null=True,
        blank=True,
        db_index=True,
    )
    actor_type = models.CharField(
        max_length=20, choices=ActorType.choices, default=ActorType.HUMAN
    )
    actor_id = models.UUIDField(null=True, blank=True)
    actor = ActorUserReference(
        "identity.User",
        on_delete=models.SET_NULL,
        related_name="audit_events",
        null=True,
        blank=True,
    )
    action_code = models.CharField(max_length=100, db_index=True)
    entity_type = models.CharField(max_length=64, db_index=True)
    entity_id = models.UUIDField(null=True, blank=True, db_index=True)
    outcome = models.CharField(
        max_length=20, choices=Outcome.choices, default=Outcome.SUCCESS, db_index=True
    )
    event_timestamp = models.DateTimeField(default=timezone.now, db_index=True)
    correlation_id = models.CharField(max_length=64, blank=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "audit_events"
        ordering = ["-event_timestamp"]

    def __str__(self) -> str:
        return f"{self.action_code} {self.entity_type}"

    def save(self, *args, **kwargs):
        if not self._state.adding:
            raise ImmutableRecord(message="Audit events cannot be modified.")
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise ImmutableRecord(message="Audit events cannot be deleted.")
