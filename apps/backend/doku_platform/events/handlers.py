"""Event handler registry.

Modules register handlers for the events they consume. Handlers run inside
the dispatcher and must tolerate redelivery.
"""

from collections import defaultdict
from collections.abc import Callable

_handlers: dict[str, list[Callable]] = defaultdict(list)


def register(event_type: str, handler: Callable) -> Callable:
    _handlers[event_type].append(handler)
    return handler


def get_handlers(event_type: str) -> list[Callable]:
    return list(_handlers.get(event_type, []))


def clear() -> None:
    _handlers.clear()
