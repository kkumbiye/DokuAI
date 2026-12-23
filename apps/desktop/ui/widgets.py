"""Reusable desktop widgets.

Design (layout) for these widgets lives in the sibling ``.kv`` template files;
this module only defines the classes and their properties.  Kivy registers
every widget class in the :class:`~kivy.factory.Factory` at import time, so the
``<NavItem>`` and ``<NavGroup>`` rules resolve as soon as this module is
imported.
"""

from __future__ import annotations

from typing import Any

from kivy.properties import BooleanProperty, NumericProperty, StringProperty
from kivymd.uix.boxlayout import MDBoxLayout

__all__ = ["NavGroup", "NavItem"]


class NavGroup(MDBoxLayout):
    """A collapsible group of navigation destinations.

    The header toggles :attr:`expanded`; children live in the ``body``
    container (looked up by id) so the shell can add and remove rows without
    rebuilding the header.  Collapse state is the widget's own, which lets the
    shell rebuild the tree while preserving the user's chosen groups.
    """

    title = StringProperty("")
    expanded = BooleanProperty(True)
    compact = BooleanProperty(False)

    def on_touch_down(self, touch: Any) -> bool:
        """Route collapsed-group taps to the header, never to hidden rows.

        A disabled body still reports its touch-down as consumed, which stops
        propagation before the header can see it.  Sending the header first
        while the group is collapsed keeps the group reopenable.
        """
        if not self.expanded:
            header = self.ids.get("header")
            if header is not None and header.dispatch("on_touch_down", touch):
                return True
            return False
        return bool(super().on_touch_down(touch))

    def toggle(self) -> None:
        """Collapse or expand the group."""
        self.expanded = not self.expanded


class NavItem(MDBoxLayout):
    """One selectable destination row in the navigation panel.

    Layout and press behaviour come from the ``<NavItem>`` rule in
    ``ui/nav_item.kv``; :meth:`screens.shell.main_screen.MainScreen.set_active`
    toggles the selected highlight by comparing ``destination`` values.
    ``badge`` renders a small count pill on the right (0 hides it).
    ``compact`` collapses the row to an icon-only, still-clickable target.
    """

    destination = StringProperty("")
    icon = StringProperty("")
    label = StringProperty("")
    badge = NumericProperty(0)
    compact = BooleanProperty(False)
