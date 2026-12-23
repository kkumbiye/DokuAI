"""
Workspace Layout

Defines the layout and structure of a workspace.
"""

from typing import Dict, Any, List
from dataclasses import dataclass, field
from kivy import Logger


@dataclass
class PaneConfig:
    """Configuration for a workspace pane."""
    pane_id: str
    title: str
    widget_type: str  # e.g., "screen", "panel", "sidebar"
    position: str  # "left", "right", "center", "top", "bottom"
    size: float = 0.3  # Relative size (0-1)
    collapsible: bool = True
    collapsed: bool = False
    min_size: float = 0.1
    max_size: float = 0.5


class WorkspaceLayout:
    """
    Workspace layout definition.

    Describes the arrangement of panes, screens, and widgets
    within a workspace.
    """

    def __init__(self, workspace_id: str):
        self.workspace_id = workspace_id
        self.panes: List[PaneConfig] = []
        self.screen_stack: List[str] = []  # Screen navigation history
        self.active_screen: str = ""
        self.sidebar_width: float = 0.25
        self.show_command_bar: bool = True
        self.show_activity_centre: bool = True
        self.show_assistant: bool = True
        self.custom_data: Dict[str, Any] = {}

    def add_pane(self, pane: PaneConfig) -> None:
        """Add a pane to the layout."""
        self.panes.append(pane)
        Logger.debug(f"WorkspaceLayout: Added pane {pane.pane_id} to {self.workspace_id}")

    def remove_pane(self, pane_id: str) -> bool:
        """Remove a pane from the layout."""
        for i, pane in enumerate(self.panes):
            if pane.pane_id == pane_id:
                self.panes.pop(i)
                Logger.debug(f"WorkspaceLayout: Removed pane {pane_id} from {self.workspace_id}")
                return True
        return False

    def get_pane(self, pane_id: str) -> PaneConfig | None:
        """Get a pane configuration."""
        for pane in self.panes:
            if pane.pane_id == pane_id:
                return pane
        return None

    def set_active_screen(self, screen_name: str) -> None:
        """Set the active screen."""
        self.active_screen = screen_name
        if screen_name not in self.screen_stack:
            self.screen_stack.append(screen_name)
        Logger.debug(f"WorkspaceLayout: Active screen set to {screen_name}")

    def go_back(self) -> str | None:
        """Navigate back in screen history."""
        if len(self.screen_stack) > 1:
            self.screen_stack.pop()  # Remove current
            previous = self.screen_stack[-1]
            self.active_screen = previous
            Logger.debug(f"WorkspaceLayout: Back to {previous}")
            return previous
        return None

    def serialize(self) -> Dict[str, Any]:
        """Serialize layout to dictionary."""
        return {
            "workspace_id": self.workspace_id,
            "panes": [
                {
                    "pane_id": p.pane_id,
                    "title": p.title,
                    "widget_type": p.widget_type,
                    "position": p.position,
                    "size": p.size,
                    "collapsible": p.collapsible,
                    "collapsed": p.collapsed,
                    "min_size": p.min_size,
                    "max_size": p.max_size,
                }
                for p in self.panes
            ],
            "screen_stack": self.screen_stack,
            "active_screen": self.active_screen,
            "sidebar_width": self.sidebar_width,
            "show_command_bar": self.show_command_bar,
            "show_activity_centre": self.show_activity_centre,
            "show_assistant": self.show_assistant,
            "custom_data": self.custom_data,
        }

    def deserialize(self, data: Dict[str, Any]) -> None:
        """Deserialize layout from dictionary."""
        self.workspace_id = data.get("workspace_id", self.workspace_id)
        self.screen_stack = data.get("screen_stack", [])
        self.active_screen = data.get("active_screen", "")
        self.sidebar_width = data.get("sidebar_width", self.sidebar_width)
        self.show_command_bar = data.get("show_command_bar", self.show_command_bar)
        self.show_activity_centre = data.get("show_activity_centre", self.show_activity_centre)
        self.show_assistant = data.get("show_assistant", self.show_assistant)
        self.custom_data = data.get("custom_data", {})

        # Reconstruct panes
        self.panes = []
        for p_data in data.get("panes", []):
            pane = PaneConfig(
                pane_id=p_data["pane_id"],
                title=p_data["title"],
                widget_type=p_data["widget_type"],
                position=p_data["position"],
                size=p_data.get("size", 0.3),
                collapsible=p_data.get("collapsible", True),
                collapsed=p_data.get("collapsed", False),
                min_size=p_data.get("min_size", 0.1),
                max_size=p_data.get("max_size", 0.5),
            )
            self.panes.append(pane)

        Logger.debug(f"WorkspaceLayout: Deserialized layout for {self.workspace_id}")