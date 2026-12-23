"""Approval Inbox — behaviour (ACT-017/018).

Layout: ``approvals_screen.kv``.  The screen lists approval records from the
authority API, lets the user narrow them by decision, and shows the selected
record in a detail panel where approve/reject decisions are made.
"""

from __future__ import annotations

from typing import Any

from kivy.metrics import dp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.label import MDLabel
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView, error_state
from desktop.ui.cards import ListCard
from doku_ui import tokens
from doku_ui.components import DokuCard

_DECISIONS = (("pending", "Pending"), ("approved", "Approved"), ("rejected", "Rejected"))

# Only destinations that are installed in this desktop build are linked.  A
# purchase approval, for example, has no Purchase Orders screen to open yet.
_RELATED_DESTINATIONS = {
    "stock_adjustment": "Inventory",
    "stock": "Inventory",
    "inventory": "Inventory",
    "printing_quotation": "Printing & Orders",
    "printing_job": "Printing & Orders",
    "print_job": "Printing & Orders",
}

_NOT_PROVIDED = "Not provided by the backend"


class ApprovalsView(DokuView):
    """Approval list and decision workspace."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        self._rows: list[dict[str, Any]] = []
        self._filter = "pending"
        self._selected: dict[str, Any] | None = None
        self._draft_comment = ""
        self.refresh()

    # -- fetching / rendering ------------------------------------------------

    def refresh(self) -> None:
        """Reload the current decision tab and re-render every slot."""
        self.ids.filter_slot.clear_widgets()
        self.ids.list_slot.clear_widgets()
        self.ids.detail_slot.clear_widgets()

        try:
            payload = client.get("approvals/", params={"decision": self._filter})
        except DokuAPIError as exc:
            self.ids.list_slot.add_widget(error_state(exc))
            self._render_detail_placeholder()
            return

        rows = payload.get("data") or []
        self._rows = [dict(row) for row in rows if isinstance(row, dict)]
        selected_id = (self._selected or {}).get("id")
        self._selected = next(
            (row for row in self._rows if row.get("id") == selected_id),
            None,
        )

        self.render_filters()
        self.render_list()
        self.render_detail()

    def render_filters(self) -> None:
        """Decision chips backed by the authority API's ``decision`` query."""
        row = MDBoxLayout(orientation="horizontal", adaptive_height=True, spacing=dp(8))
        for value, label in _DECISIONS:
            row.add_widget(self._chip(label, value == self._filter, lambda v=value: self.set_filter(v)))
        self.ids.filter_slot.add_widget(row)

    def render_list(self) -> None:
        """Approval records for the selected decision tab."""
        card = ListCard(
            title="Approvals",
            items=[
                {
                    "id": row.get("id", ""),
                    "title": str(row.get("action_code") or "Approval"),
                    "meta": " · ".join(
                        part
                        for part in (
                            str(row.get("decision") or "").upper(),
                            f"Requested by {self._requester(row)}",
                            tokens.format_datetime(row.get("requested_at")),
                        )
                        if part
                    ),
                }
                for row in self._rows
            ],
            empty_text=f"No {self._filter} approvals.",
            on_row_action=self._open_detail,
            row_action_text="Review Request",
        )
        scroll = MDScrollView(bar_width=dp(6), do_scroll_x=False)
        scroll.add_widget(card)
        self.ids.list_slot.add_widget(scroll)

    # -- chips ----------------------------------------------------------------

    @staticmethod
    def _requester(row: dict[str, Any]) -> str:
        return str(row.get("requested_by_name") or row.get("requested_by") or "Unknown")

    @staticmethod
    def _related_label(row: dict[str, Any]) -> str:
        entity_type = row.get("entity_type") or "unknown"
        entity_id = row.get("entity_id") or "unknown"
        return f"{entity_type} · {entity_id}"

    @staticmethod
    def _chip(label: str, active: bool, on_press: Any) -> MDButton:
        button = MDButton(
            MDButtonText(text=label),
            style="filled" if active else "outlined",
            size_hint=(None, None),
            height=dp(36),
            on_release=lambda _instance: on_press(),
        )
        button.width = dp(100)
        return button

    def set_filter(self, value: str) -> None:
        """Switch decision tab; the backend owns the filtering."""
        if value == self._filter:
            return
        self._filter = value
        self._selected = None
        self._draft_comment = ""
        self.refresh()

    # -- detail ---------------------------------------------------------------

    def _render_detail_placeholder(self) -> None:
        self.ids.detail_slot.add_widget(
            DokuCard(
                title="Approval review",
                body="Select an approval to see its request and record a decision.",
            )
        )

    @staticmethod
    def _detail_line(label: str, value: str) -> MDBoxLayout:
        line = MDBoxLayout(orientation="horizontal", adaptive_height=True, spacing=dp(12))
        line.add_widget(
            MDLabel(
                text=label,
                bold=True,
                theme_font_size="Custom",
                font_size=dp(tokens.TYPE.body.size),
                size_hint_x=0.36,
                size_hint_y=None,
                height=dp(24),
            )
        )
        line.add_widget(
            MDLabel(
                text=value,
                theme_font_size="Custom",
                font_size=dp(tokens.TYPE.body.size),
                size_hint_x=0.64,
                size_hint_y=None,
                height=dp(24),
            )
        )
        return line

    def _related_destination(self, row: dict[str, Any]) -> str | None:
        for key in ("entity_type", "action_code"):
            destination = _RELATED_DESTINATIONS.get(str(row.get(key) or "").lower())
            if destination:
                return destination
        return None

    def _open_detail(self, item: Any) -> None:
        """Resolve the full backend row before rendering the detail panel."""
        item_id = item.get("id") if isinstance(item, dict) else str(item)
        row = next((r for r in self._rows if r.get("id") == item_id), None)
        if row is None:
            return
        self._selected = row
        self._draft_comment = ""
        self.render_detail()

    def render_detail(self) -> None:
        row = self._selected
        if row is None:
            self._render_detail_placeholder()
            return

        card = DokuCard(title="Approval review")
        card.add_content(self._detail_line("Requested by", self._requester(row)))
        card.add_content(self._detail_line("Action", str(row.get("action_code") or "Approval")))
        card.add_content(self._detail_line("Related record", self._related_label(row)))
        card.add_content(self._detail_line("Status", str(row.get("decision") or "pending").upper()))
        card.add_content(self._detail_line("Submitted", tokens.format_datetime(row.get("requested_at"))))
        card.add_content(self._detail_line("Comments", str(row.get("comments") or "None")))
        card.add_content(self._detail_line("Financial impact", _NOT_PROVIDED))
        card.add_content(self._detail_line("Supporting evidence", _NOT_PROVIDED))
        card.add_content(self._detail_line("Approval policy", _NOT_PROVIDED))
        card.add_content(self._detail_line("Required authority", _NOT_PROVIDED))
        card.add_content(self._detail_line("Approval history", _NOT_PROVIDED))
        card.add_content(self._detail_line("Decided by", str(row.get("approved_by_name") or "—")))
        card.add_content(self._detail_line("Decided at", tokens.format_datetime(row.get("decided_at"))))

        self._comment_field = MDTextField(
            MDTextFieldHintText(text="Decision comments (required to reject)"),
            mode="outlined",
            text=self._draft_comment,
            size_hint_y=None,
            height=dp(56),
        )
        self._comment_field.bind(text=self._on_comment_text)
        card.add_content(self._comment_field)

        self._validation_label = MDLabel(
            text=self._validation_message,
            theme_text_color="Custom",
            text_color=tokens.COLORS.danger,
            theme_font_size="Custom",
            font_size=dp(tokens.TYPE.body.size),
            size_hint_y=None,
            height=dp(24),
        )
        card.add_content(self._validation_label)

        actions = MDBoxLayout(orientation="horizontal", adaptive_height=True, spacing=dp(8))
        if str(row.get("decision") or "pending").lower() == "pending":
            actions.add_widget(self._action_button("Approve", "filled", lambda: self._decide("approved")))
            actions.add_widget(self._action_button("Reject", "outlined", lambda: self._decide("rejected")))
        destination = self._related_destination(row)
        if destination:
            actions.add_widget(
                self._action_button(f"Open {destination}", "outlined", lambda: self._open_related(row))
            )
        card.add_content(actions)

        scroll = MDScrollView(bar_width=dp(6), do_scroll_x=False)
        scroll.add_widget(card)
        self.ids.detail_slot.add_widget(scroll)

    @staticmethod
    def _action_button(label: str, style: str, on_press: Any) -> MDButton:
        return MDButton(
            MDButtonText(text=label),
            style=style,
            size_hint=(None, None),
            height=dp(40),
            width=dp(140),
            on_release=lambda _instance: on_press(),
        )

    def _on_comment_text(self, _instance: Any, value: str) -> None:
        self._draft_comment = value

    def _open_related(self, row: dict[str, Any] | None = None) -> None:
        row = row or self._selected or {}
        destination = self._related_destination(row)
        if destination and self.app is not None and hasattr(self.app, "show"):
            self.app.show(destination)

    # -- decisions ------------------------------------------------------------

    def _decide(self, decision: str) -> None:
        """Post a decision; rejection requires an explicit reason."""
        if self._selected is None:
            return
        comment = (self._draft_comment or "").strip()
        if decision == "rejected" and not comment:
            self._validation_message = "A reason is required to reject an approval."
            self.render_detail()
            return

        try:
            client.post(
                f"approvals/{self._selected['id']}/decision/",
                json={"decision": decision, "comments": comment},
            )
        except DokuAPIError as exc:
            self._validation_message = exc.message
            self.render_detail()
            return

        self._validation_message = ""
        self._draft_comment = ""
        self._filter = decision
        self.refresh()
        if self.app is not None and hasattr(self.app, "refresh_nav_badges"):
            self.app.refresh_nav_badges()

    # Kept as state so a validation failure can re-render without losing input.
    _validation_message = ""
