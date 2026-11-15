"""Middleware that resolves and verifies the active business/branch.

The client always states intent through headers, but the server verifies
membership and branch access itself (ADR-029). A header alone never grants
access.
"""

import logging
from uuid import UUID

from django.conf import settings

logger = logging.getLogger("doku.business_context")


def _parse_uuid(raw: str | None):
    if not raw:
        return None
    try:
        return UUID(str(raw))
    except (ValueError, AttributeError, TypeError):
        return None


class BusinessContextMiddleware:
    """Attach ``request.doku_context`` when the request carries a valid scope.

    Invalid or unauthorised context is *not* silently downgraded: the request
    proceeds without context and business-scoped endpoints reject it.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.doku_context = None
        request.doku_business_header_invalid = False

        # Resolve eagerly when the user is already authenticated (session
        # auth).  With JWT the user is still anonymous here; DRF calls
        # ``resolve_for_request`` again from ``DokuMixin.initial`` after
        # authentication completes.
        user = getattr(request, "user", None)
        if user is not None and user.is_authenticated:
            resolve_for_request(request)

        try:
            response = self.get_response(request)
        finally:
            from doku_platform.business_context.context import reset_current_context

            token = getattr(request, "doku_context_token", None)
            if token is not None:
                reset_current_context(token)
                request.doku_context_token = None
        return response


def resolve_for_request(request):
    """Parse scope headers and attach the verified context to ``request``.

    Safe to call multiple times per request (middleware + DRF initial);
    returns the context or ``None``.  Invalid or unauthorised context is not
    silently downgraded — the request simply carries no context and
    business-scoped endpoints reject it.
    """
    from modules.authority.selectors import resolve_business_context

    raw_business = request.META.get(settings.DOKU_BUSINESS_HEADER)
    raw_branch = request.META.get(settings.DOKU_BRANCH_HEADER)
    business_id = _parse_uuid(raw_business)
    branch_id = _parse_uuid(raw_branch)

    if raw_business and business_id is None:
        request.doku_business_header_invalid = True
        return None
    if business_id is None:
        return None
    user = getattr(request, "user", None)
    if user is None or not user.is_authenticated:
        return None

    try:
        context = resolve_business_context(user, business_id, branch_id)
    except Exception:  # pragma: no cover - defensive, logged for diagnosis
        logger.exception("business context resolution failed")
        return None
    if context is None:
        request.doku_business_header_invalid = True
        return None

    from doku_platform.business_context.context import set_current_context

    request.doku_context = context
    request.doku_context_token = set_current_context(context)
    return context
