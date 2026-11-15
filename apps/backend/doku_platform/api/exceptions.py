"""API error types and the global exception handler.

All error responses follow the API specification envelope::

    {"success": false,
     "error": {"code": "...", "message": "...", "details": {...}},
     "meta": {"request_id": "..."}}
"""

from django.core.exceptions import ObjectDoesNotExist
from rest_framework import exceptions, status
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler


class ErrorCode:
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INSUFFICIENT_PERMISSION = "INSUFFICIENT_PERMISSION"
    AUTHENTICATION_REQUIRED = "AUTHENTICATION_REQUIRED"
    NOT_FOUND = "NOT_FOUND"
    METHOD_NOT_ALLOWED = "METHOD_NOT_ALLOWED"
    CONFLICT = "CONFLICT"
    BUSINESS_CONTEXT_REQUIRED = "BUSINESS_CONTEXT_REQUIRED"
    BRANCH_CONTEXT_INVALID = "BRANCH_CONTEXT_INVALID"
    INSUFFICIENT_STOCK = "INSUFFICIENT_STOCK"
    INVALID_ORDER_STATUS = "INVALID_ORDER_STATUS"
    INVALID_WORKFLOW_TRANSITION = "INVALID_WORKFLOW_TRANSITION"
    APPROVAL_REQUIRED = "APPROVAL_REQUIRED"
    FINANCIAL_PERIOD_CLOSED = "FINANCIAL_PERIOD_CLOSED"
    UNBALANCED_JOURNAL = "UNBALANCED_JOURNAL"
    IMMUTABLE_RECORD = "IMMUTABLE_RECORD"
    DUPLICATE_REFERENCE = "DUPLICATE_REFERENCE"
    PAYMENT_ALREADY_PROCESSED = "PAYMENT_ALREADY_PROCESSED"
    FILE_REJECTED = "FILE_REJECTED"
    RATE_LIMITED = "RATE_LIMITED"
    INTERNAL_ERROR = "INTERNAL_ERROR"


class DokuAPIError(exceptions.APIException):
    """A domain error carrying an explicit API error code."""

    status_code = status.HTTP_400_BAD_REQUEST
    default_code = ErrorCode.VALIDATION_ERROR
    default_detail = "The request could not be completed."

    def __init__(self, message=None, code=None, status_code=None, details=None):
        self.api_code = code or self.default_code
        if status_code is not None:
            self.status_code = status_code
        self.details = details
        super().__init__(message or self.default_detail)

    def as_payload(self) -> dict:
        payload = {
            "code": self.api_code,
            "message": str(self.detail),
        }
        if self.details:
            payload["details"] = self.details
        return payload


class BusinessContextRequired(DokuAPIError):
    status_code = status.HTTP_400_BAD_REQUEST
    default_code = ErrorCode.BUSINESS_CONTEXT_REQUIRED
    default_detail = "A valid business context is required for this request."


class PermissionCodeDenied(DokuAPIError):
    status_code = status.HTTP_403_FORBIDDEN
    default_code = ErrorCode.INSUFFICIENT_PERMISSION
    default_detail = "You do not have permission to perform this action."


class ConflictingState(DokuAPIError):
    status_code = status.HTTP_409_CONFLICT
    default_code = ErrorCode.CONFLICT
    default_detail = "The record is not in a state that permits this action."


class ImmutableRecord(DokuAPIError):
    status_code = status.HTTP_409_CONFLICT
    default_code = ErrorCode.IMMUTABLE_RECORD
    default_detail = "Posted records cannot be modified."


def _request_id(request) -> str | None:
    value = getattr(request, "request_id", None)
    return str(value) if value else None


def _envelope(code: str, message: str, request, details=None, status_code=400) -> Response:
    error = {"code": code, "message": message}
    if details:
        error["details"] = details
    return Response(
        {"success": False, "error": error, "meta": {"request_id": _request_id(request)}},
        status=status_code,
    )


def doku_exception_handler(exc, context):
    request = context.get("request")
    response = drf_exception_handler(exc, context)

    if isinstance(exc, DokuAPIError):
        return _envelope(
            exc.api_code,
            str(exc.detail),
            request,
            details=exc.details,
            status_code=exc.status_code,
        )

    if isinstance(exc, ObjectDoesNotExist):
        return _envelope(ErrorCode.NOT_FOUND, "The requested record was not found.", request, status_code=404)

    if response is None:
        return None

    if isinstance(exc, exceptions.ValidationError):
        indicator = exc.get_codes() if hasattr(exc, "get_codes") else None
        code = ErrorCode.VALIDATION_ERROR
        if isinstance(indicator, dict) and "idempotency_key" in indicator:
            code = ErrorCode.DUPLICATE_REFERENCE
        return _envelope(
            code,
            "The submitted information is invalid.",
            request,
            details=response.data,
            status_code=response.status_code,
        )

    mapping = {
        exceptions.NotAuthenticated: (
            ErrorCode.AUTHENTICATION_REQUIRED, "Authentication credentials were not provided."),
        exceptions.AuthenticationFailed: (
            ErrorCode.AUTHENTICATION_REQUIRED, "Authentication failed."),
        exceptions.PermissionDenied: (
            ErrorCode.INSUFFICIENT_PERMISSION, "You do not have permission to perform this action."),
        exceptions.NotFound: (ErrorCode.NOT_FOUND, "The requested record was not found."),
        exceptions.MethodNotAllowed: (ErrorCode.METHOD_NOT_ALLOWED, "This method is not allowed."),
        exceptions.Throttled: (ErrorCode.RATE_LIMITED, "Too many requests. Try again later."),
    }

    for exc_type, (code, message) in mapping.items():
        if isinstance(exc, exc_type):
            return _envelope(code, message, request, details=response.data, status_code=response.status_code)

    return _envelope(
        ErrorCode.INTERNAL_ERROR,
        "The request could not be completed.",
        request,
        details=response.data,
        status_code=response.status_code,
    )
