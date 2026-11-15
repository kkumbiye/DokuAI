"""Request-scoped business context storage.

Services that must scope queries by business read the active context here
instead of threading it through every signature.
"""

from contextvars import ContextVar

_context: ContextVar = ContextVar("doku_business_context", default=None)


def get_current_context():
    return _context.get()


def set_current_context(value):
    return _context.set(value)


def reset_current_context(token) -> None:
    _context.reset(token)
