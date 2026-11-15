"""Reusable desktop widgets.

Design (layout) for these widgets lives in the sibling ``.kv`` template files;
this module only defines the classes and their properties.  Kivy registers
every widget class in the :class:`~kivy.factory.Factory` at import time, so the
``<NavItem>`` rule in ``nav_item.kv`` resolves as soon as this module is
imported.
"""

from __future__ import annotations

from kivy.properties import StringProperty
from kivymd.uix.boxlayout import MDBoxLayout

__all__ = ["NavItem"]


class NavItem(MDBoxLayout):
    """One selectable destination row in the navigation panel.

    Layout and press behaviour come from the ``<NavItem>`` rule in
    ``ui/nav_item.kv``; :meth:`screens.shell.main_screen.MainScreen.set_active`
    toggles the selected highlight by comparing ``destination`` values.
    """

    destination = StringProperty("")
    icon = StringProperty("")
    label = StringProperty("")
