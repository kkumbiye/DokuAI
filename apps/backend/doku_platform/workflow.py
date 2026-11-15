"""Workflow guards.

Workflow rules are owned by the backend; a client cannot force an invalid
state (ADR-008, product rules BR-022/BR-023).
"""

from doku_platform.api.exceptions import ConflictingState, ErrorCode


def ensure_transition(current: str, new_status: str, allowed: dict[str, set[str]]) -> None:
    """Raise a 409 when a requested state change is not permitted."""
    permitted = allowed.get(current, set())
    if new_status not in permitted:
        raise ConflictingState(
            message=f"Cannot move from '{current}' to '{new_status}'.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"current_status": current, "requested_status": new_status},
        )


def ensure_status(value: str, allowed: set[str], field: str = "status") -> str:
    normalised = (value or "").strip()
    if normalised not in allowed:
        raise ConflictingState(
            message=f"Invalid {field}.",
            code=ErrorCode.INVALID_WORKFLOW_TRANSITION,
            details={"field": field, "value": normalised, "allowed": sorted(allowed)},
        )
    return normalised
