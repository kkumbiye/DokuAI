"""Transactional outbox and domain event dispatch.

Lazy re-exports: this package is an installed app, so importing models here at
package import time would run before the app registry is ready.
"""

__all__ = ["emit", "dispatch_pending"]


def __getattr__(name):
    if name in {"emit", "dispatch_pending"}:
        from doku_platform.events import services

        return getattr(services, name)
    raise AttributeError(name)
