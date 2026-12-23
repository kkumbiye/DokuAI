"""
Shell Package

Main application shell containing navigation, command bar, and workspace management.
"""

from .main_shell import MainShell
from .navigation import NavigationManager
from .command_bar import CommandBar
from .activity_centre import ActivityCentre
from .assistant_panel import AssistantPanel

__all__ = [
    "MainShell",
    "NavigationManager",
    "CommandBar",
    "ActivityCentre",
    "AssistantPanel",
]