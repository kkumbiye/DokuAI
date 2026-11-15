"""Application shell — behaviour.

Layout: ``main_screen.kv`` (nav panel / workspace host / status bar).  This
class only owns shell state: status text and the selected-navigation
highlight.  Destination routing lives in :class:`~desktop.app.DokuApp`.
"""

from __future__ import annotations

from typing import Any

from kivymd.uix.screen import MDScreen

from desktop.ui.widgets import NavItem
from doku_ui import tokens


class MainScreen(MDScreen):
    """The Doku application shell: nav panel + workspace + status bar."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(**kwargs)
        self.app = app
        self.name = "main"

    def set_status(self, text: str) -> None:
        self.ids.status_label.text = text

    def set_active(self, destination: str) -> None:
        """Highlight the selected navigation destination."""
        for item in self.ids.nav_box.children:
            if not isinstance(item, NavItem):
                continue
            item.md_bg_color = (
                tokens.COLORS.primary_container
                if item.destination == destination
                else (0, 0, 0, 0)
            )
