"""
Workspace Profiles

Predefined workspace configurations for different user roles.
"""

from dataclasses import dataclass, field
from typing import Dict, List
from .workspace_layout import WorkspaceLayout, PaneConfig


@dataclass
class WorkspaceProfile:
    """
    Predefined workspace profile.

    A profile defines a complete workspace configuration
    for a specific role or workflow.
    """
    profile_id: str
    name: str
    description: str
    role: str  # Target role: "admin", "manager", "cashier", "warehouse", etc.
    workspaces: List[str] = field(default_factory=list)  # Workspace IDs in order
    default_workspace: str = ""
    layout_overrides: Dict[str, Dict] = field(default_factory=dict)


# Built-in profiles
BUILTIN_PROFILES = {
    "admin": WorkspaceProfile(
        profile_id="admin",
        name="Administrator",
        description="Full system administration workspace",
        role="admin",
        workspaces=["dashboard", "administration", "reports", "finance", "configuration"],
        default_workspace="dashboard",
    ),
    "manager": WorkspaceProfile(
        profile_id="manager",
        name="Manager",
        description="Business management workspace",
        role="manager",
        workspaces=["dashboard", "reports", "finance", "customers", "inventory", "orders"],
        default_workspace="dashboard",
    ),
    "cashier": WorkspaceProfile(
        profile_id="cashier",
        name="Cashier",
        description="Point of sale focused workspace",
        role="cashier",
        workspaces=["pos", "customers", "products"],
        default_workspace="pos",
    ),
    "warehouse": WorkspaceProfile(
        profile_id="warehouse",
        name="Warehouse",
        description="Inventory and stock management workspace",
        role="warehouse",
        workspaces=["inventory", "procurement", "suppliers", "printing"],
        default_workspace="inventory",
    ),
    "accountant": WorkspaceProfile(
        profile_id="accountant",
        name="Accountant",
        description="Financial management workspace",
        role="accountant",
        workspaces=["finance", "reports", "customers", "suppliers"],
        default_workspace="finance",
    ),
}


def get_profile(profile_id: str) -> WorkspaceProfile | None:
    """Get a built-in profile by ID."""
    return BUILTIN_PROFILES.get(profile_id)


def get_profiles_for_role(role: str) -> List[WorkspaceProfile]:
    """Get all profiles for a specific role."""
    return [p for p in BUILTIN_PROFILES.values() if p.role == role]


def list_all_profiles() -> List[WorkspaceProfile]:
    """List all built-in profiles."""
    return list(BUILTIN_PROFILES.values())