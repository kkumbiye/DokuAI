"""
Request Manager

Manages API request queue, deduplication, and cancellation.
"""

import asyncio
from typing import Dict, Any, Optional, Callable, Awaitable
from dataclasses import dataclass, field
from kivy import Logger


@dataclass
class PendingRequest:
    """A pending API request."""
    key: str
    coro: Awaitable
    future: asyncio.Future
    cancel_on_duplicate: bool = True


class RequestManager:
    """
    Manages API requests to prevent duplicates and handle cancellation.

    Features:
    - Request deduplication by key
    - Request cancellation
    - Pending request tracking
    - Automatic cleanup
    """

    def __init__(self):
        self._pending: Dict[str, PendingRequest] = {}
        self._lock = asyncio.Lock()

    async def execute(
        self,
        key: str,
        coro_factory: Callable[[], Awaitable],
        *,
        cancel_on_duplicate: bool = True,
    ) -> Any:
        """
        Execute a request with deduplication.

        Args:
            key: Unique key for this request type (e.g., "customers.list")
            coro_factory: Factory function that returns the coroutine
            cancel_on_duplicate: If True, cancel existing request with same key

        Returns:
            Result of the coroutine
        """
        async with self._lock:
            # Check for existing request
            if key in self._pending:
                existing = self._pending[key]
                if cancel_on_duplicate and existing.cancel_on_duplicate:
                    # Cancel existing
                    existing.future.cancel()
                    Logger.debug(f"RequestManager: Cancelled duplicate request: {key}")
                else:
                    # Wait for existing
                    Logger.debug(f"RequestManager: Waiting for existing request: {key}")
                    return await existing.future

            # Create new request
            future = asyncio.Future()
            pending = PendingRequest(
                key=key,
                coro=coro_factory(),
                future=future,
                cancel_on_duplicate=cancel_on_duplicate,
            )
            self._pending[key] = pending

        try:
            # Execute the coroutine
            result = await pending.coro
            future.set_result(result)
            return result
        except asyncio.CancelledError:
            future.set_exception(asyncio.CancelledError())
            raise
        except Exception as e:
            future.set_exception(e)
            raise
        finally:
            async with self._lock:
                self._pending.pop(key, None)

    def cancel(self, key: str) -> bool:
        """Cancel a pending request by key."""
        pending = self._pending.get(key)
        if pending:
            pending.future.cancel()
            Logger.debug(f"RequestManager: Cancelled request: {key}")
            return True
        return False

    def cancel_all(self) -> int:
        """Cancel all pending requests."""
        count = 0
        for pending in self._pending.values():
            pending.future.cancel()
            count += 1
        self._pending.clear()
        Logger.debug(f"RequestManager: Cancelled all {count} requests")
        return count

    def is_pending(self, key: str) -> bool:
        """Check if a request is pending."""
        return key in self._pending

    def get_pending_keys(self) -> list[str]:
        """Get all pending request keys."""
        return list(self._pending.keys())

    def get_pending_count(self) -> int:
        """Get number of pending requests."""
        return len(self._pending)