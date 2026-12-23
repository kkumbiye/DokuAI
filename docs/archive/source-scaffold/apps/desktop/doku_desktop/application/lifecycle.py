"""
Application Lifecycle Management

Manages application lifecycle events and coordinates startup/shutdown.
"""

from typing import Callable, List
from kivy import Logger


class LifecycleManager:
    """
    Manages application lifecycle events.

    Allows registration of startup and shutdown callbacks
    for coordinated initialization and cleanup.
    """

    def __init__(self):
        self._startup_callbacks: List[Callable] = []
        self._shutdown_callbacks: List[Callable] = []
        self._initialized = False

    def register_startup(self, callback: Callable) -> None:
        """Register a callback to run during startup."""
        self._startup_callbacks.append(callback)
        Logger.debug(f"Lifecycle: Registered startup callback: {callback.__name__}")

    def register_shutdown(self, callback: Callable) -> None:
        """Register a callback to run during shutdown."""
        self._shutdown_callbacks.append(callback)
        Logger.debug(f"Lifecycle: Registered shutdown callback: {callback.__name__}")

    def run_startup(self) -> None:
        """Execute all registered startup callbacks."""
        if self._initialized:
            Logger.warning("Lifecycle: Startup already run, skipping")
            return

        Logger.info("Lifecycle: Running startup callbacks")
        for callback in self._startup_callbacks:
            try:
                callback()
                Logger.debug(f"Lifecycle: Startup callback completed: {callback.__name__}")
            except Exception as e:
                Logger.error(f"Lifecycle: Startup callback failed: {callback.__name__}: {e}")
                raise

        self._initialized = True
        Logger.info("Lifecycle: All startup callbacks completed")

    def run_shutdown(self) -> None:
        """Execute all registered shutdown callbacks."""
        Logger.info("Lifecycle: Running shutdown callbacks")

        # Run in reverse order (LIFO)
        for callback in reversed(self._shutdown_callbacks):
            try:
                callback()
                Logger.debug(f"Lifecycle: Shutdown callback completed: {callback.__name__}")
            except Exception as e:
                Logger.error(f"Lifecycle: Shutdown callback failed: {callback.__name__}: {e}")
                # Continue with other callbacks

        Logger.info("Lifecycle: All shutdown callbacks completed")


# Global lifecycle manager instance
lifecycle_manager = LifecycleManager()