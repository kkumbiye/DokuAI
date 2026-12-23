"""
Workspace Manager

Manages workspace creation, switching, and persistence.
"""

from typing import Dict, Optional
from kivy import Logger

from .workspace_registry import WorkspaceRegistry
from .workspace_layout import WorkspaceLayout
from .session_manager import SessionManager


class WorkspaceManager:
    """
    Central workspace management.

    Handles:
    - Workspace registration and discovery
    - Active workspace tracking
    - Workspace layout persistence
    - Session management
    """

    def __init__(self):
        self.registry = WorkspaceRegistry()
        self.session_manager = SessionManager()
        self._active_workspace: Optional[str] = None
        self._layouts: Dict[str, WorkspaceLayout] = {}

        Logger.info("WorkspaceManager: Initialized")

    def register_workspace(self, workspace_id: str, layout: WorkspaceLayout) -> None:
        """Register a workspace layout."""
        self.registry.register(workspace_id, layout)
        self._layouts[workspace_id] = layout
        Logger.debug(f"WorkspaceManager: Registered workspace: {workspace_id}")

    def get_workspace(self, workspace_id: str) -> Optional[WorkspaceLayout]:
        """Get a workspace layout by ID."""
        return self._layouts.get(workspace_id)

    def list_workspaces(self) -> list[str]:
        """List all registered workspace IDs."""
        return list(self._layouts.keys())

    def set_active_workspace(self, workspace_id: str) -> bool:
        """Set the active workspace."""
        if workspace_id in self._layouts:
            self._active_workspace = workspace_id
            self.session_manager.set_last_workspace(workspace_id)
            Logger.info(f"WorkspaceManager: Active workspace set to {workspace_id}")
            return True
        return False

    def get_active_workspace(self) -> Optional[str]:
        """Get the currently active workspace ID."""
        return self._active_workspace

    def get_active_layout(self) -> Optional[WorkspaceLayout]:
        """Get the active workspace layout."""
        if self._active_workspace:
            return self._layouts.get(self._active_workspace)
        return None

    def save_workspace_state(self) -> None:
        """Save current workspace state."""
        if self._active_workspace:
            layout = self._layouts.get(self._active_workspace)
            if layout:
                self.session_manager.save_workspace_layout(self._active_workspace, layout.serialize())
                Logger.debug(f"WorkspaceManager: Saved state for {self._active_workspace}")

    def restore_workspace_state(self, workspace_id: str) -> bool:
        """Restore workspace state from session."""
        layout = self._layouts.get(workspace_id)
        if layout:
            data = self.session_manager.load_workspace_layout(workspace_id)
            if data:
                layout.deserialize(data)
                Logger.debug(f"WorkspaceManager: Restored state for {workspace_id}")
                return True
        return False