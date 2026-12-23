"""Application shell — behaviour.

Layout: ``main_screen.kv`` (navy navigation rail / workspace host / status
bar).  This class owns shell state: status text, the selected-navigation
highlight, badge counts, and building the grouped, role-aware navigation tree.
Destination routing lives in :class:`~desktop.app.DokuApp`.

Navigation groups and their destinations come from
:data:`desktop.screens.NAV_GROUPS`.  A destination is shown only when the
signed-in user holds its minimum permission (``permission``) or when the group
requires none.  Groups with no visible destinations are omitted entirely, and
the user can collapse any group; that choice survives a rebuild.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Any

from kivy.animation import Animation
from kivy.metrics import dp
from kivy.properties import BooleanProperty, NumericProperty
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.widget import Widget
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText, MDIconButton
from kivymd.uix.dialog import (
    MDDialog,
    MDDialogButtonContainer,
    MDDialogContentContainer,
    MDDialogHeadlineText,
)
from kivymd.uix.label import MDLabel
from kivymd.uix.relativelayout import MDRelativeLayout
from kivymd.uix.screen import MDScreen

from desktop.api import DokuAPIError, client
from desktop.modules.command_centre.dashboard_config import CLOSED_JOB_STATUSES
from desktop.screens import NAV_GROUPS
from desktop.ui.widgets import NavGroup, NavItem
from doku_ui import tokens


def fetch_nav_badges() -> dict[str, int]:
    """Counts for the navigation badges, gathered from authorised endpoints.

    Each source is optional: a failed or forbidden request simply leaves that
    destination without a badge, so a restricted user still gets a working
    rail.  Counts are informational; they do not imply severity (§15.2).
    """
    badges: dict[str, int] = {}

    try:
        data = client.get("reports/inventory-summary/").get("data") or {}
        badges["Inventory"] = int(data.get("low_stock_count") or 0)
    except (DokuAPIError, TypeError, ValueError):
        pass

    try:
        data = client.get("reports/printing-jobs/").get("data") or {}
        by_status = data.get("by_status") or {}
        badges["Printing & Orders"] = sum(
            int(count or 0)
            for status, count in by_status.items()
            if status not in CLOSED_JOB_STATUSES
        )
    except (DokuAPIError, TypeError, ValueError):
        pass

    try:
        rows = client.get("approvals/", params={"decision": "pending"}).get("data") or []
        badges["Command Centre"] = len(rows)
        badges["Approvals"] = len(rows)
    except (DokuAPIError, TypeError):
        pass

    return badges


class MainScreen(MDScreen):
    """The Doku application shell: nav rail + workspace + status bar."""

    nav_open = BooleanProperty(True)
    nav_width = NumericProperty(248)

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(**kwargs)
        self.app = app
        self.name = "main"
        self._items: list[NavItem] = []
        self._groups: dict[str, NavGroup] = {}
        self._collapsed: set[str] = set()
        self._badges: dict[str, int] = {}
        self._bell: Any = None
        self._bell_badge: Any = None
        self._unread_notifications = 0
        self._notification_dialog: Any = None
        self._notification_filter = "all"
        self._permissions: set[str] = set()

    # -- lifecycle -----------------------------------------------------------

    def build_navigation(self, permissions: set[str] | None) -> None:
        """Populate the rail with the visible groups and destinations.

        ``permissions`` is the caller's effective permission-code set (fetched
        once at sign-in); ``None`` means "not fetched yet", which falls back to
        showing destinations that need no permission plus a toast upstream.
        """
        nav_box = self.ids.nav_box
        nav_box.clear_widgets()
        self._items = []
        self._groups = {}
        granted = permissions or set()
        self._permissions = granted

        for group in NAV_GROUPS:
            items = [
                spec
                for spec in group["items"]
                if spec.get("permission") is None or spec["permission"] in granted
            ]
            if not items:
                continue

            title = group.get("title")
            container = nav_box
            if title:
                nav_group = NavGroup(title=title)
                nav_group.expanded = title not in self._collapsed
                nav_group.bind(expanded=self._on_group_toggled)
                nav_box.add_widget(nav_group)
                self._groups[title] = nav_group
                container = nav_group.ids.body

            for spec in items:
                item = NavItem(
                    destination=spec["destination"],
                    icon=spec["icon"],
                    label=spec.get("label") or spec["destination"],
                    badge=self._badges.get(spec["destination"], 0),
                    compact=not self.nav_open,
                )
                self._items.append(item)
                container.add_widget(item)

        self.build_header_actions()

    def _on_group_toggled(self, nav_group: NavGroup, expanded: bool) -> None:
        """Remember which groups the user collapsed across rebuilds."""
        if expanded:
            self._collapsed.discard(nav_group.title)
        else:
            self._collapsed.add(nav_group.title)

    # -- shell state ---------------------------------------------------------

    def toggle_nav(self, open: bool | None = None) -> None:
        """Slide the navigation rail in/out.

        Closed state keeps a slim icon rail (icons remain clickable) rather than
        hiding navigation entirely, so familiar destinations stay one click away.
        """
        target = (not self.nav_open) if open is None else bool(open)
        if target == self.nav_open and "nav_panel" in self.ids:
            return
        panel = self.ids.get("nav_panel")
        if panel is None:
            self.nav_open = target
            return
        width = dp(248) if target else dp(72)
        self.nav_open = target
        self._apply_nav_compact(not target)
        panel.disabled = False
        panel.opacity = 1
        panel.padding = (dp(10), dp(16)) if target else (dp(6), dp(16))
        Animation.cancel_all(panel, "width")
        Animation(width=width, d=0.18, t="out_cubic").start(panel)

    def _apply_nav_compact(self, compact: bool) -> None:
        """Toggle icon-only compact mode for groups/items."""
        for nav_group in self._groups.values():
            nav_group.compact = compact
        for item in self._items:
            item.compact = compact

    def set_status(self, text: str) -> None:
        self.ids.status_label.text = text

    def set_active(self, destination: str) -> None:
        """Highlight the selected destination and reveal the group holding it."""
        for item in self._items:
            item.md_bg_color = (
                tokens.COLORS.nav_surface_active
                if item.destination == destination
                else (0, 0, 0, 0)
            )
        for nav_group in self._groups.values():
            if any(
                item.destination == destination
                for item in nav_group.ids.body.children
            ):
                nav_group.expanded = True

    def set_badges(self, badges: dict[str, int]) -> None:
        """Replace every destination badge from one ``destination -> count`` map."""
        self._badges = dict(badges)
        for item in self._items:
            item.badge = self._badges.get(item.destination, 0)

    def set_badge(self, destination: str, count: int) -> None:
        """Set a single destination badge without touching the others."""
        self._badges[destination] = count
        for item in self._items:
            if item.destination == destination:
                item.badge = count

    # -- header actions / notification bell ---------------------------------

    def _can_view_notifications(self) -> bool:
        return "notifications.view" in getattr(self, "_permissions", set())

    def build_header_actions(self) -> None:
        """Build header actions (bell now; room for more actions later)."""
        header = self.ids.header
        header.clear_actions()
        self._bell = None
        self._bell_badge = None
        if not self._can_view_notifications():
            return

        container = MDRelativeLayout(size_hint=(None, None), size=(dp(44), dp(44)))
        bell = MDIconButton(
            icon="bell-outline",
            theme_icon_color="Custom",
            icon_color=tokens.COLORS.on_surface,
            pos_hint={"center_x": 0.5, "center_y": 0.5},
            on_release=self._open_notifications,
        )
        badge = MDLabel(
            text="",
            size_hint=(None, None),
            size=(dp(18), dp(18)),
            pos_hint={"center_x": 0.74, "center_y": 0.74},
            font_size="9sp",
            halign="center",
            valign="middle",
            theme_text_color="Custom",
            text_color=tokens.COLORS.on_primary,
            md_bg_color=(0, 0, 0, 0),
            radius=[dp(9)] * 4,
        )
        container.add_widget(bell)
        container.add_widget(badge)
        header.add_action(container)
        self._bell = bell
        self._bell_badge = badge
        self._sync_bell_badge(self._unread_notifications)

    def _open_notifications(self, *_args: Any) -> None:
        """Open the notification panel from the header bell."""
        if not self._can_view_notifications():
            return
        dialog = self._notification_dialog
        if dialog is None:
            dialog = self._build_notification_dialog()
            self._notification_dialog = dialog
        self._refresh_notification_panel()
        dialog.open()

    def _open_notification_centre(self) -> None:
        """Close the panel and open the full Notification Centre."""
        dialog = self._notification_dialog
        if dialog is not None:
            dialog.dismiss()
        self.app.show("Notifications")

    def set_unread(self, unread: int) -> None:
        """Set the shell-wide unread notification count and refresh the badge."""
        self._sync_bell_badge(unread)

    def _sync_bell_badge(self, unread: int) -> None:
        self._unread_notifications = int(unread or 0)
        if self._bell is None or self._bell_badge is None:
            return
        count = self._unread_notifications
        self._bell_badge.text = str(count) if count > 0 else ""
        self._bell_badge.opacity = 1 if count > 0 else 0
        self._bell_badge.md_bg_color = (
            tokens.COLORS.primary if count > 0 else (0, 0, 0, 0)
        )

    def fetch_notification_unread(self) -> int:
        """Unread notification count from the notifications unread-count endpoint."""
        try:
            payload = client.get("notifications/unread-count/")
            return int((payload.get("data") or {}).get("unread") or 0)
        except (DokuAPIError, TypeError, ValueError):
            return 0

    def refresh_notification_unread(self) -> None:
        """Re-fetch the unread count and sync the bell badge after a read action."""
        self.set_unread(self.fetch_notification_unread())

    # -- notification panel ----------------------------------------------------

    _PANEL_ROW_LIMIT = 8

    def _build_notification_dialog(self) -> Any:
        """Build the compact notification panel: header, filters, rows, actions."""
        dialog = MDDialog(
            MDDialogHeadlineText(text="NOTIFICATIONS", halign="left"),
            MDDialogContentContainer(
                self._build_notification_chips(),
                self._build_notification_rows(),
            ),
            self._build_notification_buttons(),
        )
        return dialog

    def _build_notification_buttons(self) -> MDDialogButtonContainer:
        """Action row of the panel: open the full centre, or dismiss."""
        open_button = MDButton(
            style="text",
            on_release=self._open_notification_centre,
        )
        open_button.add_widget(MDButtonText(text="Open Notification Centre"))
        close_button = MDButton(
            style="text",
            on_release=lambda: self._notification_dialog.dismiss(),
        )
        close_button.add_widget(MDButtonText(text="Close"))
        container = MDDialogButtonContainer(
            Widget(),
            open_button,
            close_button,
            spacing="8dp",
        )
        return container

    def _build_notification_chips(self) -> MDBoxLayout:
        """Quick-filter chips for the panel: all, unread, important."""
        chip_row = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(8),
            adaptive_height=True,
            size_hint_y=None,
        )
        for key, label in (
            ("all", "All"),
            ("unread", "Unread"),
            ("important", "Important"),
        ):
            selected = self._notification_filter == key
            chip = MDButton(
                style="text",
                size_hint_x=0,
                size_hint_y=None,
                width=dp(76),
                height=dp(32),
                md_bg_color=tokens.COLORS.primary if selected else (0, 0, 0, 0),
                on_release=lambda chip_key=key: self._set_notification_filter(chip_key),
            )
            chip.add_widget(
                MDButtonText(
                    text=label,
                    text_color=tokens.COLORS.on_primary if selected else tokens.COLORS.on_surface,
                )
            )
            chip_row.add_widget(chip)
        return chip_row

    def _build_notification_rows(self) -> MDBoxLayout:
        """The scrollable-in-practice list of notifications for the filter."""
        rows = MDBoxLayout(
            orientation="vertical",
            spacing=dp(4),
            adaptive_height=True,
            size_hint_y=None,
        )
        visible = self._visible_notifications()
        if not visible:
            rows.add_widget(
                MDLabel(
                    text="No notifications.",
                    size_hint_y=None,
                    height=dp(32),
                    halign="center",
                    valign="middle",
                    color=tokens.COLORS.on_surface_muted,
                    theme_text_color="Custom",
                    text_color=tokens.COLORS.on_surface_muted,
                    theme_font_size="Custom",
                    font_size=dp(tokens.TYPE.body_small.size),
                )
            )
            return rows
        for row in visible:
            rows.add_widget(NotificationPanelRow(row, on_release=self._mark_notification_read))
        return rows

    def _set_notification_filter(self, key: str) -> None:
        """Switch the panel filter and re-render its rows."""
        self._notification_filter = key
        self._refresh_notification_panel()

    def _refresh_notification_panel(self) -> None:
        """Re-fetch and re-render the panel rows for the active filter."""
        dialog = self._notification_dialog
        if dialog is None:
            return
        content = dialog.ids.content_container
        content.clear_widgets()
        content.add_widget(self._build_notification_chips())
        content.add_widget(self._build_notification_rows())

    def _visible_notifications(self) -> list[Mapping[str, Any]]:
        """Rows for the active filter (unread / important / all)."""
        rows = self._fetch_notification_rows()
        if self._notification_filter == "unread":
            rows = [row for row in rows if not row.get("is_read")]
        elif self._notification_filter == "important":
            rows = [
                row
                for row in rows
                if str(row.get("priority") or "normal").lower() in {"high", "critical"}
            ]
        return list(rows[: self._PANEL_ROW_LIMIT])

    def _fetch_notification_rows(self) -> list[Mapping[str, Any]]:
        """Recent notifications addressed to this user/business."""
        try:
            payload = client.get(
                "notifications/",
                params={"page": 1, "page_size": self._PANEL_ROW_LIMIT},
            )
            rows = payload.get("data") or []
            return [row for row in rows if isinstance(row, dict)]
        except (DokuAPIError, TypeError, ValueError):
            return []

    def _mark_notification_read(self, row: Mapping[str, Any]) -> None:
        """Mark one panel notification read and re-render the panel."""
        notification_id = row.get("id")
        if not notification_id:
            return
        try:
            client.post(f"notifications/{notification_id}/read/")
        except (DokuAPIError, TypeError, ValueError):
            return
        self._refresh_notification_panel()


class NotificationPanelRow(MDBoxLayout, ButtonBehavior):
    """One compact notification row in the bell panel; release marks it read."""

    def __init__(
        self,
        row: Mapping[str, Any],
        *,
        on_release: Callable[[Mapping[str, Any]], None] | None = None,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "horizontal")
        kwargs.setdefault("size_hint_y", None)
        kwargs.setdefault("height", dp(44))
        kwargs.setdefault("padding", [0, dp(4), 0, dp(4)])
        kwargs.setdefault("spacing", dp(10))
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("md_bg_color", (0, 0, 0, 0))
        super().__init__(**kwargs)
        self._notification_source = row
        self._on_release = on_release
        self._build(row)

    def _build(self, row: Mapping[str, Any]) -> None:
        self.clear_widgets()
        is_unread = not bool(row.get("is_read"))
        self.add_widget(
            MDLabel(
                text="",
                size=(dp(10), dp(10)),
                size_hint_x=0,
                size_hint_y=1,
                height=dp(10),
                pos_hint={"center_y": 0.5},
                md_bg_color=tokens.COLORS.primary if is_unread else (0, 0, 0, 0),
                radius=[dp(5)] * 4,
            )
        )
        self.add_widget(
            MDLabel(
                text=str(row.get("title") or "Notification"),
                size_hint_x=1,
                size_hint_y=None,
                height=dp(20),
                halign="left",
                valign="top",
                color=tokens.COLORS.on_surface,
                theme_text_color="Custom",
                text_color=tokens.COLORS.on_surface,
                theme_font_size="Custom",
                font_size=dp(tokens.TYPE.body.size),
                shorten=True,
                shorten_from="right",
                max_lines=1,
            )
        )
        self.add_widget(
            MDLabel(
                text=str(row.get("message") or row.get("source_type") or ""),
                size_hint_x=None,
                width=dp(140),
                size_hint_y=None,
                height=dp(16),
                halign="left",
                color=tokens.COLORS.on_surface_muted,
                theme_text_color="Custom",
                text_color=tokens.COLORS.on_surface_muted,
                theme_font_size="Custom",
                font_size=dp(tokens.TYPE.caption.size),
                shorten=True,
                shorten_from="right",
                max_lines=1,
                text_size=(dp(140), None),
            )
        )

    def on_press(self) -> None:
        """Highlight the row while pressed."""
        self.md_bg_color = (0, 0, 0, 0)

    def on_release(self) -> None:
        """Fire the row's mark-read callback."""
        source = self._notification_source
        if self._on_release is not None:
            self._on_release(source)
