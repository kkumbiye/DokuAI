"""Small presentation filters used by the Doku web templates."""

from decimal import Decimal, InvalidOperation

from django import template

register = template.Library()

_SUCCESS = {
    "completed",
    "paid",
    "approved",
    "fulfilled",
    "posted",
    "fully received",
    "closed",
    "settled",
    "active",
    "reconciled",
    "applied",
    "passed",
    "connected",
    "in stock",
}
_WARNING = {
    "partially paid",
    "partially refunded",
    "partially received",
    "pending",
    "pending payment",
    "pending approval",
    "pending_approval",
    "submitted",
    "awaiting approval",
    "awaiting customer approval",
    "quotation pending",
    "unpaid",
    "open",
    "partial",
    "in_progress",
    "1",
}
_DANGER = {
    "cancelled",
    "rejected",
    "overdue",
    "refunded",
    "reversed",
    "failed",
    "written_off",
    "unavailable",
    "low stock",
}
_INFO = {
    "confirmed",
    "queued",
    "sent",
    "received",
    "in progress",
    "in production",
    "quality check",
    "ready",
    "ready for collection",
    "expected",
    "draft",
}


@register.filter
def status_tone(value):
    key = str(value or "").strip().lower()
    if key in _SUCCESS:
        return "success"
    if key in _WARNING:
        return "warning"
    if key in _DANGER:
        return "danger"
    if key in _INFO:
        return "info"
    return "neutral"


@register.filter
def money(value, currency=""):
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return value
    formatted = f"{amount:,.2f}"
    return f"{currency} {formatted}".strip()


@register.filter
def qty(value):
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return value
    text = f"{amount:,.3f}".rstrip("0").rstrip(".")
    return text or "0"


@register.filter
def can(workspace, code):
    """Template-safe permission check: ``{{ workspace|can:"sales.create" }}``."""
    return bool(workspace is not None and workspace.can(code))


@register.filter
def get_item(mapping, key):
    try:
        return mapping.get(key, "")
    except AttributeError:
        return ""
