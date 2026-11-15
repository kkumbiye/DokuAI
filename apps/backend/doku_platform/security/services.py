"""Idempotent request handling for consequential operations."""

import hashlib
import json

from django.db import IntegrityError, transaction

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.security.models import IdempotencyRecord


def request_fingerprint(payload) -> str:
    canonical = json.dumps(payload, sort_keys=True, default=str, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def get_key(request) -> str | None:
    from django.conf import settings

    return request.META.get(settings.DOKU_IDEMPOTENCY_HEADER) or None


def cached_response(business_id, key: str, endpoint: str):
    if not key:
        return None
    record = IdempotencyRecord.objects.filter(
        business_id=business_id, key=key, endpoint=endpoint
    ).first()
    if record is None:
        return None
    return record.response_status, record.response_body


def store_response(business_id, key: str, endpoint: str, payload, status_code: int, body) -> None:
    if not key:
        return
    try:
        with transaction.atomic():
            IdempotencyRecord.objects.create(
                business_id=business_id,
                key=key,
                endpoint=endpoint,
                request_hash=request_fingerprint(payload),
                response_status=status_code,
                response_body=body if isinstance(body, (dict, list)) else {"detail": str(body)},
            )
    except IntegrityError:
        # Concurrent duplicate: the first writer wins, which is the correct
        # behaviour for an idempotent operation.
        return


def reject_conflicting_reuse(business_id, key: str, endpoint: str, payload) -> None:
    """Reject reuse of a key with a different request body."""
    if not key:
        return
    record = IdempotencyRecord.objects.filter(
        business_id=business_id, key=key, endpoint=endpoint
    ).first()
    if record and record.request_hash != request_fingerprint(payload):
        raise DokuAPIError(
            message="This idempotency key was already used with different request data.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
        )
