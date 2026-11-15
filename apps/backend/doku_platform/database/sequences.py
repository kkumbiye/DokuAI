"""Sequence allocation for human-readable business references.

The database specification requires reference numbers that are separate from
UUID primary keys and generated in a concurrency-safe way. A dedicated
sequence row per (business, key, year) is locked and incremented inside the
caller's transaction.

The ``Sequence`` model itself lives in ``models`` so Django's migration
autodetector sees it as part of the ``platform_core`` app.
"""

from django.db import transaction
from django.utils import timezone

from doku_platform.database.models import Sequence

__all__ = ["Sequence", "next_reference"]


def next_reference(business, key: str, prefix: str, *, width: int = 6, year: int | None = None) -> str:
    """Allocate the next reference in the form ``PREFIX-YYYY-000001``.

    Must be called inside an atomic block. Uses a row lock so concurrent
    requests cannot receive the same number.
    """
    year = year or timezone.now().year
    with transaction.atomic():
        sequence, _ = Sequence.objects.select_for_update().get_or_create(
            business=business,
            key=key,
            year=year,
            defaults={"prefix": prefix},
        )
        sequence.last_value += 1
        sequence.save(update_fields=["last_value"])
    return f"{prefix}-{year}-{sequence.last_value:0{width}d}"
