"""Database foundations package.

Nothing is imported at package import time: Django imports app packages while
populating the app registry, so importing models here would run model class
creation before apps are ready. Import from ``doku_platform.database.models``
and ``doku_platform.database.sequences`` explicitly instead.
"""

__all__ = [
    "BusinessScopedModel",
    "StatusModel",
    "TimeStampedModel",
    "UUIDModel",
    "next_reference",
]


def __getattr__(name):
    if name in {"BusinessScopedModel", "StatusModel", "TimeStampedModel", "UUIDModel"}:
        from doku_platform.database import models

        return getattr(models, name)
    if name == "next_reference":
        from doku_platform.database.sequences import next_reference

        return next_reference
    raise AttributeError(name)
