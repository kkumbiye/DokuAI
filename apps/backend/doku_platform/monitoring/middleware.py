"""Request correlation and diagnostic logging."""

import logging
import uuid

from doku_platform.monitoring.context import reset_request_id, set_request_id

logger = logging.getLogger("doku.request")

SENSITIVE_HEADERS = {"authorization", "cookie", "x-api-key", "idempotency-key"}


class RequestContextMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        incoming = request.META.get("HTTP_X_REQUEST_ID")
        try:
            request_id = uuid.UUID(str(incoming)) if incoming else uuid.uuid4()
        except (ValueError, TypeError):
            request_id = uuid.uuid4()

        request.request_id = request_id
        token = set_request_id(request_id)
        try:
            response = self.get_response(request)
        finally:
            reset_request_id(token)

        response["X-Request-ID"] = str(request_id)
        if request.path.startswith("/api/"):
            logger.info(
                "%s %s -> %s",
                request.method,
                request.path,
                getattr(response, "status_code", "-"),
            )
        return response
