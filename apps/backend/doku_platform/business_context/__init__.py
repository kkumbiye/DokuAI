"""Business context resolution and access to the active tenant."""

from dataclasses import dataclass, field
from uuid import UUID

from doku_platform.business_context.context import get_current_context, set_current_context

__all__ = ["BusinessContext", "get_current_context", "set_current_context"]


@dataclass(frozen=True)
class BusinessContext:
    """Resolved, verified business scope for one request."""

    business_id: UUID
    branch_id: UUID | None
    user_id: UUID | None
    membership_id: UUID | None
    permissions: frozenset[str] = field(default_factory=frozenset)

    def can(self, code: str) -> bool:
        return code in self.permissions
