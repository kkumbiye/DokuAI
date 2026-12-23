"""
API Error Handler

Centralized error handling for API responses.
"""

from typing import Callable, Dict, Any, Optional
from kivy import Logger

from .api_client import ApiError


class ApiErrorHandler:
    """
    Handles API errors with user-friendly messages and recovery actions.
    """

    # Error code to user message mapping
    ERROR_MESSAGES = {
        400: "Invalid request. Please check your input.",
        401: "Your session has expired. Please log in again.",
        403: "You don't have permission to perform this action.",
        404: "The requested resource was not found.",
        408: "Request timed out. Please try again.",
        409: "A conflict occurred. The resource may have been modified.",
        422: "Validation failed. Please check your input.",
        429: "Too many requests. Please wait a moment.",
        500: "Server error. Please try again later.",
        502: "Service temporarily unavailable.",
        503: "Service unavailable. Please try again later.",
        504: "Gateway timeout. Please try again.",
    }

    # Error code to recovery action mapping
    RECOVERY_ACTIONS = {
        401: "relogin",
        403: "check_permissions",
        408: "retry",
        429: "wait_and_retry",
        500: "retry_later",
        502: "retry_later",
        503: "retry_later",
        504: "retry_later",
    }

    def __init__(self):
        self._handlers: Dict[int, Callable] = {}
        self._default_handler: Optional[Callable] = None

    def register_handler(self, status_code: int, handler: Callable) -> None:
        """Register a custom handler for a status code."""
        self._handlers[status_code] = handler

    def set_default_handler(self, handler: Callable) -> None:
        """Set default error handler."""
        self._default_handler = handler

    def handle(self, error: ApiError) -> Dict[str, Any]:
        """
        Handle an API error.

        Returns:
            Dict with user_message, recovery_action, and technical_details.
        """
        # Try custom handler
        if error.status_code in self._handlers:
            try:
                return self._handlers[error.status_code](error)
            except Exception as e:
                Logger.error(f"ErrorHandler: Custom handler failed for {error.status_code}: {e}")

        # Default handling
        user_message = self.ERROR_MESSAGES.get(
            error.status_code,
            f"An error occurred (code {error.status_code})"
        )

        recovery_action = self.RECOVERY_ACTIONS.get(error.status_code, "none")

        # Log error
        Logger.error(f"API Error {error.status_code}: {error.message}")

        return {
            "user_message": user_message,
            "recovery_action": recovery_action,
            "technical_details": {
                "status_code": error.status_code,
                "message": error.message,
                "details": error.details,
            },
        }

    def get_user_message(self, error: ApiError) -> str:
        """Get user-friendly error message."""
        return self.ERROR_MESSAGES.get(error.status_code, error.message)

    def get_recovery_action(self, error: ApiError) -> str:
        """Get recommended recovery action."""
        return self.RECOVERY_ACTIONS.get(error.status_code, "none")


# Global error handler instance
error_handler = ApiErrorHandler()