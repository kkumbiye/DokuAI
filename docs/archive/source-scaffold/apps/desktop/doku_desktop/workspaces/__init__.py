"""
Workspaces Package

Workspace management for different user roles and workflows.
"""

from .workspace_manager import WorkspaceManager
from .workspace_registry import WorkspaceRegistry
from .workspace_layout import WorkspaceLayout
from .workspace_profiles import WorkspaceProfile
from .session_manager import SessionManager

__all__ = [
    "WorkspaceManager",
    "WorkspaceRegistry",
    "WorkspaceLayout",
    "WorkspaceProfile",
    "SessionManager",
]