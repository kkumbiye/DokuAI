"""
Workspace Registry

Registry for workspace definitions and metadata.
"""

from typing import Dict, Optional
from dataclasses import dataclass, field
from kivy import Logger


@dataclass
class WorkspaceInfo:
    """Workspace metadata."""
    workspace_id: str
    name: str
    description: str = ""
    icon: str = "view-dashboard"
    roles: list = field(default_factory=list)  # Roles that can access this workspace
    default: bool = False
    order: int = 0


class WorkspaceRegistry:
    """
    Registry for workspace definitions.

    Maintains metadata about available workspaces
    and their access control.
    """

    def __init__(self):
        self._workspaces: Dict[str, WorkspaceInfo] = {}

    def register(self, workspace_id: str, layout) -> None:
        """Register a workspace with default metadata."""
        if workspace_id not in self._workspaces:
            self._workspaces[workspace_id] = WorkspaceInfo(
                workspace_id=workspace_id,
                name=workspace_id.replace("_", " ").title(),
                description=f"{workspace_id} workspace",
            )
            Logger.debug(f"WorkspaceRegistry: Registered {workspace_id}")

    def register_with_info(self, info: WorkspaceInfo) -> None:
        """Register a workspace with custom metadata."""
        self._workspaces[info.workspace_id] = info
        Logger.debug(f"WorkspaceRegistry: Registered {info.workspace_id} with custom info")

    def get(self, workspace_id: str) -> Optional[WorkspaceInfo]:
        """Get workspace metadata."""
        return self._workspaces.get(workspace_id)

    def list_all(self) -> list[WorkspaceInfo]:
        """List all workspaces sorted by order."""
        return sorted(self._workspaces.values(), key=lambda w: w.order)

    def list_for_role(self, role: str) -> list[WorkspaceInfo]:
        """List workspaces accessible to a role."""
        return [
            w for w in self.list_all()
            if not w.roles or role in w.roles
        ]

    def get_default(self) -> Optional[WorkspaceInfo]:
        """Get the default workspace."""
        for w in self.list_all():
            if w.default:
                return w
        # Return first if no default
        all_workspaces = self.list_all()
        return all_workspaces[0] if all_workspaces else None