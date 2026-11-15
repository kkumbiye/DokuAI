"""Read-side queries for audit events."""

from modules.audit.models import AuditEvent


def list_events(
    business_id,
    *,
    action_code=None,
    entity_type=None,
    entity_id=None,
    actor_type=None,
    outcome=None,
    start_date=None,
    end_date=None,
):
    queryset = AuditEvent.objects.filter(business_id=business_id)
    if action_code:
        queryset = queryset.filter(action_code=action_code)
    if entity_type:
        queryset = queryset.filter(entity_type=entity_type)
    if entity_id:
        queryset = queryset.filter(entity_id=entity_id)
    if actor_type:
        queryset = queryset.filter(actor_type=actor_type)
    if outcome:
        queryset = queryset.filter(outcome=outcome)
    if start_date:
        queryset = queryset.filter(event_timestamp__date__gte=start_date)
    if end_date:
        queryset = queryset.filter(event_timestamp__date__lte=end_date)
    return queryset.select_related("actor").order_by("-event_timestamp")


def get_event(business_id, event_id):
    return AuditEvent.objects.filter(business_id=business_id, pk=event_id).first()
