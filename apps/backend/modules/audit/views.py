"""Audit API views: read-only access to audit events."""

from doku_platform.api.views import DokuReadOnlyViewSet
from modules.audit import selectors
from modules.audit.models import AuditEvent
from modules.audit.serializers import AuditEventFilterSerializer, AuditEventSerializer


class AuditEventViewSet(DokuReadOnlyViewSet):
    serializer_class = AuditEventSerializer
    required_permission = "audit.view"
    queryset = AuditEvent.objects.all()

    def get_queryset(self):
        filters = AuditEventFilterSerializer(data=self.request.query_params)
        filters.is_valid(raise_exception=True)
        return selectors.list_events(self.business, **filters.validated_data)
