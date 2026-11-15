"""Idempotency records for consequential writes (payment creation).

A repeated ``Idempotency-Key`` must not create a second payment (API §20.5).
"""

from django.db import models

from doku_platform.database.models import UUIDModel


class IdempotencyRecord(UUIDModel):
    business = models.ForeignKey(
        "organisation.Business",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="+",
    )
    key = models.CharField(max_length=255)
    endpoint = models.CharField(max_length=255)
    request_hash = models.CharField(max_length=64)
    response_status = models.PositiveIntegerField(default=200)
    response_body = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        db_table = "idempotency_records"
        constraints = [
            models.UniqueConstraint(
                fields=["business", "key", "endpoint"], name="unique_idempotency_key_per_endpoint"
            )
        ]

    def __str__(self) -> str:
        return f"{self.endpoint}:{self.key}"
