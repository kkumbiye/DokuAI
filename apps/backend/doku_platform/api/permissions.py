"""Server-side permission enforcement.

The UI is never the security boundary (ADR-028). Every business endpoint
declares the permission code it requires, and the check runs against the
verified business context of the request.
"""

from rest_framework.permissions import BasePermission

from doku_platform.api.exceptions import BusinessContextRequired, PermissionCodeDenied


class HasPermissionCode(BasePermission):
    """Enforce ``view.required_permission`` inside the active business."""

    def has_permission(self, request, view):
        code = getattr(view, "required_permission", None)
        if not code:
            return True

        context = getattr(request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()

        if getattr(request.user, "is_superuser", False):
            return True

        if not context.can(code):
            raise PermissionCodeDenied(details={"required_permission": code})
        return True


class IsBusinessMember(BasePermission):
    """Require only a verified business context, with no specific code."""

    def has_permission(self, request, view):
        if getattr(request, "doku_context", None) is None:
            raise BusinessContextRequired()
        return True
