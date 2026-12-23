"""
Workspace State

Manages workspace-specific state including UI layout, open tabs, and filters.
"""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
from kivy import Logger


@dataclass
class TabState:
    """State for a single tab."""
    tab_id: str
    screen_name: str
    title: str
    params: Dict[str, Any] = field(default_factory=dict)
    scroll_position: float = 0.0
    filters: Dict[str, Any] = field(default_factory=dict)
    sort_column: str = ""
    sort_direction: str = "asc"


@dataclass
class WorkspaceState:
    """
    Workspace-specific state.

    Tracks UI state for a specific workspace including
    open tabs, sidebar state, and user preferences.
    """
    workspace_id: str
    active_tab: Optional[str] = None
    tabs: List[TabState] = field(default_factory=list)
    sidebar_collapsed: bool = False
    sidebar_width: float = 0.25
    command_bar_visible: bool = False
    activity_centre_visible: bool = False
    assistant_visible: bool = False
    custom_data: Dict[str, Any] = field(default_factory=dict)

    def add_tab(self, tab: TabState) -> None:
        """Add a new tab."""
        self.tabs.append(tab)
        self.active_tab = tab.tab_id
        Logger.debug(f"WorkspaceState: Added tab {tab.tab_id} to {self.workspace_id}")

    def remove_tab(self, tab_id: str) -> bool:
        """Remove a tab."""
        for i, tab in enumerate(self.tabs):
            if tab.tab_id == tab_id:
                self.tabs.pop(i)
                if self.active_tab == tab_id:
                    self.active_tab = self.tabs[-1].tab_id if self.tabs else None
                Logger.debug(f"WorkspaceState: Removed tab {tab_id} from {self.workspace_id}")
                return True
        return False

    def get_tab(self, tab_id: str) -> Optional[TabState]:
        """Get tab by ID."""
        for tab in self.tabs:
            if tab.tab_id == tab_id:
                return tab
        return None

    def set_active_tab(self, tab_id: str) -> bool:
        """Set active tab."""
        if any(t.tab_id == tab_id for t in self.tabs):
            self.active_tab = tab_id
            return True
        return False

    def update_tab_params(self, tab_id: str, params: Dict[str, Any]) -> bool:
        """Update tab parameters."""
        tab = self.get_tab(tab_id)
        if tab:
            tab.params.update(params)
            return True
        return False

    def update_tab_filters(self, tab_id: str, filters: Dict[str, Any]) -> bool:
        """Update tab filters."""
        tab = self.get_tab(tab_id)
        if tab:
            tab.filters = filters
            return True
        return False

    def serialize(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "workspace_id": self.workspace_id,
            "active_tab": self.active_tab,
            "tabs": [
                {
                    "tab_id": t.tab_id,
                    "screen_name": t.screen_name,
                    "title": t.title,
                    "params": t.params,
                    "scroll_position": t.scroll_position,
                    "filters": t.filters,
                    "sort_column": t.sort_column,
                    "sort_direction": t.sort_direction,
                }
                for t in self.tabs
            ],
            "sidebar_collapsed": self.sidebar_collapsed,
            "sidebar_width": self.sidebar_width,
            "command_bar_visible": self.command_bar_visible,
            "activity_centre_visible": self.activity_centre_visible,
            "assistant_visible": self.assistant_visible,
            "custom_data": self.custom_data,
        }

    @classmethod
    def deserialize(cls, data: Dict[str, Any]) -> "WorkspaceState":
        """Deserialize from dictionary."""
        state = cls(workspace_id=data.get("workspace_id", ""))
        state.active_tab = data.get("active_tab")
        state.sidebar_collapsed = data.get("sidebar_collapsed", False)
        state.sidebar_width = data.get("sidebar_width", 0.25)
        state.command_bar_visible = data.get("command_bar_visible", False)
        state.activity_centre_visible = data.get("activity_centre_visible", False)
        state.assistant_visible = data.get("assistant_visible", False)
        state.custom_data = data.get("custom_data", {})

        for t_data in data.get("tabs", []):
            tab = TabState(
                tab_id=t_data["tab_id"],
                screen_name=t_data["screen_name"],
                title=t_data["title"],
                params=t_data.get("params", {}),
                scroll_position=t_data.get("scroll_position", 0.0),
                filters=t_data.get("filters", {}),
                sort_column=t_data.get("sort_column", ""),
                sort_direction=t_data.get("sort_direction", "asc"),
            )
            state.tabs.append(tab)

        return state