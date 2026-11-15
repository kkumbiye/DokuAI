"""Base view classes that keep views thin and business-scoped."""

from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet

from doku_platform.api.exceptions import BusinessContextRequired
from doku_platform.api.permissions import HasPermissionCode
from doku_platform.business_context.middleware import resolve_for_request


class DokuMixin:
    """Shared helpers for Doku API views."""

    required_permission: str | None = None
    permission_map: dict[str, str] = {}

    def get_permissions(self):
        action = getattr(self, "action", None)
        if action in self.permission_map:
            self.required_permission = self.permission_map[action]
        return [IsAuthenticated(), HasPermissionCode()]

    def initial(self, request, *args, **kwargs):
        """Authenticate, then resolve the business context from headers.

        JWT authentication happens inside DRF (not Django middleware), so the
        context cannot be resolved in middleware alone.  Touching
        ``request.user`` performs DRF authentication early; the context must
        exist *before* ``super().initial()`` runs the permission checks.
        """
        request.user  # noqa: B018 - triggers DRF authentication eagerly
        resolve_for_request(request)
        super().initial(request, *args, **kwargs)

    @property
    def business_context(self):
        context = getattr(self.request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()
        return context

    @property
    def business(self):
        return self.business_context.business_id

    @property
    def branch_id(self):
        return self.business_context.branch_id

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["business_id"] = getattr(getattr(self.request, "doku_context", None), "business_id", None)
        context["branch_id"] = getattr(getattr(self.request, "doku_context", None), "branch_id", None)
        context["actor"] = self.request.user
        return context


class BusinessFilterMixin:
    """Restrict every queryset to the verified business."""

    business_field = "business_id"

    def get_queryset(self):
        queryset = super().get_queryset()
        context = getattr(self.request, "doku_context", None)
        if context is None:
            raise BusinessContextRequired()
        return queryset.filter(**{self.business_field: context.business_id})


class DokuViewSet(DokuMixin, BusinessFilterMixin, ModelViewSet):
    pass


class DokuReadOnlyViewSet(DokuMixin, BusinessFilterMixin, ReadOnlyModelViewSet):
    pass


class UnscopedViewSet(DokuMixin, ModelViewSet):
    """For resources scoped by another rule (e.g. own user, business list)."""
