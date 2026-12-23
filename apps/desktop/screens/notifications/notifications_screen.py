"""Notification Centre — behaviour.

Layout: ``notifications_screen.kv``.  The screen lists the signed-in user's
notifications (backend ``notifications/``), narrows them with the ACT-004
filters, and shows the selected notification in a detail panel (ACT-003).

Filters are applied client-side to the fetched page: the backend exposes
``is_read`` only, so category, priority, date and source come from the
serialized rows.  A failed fetch renders the shared error state and never
breaks the rest of the app.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any

from kivy.metrics import dp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.label import MDLabel

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView, error_state
from desktop.ui.cards import ListCard
from doku_ui import tokens
from doku_ui.components import DokuCard

_C = tokens.COLORS
_T = tokens.TYPE
_SP = tokens.SPACING

#: Notification kinds that have a destination in the installed V1 shell.
_RELATED_DESTINATIONS = {
    "low_stock": "Inventory",
    "printing": "Printing & Orders",
    "sale": "Point of Sale",
}


def _parse_timestamp(value: Any) -> datetime | None:
    """Parse a serialized ``created_at`` into an aware UTC datetime."""
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


class NotificationsView(DokuView):
    """The Notification Centre: filterable feed with a detail panel."""

    _FETCH_PAGE_SIZE = 100

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        self._rows: list[dict[str, Any]] = []
        self._filter = "all"
        self._values: dict[str, Any] = {
            "category": None,
            "priority": None,
            "period": "all",
            "source": None,
        }
        self._selected: dict[str, Any] | None = None
        self.refresh()

    # -- data -----------------------------------------------------------------

    def refresh(self) -> None:
        """Reload the feed; a failed fetch renders the error state."""
        self.ids.filter_slot.clear_widgets()
        self.ids.list_slot.clear_widgets()
        self.ids.detail_slot.clear_widgets()
        try:
            payload = client.get(
                "notifications/",
                params={"page": 1, "page_size": self._FETCH_PAGE_SIZE},
            )
            rows = payload.get("data") or []
        except DokuAPIError as exc:
            self.ids.list_slot.add_widget(
                error_state(exc, "The notification feed could not be loaded.")
            )
            self._render_detail_placeholder()
            return

        self._rows = [row for row in rows if isinstance(row, dict)]
        if self._selected is not None:
            selected_id = self._selected.get("id")
            self._selected = next(
                (row for row in self._rows if row.get("id") == selected_id),
                self._selected,
            )
        self.render_filters()
        self.render_list()
        self.render_detail()

    def visible_rows(self) -> list[dict[str, Any]]:
        """Feed rows that match the active chip, category and other filters."""
        rows = list(self._rows)
        if self._filter == "unread":
            rows = [row for row in rows if not row.get("is_read")]
        elif self._filter == "important":
            rows = [
                row
                for row in rows
                if str(row.get("priority") or "normal").lower() in {"high", "critical"}
            ]

        category = self._values["category"]
        if category:
            rows = [row for row in rows if row.get("notification_type") == category]

        priority = self._values["priority"]
        if priority:
            rows = [row for row in rows if row.get("priority") == priority]

        source = self._values["source"]
        if source:
            rows = [row for row in rows if row.get("source_type") == source]

        period = self._values["period"]
        if period in {"today", "week"}:
            now = datetime.now(UTC)
            matched = []
            for row in rows:
                created = _parse_timestamp(row.get("created_at"))
                if created is None or created > now:
                    continue
                if period == "today" and created.date() == now.date():
                    matched.append(row)
                elif period == "week" and now - created <= timedelta(days=7):
                    matched.append(row)
            rows = matched
        return rows

    # -- filters ---------------------------------------------------------------

    def _distinct(self, field: str) -> list[str]:
        values: list[str] = []
        for row in self._rows:
            value = row.get(field)
            if value and str(value) not in values:
                values.append(str(value))
        return values

    def _distinct_options(self, field: str) -> list[tuple[str, str]]:
        """Chip options for a row-field, with an "Any" reset at the front."""
        return [("", "Any")] + [
            (value, value.replace("_", " ")) for value in self._distinct(field)
        ]

    def _chip_row(
        self,
        title: str,
        options: list[tuple[Any, str]],
        selected: Any,
        on_select: Any,
    ) -> MDBoxLayout:
        """One labelled row of filter chips."""
        box = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.sm),
            adaptive_height=True,
            size_hint_y=None,
        )
        box.add_widget(
            MDLabel(
                text=title,
                size_hint_x=None,
                width=dp(76),
                size_hint_y=None,
                height=dp(32),
                halign="left",
                valign="middle",
                theme_text_color="Custom",
                text_color=_C.on_surface_muted,
                theme_font_size="Custom",
                font_size=dp(_T.caption.size),
            )
        )
        for value, label in options:
            active = value == selected
            chip = MDButton(
                style="text",
                size_hint_x=None,
                size_hint_y=None,
                width=dp(max(56, len(label) * 8)),
                height=dp(32),
                md_bg_color=_C.primary if active else (0, 0, 0, 0),
            )
            chip.add_widget(
                MDButtonText(
                    text=label,
                    text_color=_C.on_primary if active else _C.on_surface,
                )
            )
            chip.bind(on_release=lambda _instance, choice=value: on_select(choice))
            box.add_widget(chip)
        return box

    def render_filters(self) -> None:
        """Build the chip rows for ACT-004 from the loaded notifications."""
        box = self.ids.filter_slot
        box.clear_widgets()
        box.add_widget(
            self._chip_row(
                "View",
                [("all", "All"), ("unread", "Unread"), ("important", "Important")],
                self._filter,
                self.set_filter,
            )
        )
        box.add_widget(
            self._chip_row(
                "Category",
                self._distinct_options("notification_type"),
                self._values["category"] or "",
                lambda value: self.set_value("category", value or None),
            )
        )
        box.add_widget(
            self._chip_row(
                "Priority",
                [("", "Any"), ("high", "High"), ("normal", "Normal"), ("low", "Low")],
                self._values["priority"] or "",
                lambda value: self.set_value("priority", value or None),
            )
        )
        box.add_widget(
            self._chip_row(
                "Period",
                [("all", "All"), ("today", "Today"), ("week", "7 days")],
                self._values["period"],
                lambda value: self.set_value("period", value),
            )
        )
        box.add_widget(
            self._chip_row(
                "Source",
                self._distinct_options("source_type"),
                self._values["source"] or "",
                lambda value: self.set_value("source", value or None),
            )
        )

    def set_filter(self, key: str) -> None:
        """Switch the quick filter (all / unread / important)."""
        self._filter = key
        self.render_filters()
        self.render_list()

    def set_value(self, name: str, value: Any) -> None:
        """Switch one of the category / priority / period / source filters."""
        if name not in self._values:
            return
        self._values[name] = value
        self.render_filters()
        self.render_list()

    # -- list ------------------------------------------------------------------

    def render_list(self) -> None:
        """Render the matching notifications in the list column."""
        box = self.ids.list_slot
        box.clear_widgets()
        items = [
            {
                "id": row.get("id"),
                "title": str(row.get("title") or "Notification"),
                "meta": (
                    f"{str(row.get('notification_type') or 'info').replace('_', ' ')} · "
                    f"{str(row.get('priority') or 'normal').upper()} · "
                    f"{tokens.format_datetime(row.get('created_at'))}"
                ),
            }
            for row in self.visible_rows()
        ]
        box.add_widget(
            ListCard(
                title="Notifications",
                items=items,
                empty_text="No notifications match the selected filters.",
                action_text="Mark all read",
                on_action=self._mark_all_read,
                on_row_action=self._open_detail,
                row_action_text="View details",
            )
        )

    # -- detail ----------------------------------------------------------------

    @staticmethod
    def _detail_line(title: str, value: str, *, tall: bool = False) -> MDBoxLayout:
        """A labelled detail field; ``tall`` fields wrap over several lines."""
        box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(2),
            size_hint_y=None,
            height=dp(72 if tall else 34),
        )
        box.add_widget(
            MDLabel(
                text=title.upper(),
                size_hint_y=None,
                height=dp(18),
                halign="left",
                valign="middle",
                theme_text_color="Custom",
                text_color=_C.on_surface_muted,
                theme_font_size="Custom",
                font_size=dp(_T.caption.size),
            )
        )
        body = MDLabel(
            text=value,
            size_hint_y=None,
            height=dp(50 if tall else 24),
            halign="left",
            valign="top",
            theme_text_color="Custom",
            text_color=_C.on_surface,
            theme_font_size="Custom",
            font_size=dp(_T.body.size),
        )
        body.bind(width=lambda instance, width: setattr(instance, "text_size", (width, None)))
        box.add_widget(body)
        return box

    @staticmethod
    def _related_destination(row: dict[str, Any]) -> str | None:
        for key in (row.get("notification_type"), row.get("source_type")):
            destination = _RELATED_DESTINATIONS.get(str(key or "").lower())
            if destination:
                return destination
        return None

    def _render_detail_placeholder(self) -> None:
        box = self.ids.detail_slot
        box.clear_widgets()
        box.add_widget(
            DokuCard(
                title="Notification detail",
                body="Select a notification to see its full details.",
            )
        )

    def render_detail(self) -> None:
        """Show the selected notification's full details and actions."""
        row = self._selected
        if not row:
            self._render_detail_placeholder()
            return

        box = self.ids.detail_slot
        box.clear_widgets()
        card = DokuCard(title=str(row.get("title") or "Notification"))
        card.add_content(
            self._detail_line("Message", str(row.get("message") or "No details provided."), tall=True)
        )
        category = str(row.get("notification_type") or "system").replace("_", " ").upper()
        card.add_content(self._detail_line("Category", category))
        card.add_content(self._detail_line("Priority", str(row.get("priority") or "normal").upper()))
        card.add_content(
            self._detail_line(
                "Related record",
                f"{row.get('source_type') or 'unknown'} · {row.get('source_id') or 'no id'}",
            )
        )
        card.add_content(self._detail_line("Received", str(tokens.format_datetime(row.get("created_at")))))
        card.add_content(self._detail_line("Status", "Read" if row.get("is_read") else "Unread"))

        actions = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.sm),
            adaptive_height=True,
            size_hint_y=None,
        )
        if not row.get("is_read"):
            actions.add_widget(self._action_button("Mark read", lambda: self._mark_read(row)))
        destination = self._related_destination(row)
        if destination:
            actions.add_widget(
                self._action_button(
                    f"Open {destination}", lambda: self._open_related(row, destination)
                )
            )
        if actions.children:
            card.add_content(actions)
        box.add_widget(card)

    @staticmethod
    def _action_button(text: str, action: Any) -> MDButton:
        button = MDButton(style="text", on_release=lambda *_: action())
        button.add_widget(MDButtonText(text=text))
        return button

    def _open_detail(self, item: dict[str, Any]) -> None:
        """Select a list row and render its full backend record in the detail panel."""
        notification_id = item.get("id")
        row = next((row for row in self._rows if row.get("id") == notification_id), None)
        if row is None:
            return
        self._selected = row
        self.render_detail()

    def _open_related(self, row: dict[str, Any], destination: str) -> None:
        """Route to the component that owns the notification's source record."""
        self.app.show(destination)

    # -- actions ---------------------------------------------------------------

    def _sync_shell_badge(self) -> None:
        """Refresh the shell's unread badge after a successful read action."""
        shell = getattr(self.app, "main_screen", None)
        refresher = getattr(shell, "refresh_notification_unread", None)
        if callable(refresher):
            refresher()

    def _mark_all_read(self) -> None:
        """Mark every notification in this screen as read."""
        try:
            client.post("notifications/read-all/")
        except DokuAPIError:
            return
        self.refresh()
        self._sync_shell_badge()

    def _mark_read(self, row: dict[str, Any]) -> None:
        """Mark a single notification as read and re-render the feed."""
        notification_id = row.get("id")
        if not notification_id:
            return
        try:
            client.post(f"notifications/{notification_id}/read/")
        except DokuAPIError:
            return
        self.refresh()
        self._sync_shell_badge()
