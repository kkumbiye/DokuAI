"""Authority: business-context resolution and approval decisions.

The Authority module is the only place that decides whether a user may act in a
business context (ADR-029) and whether an action needs approval (ADR-039).
"""

from django.utils import timezone

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.business_context import BusinessContext
from modules.identity import selectors as identity_selectors
from modules.identity.models import ApprovalRecord, ApprovalRule
from modules.organisation import selectors as organisation_selectors


def resolve_business_context(user, business_id, branch_id=None):
    """Return a verified ``BusinessContext`` or ``None``.

    A header is never trusted on its own: membership, business status, branch
    ownership and role assignments are all checked here.
    """
    if user is None or not getattr(user, "is_authenticated", False) or not user.is_active:
        return None

    membership = identity_selectors.active_membership(business_id, user)
    if membership is None:
        return None
    if membership.business.status != "active":
        return None

    if branch_id is not None:
        if not organisation_selectors.branch_belongs_to(business_id, branch_id):
            return None

    permissions = identity_selectors.effective_permission_codes(membership, branch_id)
    if user.is_superuser:
        from modules.identity.permissions_catalogue import all_permission_codes

        permissions = set(all_permission_codes())

    return BusinessContext(
        business_id=membership.business_id,
        branch_id=branch_id,
        user_id=user.id,
        membership_id=membership.id,
        permissions=frozenset(permissions),
    )


def matching_rule(*, business_id, action_code, amount=None):
    rules = ApprovalRule.objects.filter(
        business_id=business_id, action_code=action_code, status="active"
    )
    for rule in rules.order_by("minimum_amount"):
        if rule.minimum_amount is not None and (amount is None or amount < rule.minimum_amount):
            continue
        if rule.maximum_amount is not None and amount is not None and amount > rule.maximum_amount:
            continue
        return rule
    return None


def requires_approval(*, business_id, action_code, amount=None) -> bool:
    return matching_rule(business_id=business_id, action_code=action_code, amount=amount) is not None


def request_approval(*, business_id, action_code, entity_type, entity_id, requested_by, comments=""):
    rule = matching_rule(business_id=business_id, action_code=action_code)
    return ApprovalRecord.objects.create(
        business_id=business_id,
        action_code=action_code,
        entity_type=entity_type,
        entity_id=entity_id,
        requested_by=requested_by,
        comments=comments,
        decision=ApprovalRecord.DECISION_PENDING,
    ), rule


def decide(*, approval: ApprovalRecord, actor, decision, comments="", actor_permissions=frozenset()):
    if approval.decision != ApprovalRecord.DECISION_PENDING:
        raise DokuAPIError(
            "This approval has already been decided.",
            code=ErrorCode.CONFLICT,
            status_code=409,
            details={"decision": approval.decision},
        )
    if approval.requested_by_id == getattr(actor, "id", None):
        raise DokuAPIError(
            "You cannot decide your own approval request.",
            code=ErrorCode.INSUFFICIENT_PERMISSION,
            status_code=403,
        )
    rule = matching_rule(
        business_id=approval.business_id, action_code=approval.action_code
    )
    required = rule.required_permission if rule else "approvals.decide"
    if required not in actor_permissions and not getattr(actor, "is_superuser", False):
        raise DokuAPIError(
            "You do not have authority to decide this approval.",
            code=ErrorCode.INSUFFICIENT_PERMISSION,
            status_code=403,
            details={"required_permission": required},
        )
    approval.decision = decision
    approval.approved_by = actor
    approval.comments = comments or approval.comments
    approval.decided_at = timezone.now()
    approval.save(update_fields=["decision", "approved_by", "comments", "decided_at"])
    return approval
