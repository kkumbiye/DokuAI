"""
API Exception Handlers

Custom exception handlers for consistent error responses.
"""

import logging
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import IntegrityError

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Custom exception handler for consistent error responses.

    Returns standardized error format:
    {
        "error": {
            "code": "ERROR_CODE",
            "message": "Human readable message",
            "details": {}
        }
    }
    """
    # Call REST framework's default handler first
    response = exception_handler(exc, context)

    if response is not None:
        # Standardize response format
        error_data = {
            "error": {
                "code": get_error_code(exc, response),
                "message": get_error_message(exc, response),
                "details": get_error_details(exc, response),
            }
        }
        response.data = error_data
        return response

    # Handle unhandled exceptions
    logger.exception("Unhandled exception", exc_info=exc)

    return Response(
        {
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected error occurred",
                "details": {},
            }
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )


def get_error_code(exc, response):
    """Extract error code from exception."""
    if hasattr(exc, "default_code"):
        return exc.default_code.upper()
    if hasattr(exc, "code"):
        return exc.code.upper()
    return response.status_code


def get_error_message(exc, response):
    """Extract human-readable error message."""
    if hasattr(exc, "detail"):
        detail = exc.detail
        if isinstance(detail, dict):
            # Validation errors
            messages = []
            for field, errors in detail.items():
                if isinstance(errors, list):
                    messages.append(f"{field}: {', '.join(str(e) for e in errors)}")
                else:
                    messages.append(f"{field}: {errors}")
            return "; ".join(messages)
        elif isinstance(detail, list):
            return "; ".join(str(d) for d in detail)
        return str(detail)
    return "An error occurred"


def get_error_details(exc, response):
    """Extract error details."""
    if hasattr(exc, "detail") and isinstance(exc.detail, dict):
        return exc.detail
    return {}


# Error view functions for Django URL handlers
def bad_request(request, exception=None):
    """400 Bad Request handler."""
    return Response(
        {
            "error": {
                "code": "BAD_REQUEST",
                "message": "Invalid request",
                "details": {},
            }
        },
        status=status.HTTP_400_BAD_REQUEST,
    )


def permission_denied(request, exception=None):
    """403 Permission Denied handler."""
    return Response(
        {
            "error": {
                "code": "PERMISSION_DENIED",
                "message": "You do not have permission to access this resource",
                "details": {},
            }
        },
        status=status.HTTP_403_FORBIDDEN,
    )


def not_found(request, exception=None):
    """404 Not Found handler."""
    return Response(
        {
            "error": {
                "code": "NOT_FOUND",
                "message": "The requested resource was not found",
                "details": {},
            }
        },
        status=status.HTTP_404_NOT_FOUND,
    )


def server_error(request):
    """500 Server Error handler."""
    logger.error("Server error", exc_info=True)
    return Response(
        {
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": "An internal server error occurred",
                "details": {},
            }
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )


# Custom exception classes
class DokuAPIException(Exception):
    """Base exception for Doku API errors."""

    def __init__(self, message: str, code: str = "API_ERROR", details: dict = None, status_code: int = 400):
        self.message = message
        self.code = code
        self.details = details or {}
        self.status_code = status_code
        super().__init__(message)


class ValidationError(DokuAPIException):
    """Validation error."""

    def __init__(self, message: str, details: dict = None):
        super().__init__(message, "VALIDATION_ERROR", details, 400)


class NotFoundError(DokuAPIException):
    """Resource not found."""

    def __init__(self, resource: str, identifier: str = None):
        msg = f"{resource} not found"
        if identifier:
            msg += f" (id: {identifier})"
        super().__init__(msg, "NOT_FOUND", {"resource": resource, "identifier": identifier}, 404)


class PermissionError(DokuAPIException):
    """Permission denied."""

    def __init__(self, message: str = "Permission denied", details: dict = None):
        super().__init__(message, "PERMISSION_DENIED", details, 403)


class ConflictError(DokuAPIException):
    """Resource conflict."""

    def __init__(self, message: str, details: dict = None):
        super().__init__(message, "CONFLICT", details, 409)


class BusinessLogicError(DokuAPIException):
    """Business logic error."""

    def __init__(self, message: str, code: str = "BUSINESS_LOGIC_ERROR", details: dict = None):
        super().__init__(message, code, details, 400)