"""Printing Centre — production queue board and job details workspace.

Layout: ``printing_screen.kv``.  The board groups jobs by the backend's
``JobStatus`` values; the detail column is reserved for the selected job and
will be populated in the following T5 cycle.
"""

from __future__ import annotations

from typing import Any

from kivy.metrics import dp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.label import MDLabel
from kivymd.uix.scrollview import MDScrollView

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView, error_state
from doku_ui import tokens
from doku_ui.components import DokuCard

_C = tokens.COLORS
_T = tokens.TYPE
_SP = tokens.SPACING

#: Job detail sections from spec §18.1 that the backend actually supplies.
SECTIONS = [
    ("overview", "Overview"),
    ("specifications", "Specifications"),
    ("quotations", "Quotations"),
    ("production", "Production"),
    ("quality", "Quality Control"),
    ("files", "Files"),
]

#: Backend JobStatus values, in production order (printing/models.py).
STATUSES = [
    "Received",
    "Quotation Pending",
    "Awaiting Customer Approval",
    "Confirmed",
    "Queued",
    "In Production",
    "Quality Check",
    "Ready for Collection",
    "Completed",
    "Cancelled",
]


class PrintingView(DokuView):
    """Status-grouped production queue with a job detail column."""

    _PAGE_SIZE = 100

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        self._rows: list[dict[str, Any]] = []
        self._status = "all"
        self._selected: dict[str, Any] | None = None
        self._detail: dict[str, Any] | None = None
        self._extras: dict[str, list[dict[str, Any]]] = {}
        self._section_errors: dict[str, str] = {}
        self._section = "overview"
        self.refresh()

    # -- fetching / rendering ------------------------------------------------

    def refresh(self) -> None:
        """Reload jobs for the active status and re-render every slot."""
        self.ids.filter_slot.clear_widgets()
        self.ids.board_slot.clear_widgets()
        self.ids.detail_slot.clear_widgets()

        params: dict[str, Any] = {"page": 1, "page_size": self._PAGE_SIZE}
        if self._status != "all":
            params["status"] = self._status
        try:
            payload = client.get("printing/jobs/", params=params)
        except DokuAPIError as exc:
            self.ids.board_slot.add_widget(error_state(exc))
            self._render_detail_placeholder()
            return

        rows = payload.get("data") or []
        self._rows = [dict(row) for row in rows if isinstance(row, dict)]
        if self._selected is not None:
            selected_id = self._selected.get("id")
            self._selected = next(
                (row for row in self._rows if row.get("id") == selected_id),
                None,
            )
        self.render_filters()
        self.render_board()
        self.render_detail()

    def render_filters(self) -> None:
        """Queue heading, intake action and status chips."""
        header = MDBoxLayout(
            orientation="horizontal",
            adaptive_height=True,
            spacing=dp(_SP.sm),
        )
        header.add_widget(
            MDLabel(
                text="Production queue",
                size_hint_y=None,
                height=dp(32),
                bold=True,
                theme_text_color="Custom",
                text_color=_C.on_surface,
                theme_font_size="Custom",
                font_size=dp(_T.body.size),
            )
        )
        header.add_widget(self._action_button("New print job", self._open_intake))
        self.ids.filter_slot.add_widget(header)

        scroll = MDScrollView(
            do_scroll_y=False,
            bar_width=dp(4),
            size_hint_y=None,
            height=dp(44),
        )
        row = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.sm),
            adaptive_width=True,
            size_hint_x=None,
        )
        options = [("all", "All")] + [(status, status) for status in STATUSES]
        for value, label in options:
            row.add_widget(
                self._chip(label, value == self._status, lambda choice=value: self.set_status(choice))
            )
        scroll.add_widget(row)
        self.ids.filter_slot.add_widget(scroll)

    def render_board(self) -> None:
        """Render one column per status, with job cards inside each column."""
        board = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(12),
            adaptive_width=True,
            size_hint_x=None,
            padding=[dp(4), dp(4)],
        )
        statuses = STATUSES if self._status == "all" else [self._status]
        for status in statuses:
            rows = [row for row in self._rows if row.get("job_status") == status]
            board.add_widget(self._column(status, rows))
        self.ids.board_slot.add_widget(board)

    def _column(self, status: str, rows: list[dict[str, Any]]) -> MDBoxLayout:
        column = MDBoxLayout(
            orientation="vertical",
            spacing=dp(_SP.sm),
            size_hint=(None, 1),
            width=dp(244),
        )
        column.add_widget(
            MDLabel(
                text=f"{status.upper()}   ({len(rows)})",
                size_hint_y=None,
                height=dp(32),
                bold=True,
                theme_text_color="Custom",
                text_color=_C.on_surface,
                theme_font_size="Custom",
                font_size=dp(_T.body.size),
            )
        )
        if not rows:
            column.add_widget(
                MDLabel(
                    text="No jobs",
                    size_hint_y=None,
                    height=dp(24),
                    theme_text_color="Custom",
                    text_color=_C.on_surface_muted,
                    theme_font_size="Custom",
                    font_size=dp(_T.caption.size),
                )
            )
            return column
        for row in rows:
            column.add_widget(self._job_card(row))
        return column

    def _job_card(self, row: dict[str, Any]) -> DokuCard:
        card = DokuCard(title=str(row.get("job_number") or "Job"))
        for label, value in (
            ("Title", str(row.get("job_title") or "—")),
            ("Customer", str(row.get("customer_name") or "Walk-in")),
            ("Priority", str(row.get("priority") or "Normal")),
            ("Due", str(tokens.format_datetime(row.get("expected_completion_at")))),
        ):
            card.add_content(self._field(label, value))
        card.add_content(self._action_button("Open details", lambda: self._open_detail(row)))
        return card

    # -- detail ---------------------------------------------------------------

    def _render_detail_placeholder(self) -> None:
        self.ids.detail_slot.add_widget(
            DokuCard(
                title="Job details",
                body="Select a job in the queue to see its full details.",
            )
        )

    def _fetch_related(self, path: str, section: str, label: str) -> list[dict[str, Any]]:
        """Fetch one related list and record failures for the detail section."""
        try:
            payload = client.get(path)
        except DokuAPIError as exc:
            self._section_errors[section] = f"{label} could not be loaded: {exc.message}"
            return []
        rows = payload.get("data") or []
        return [dict(row) for row in rows if isinstance(row, dict)]

    def _open_detail(self, row: dict[str, Any]) -> None:
        """Load the full job and its related records, then render the workspace."""
        job_id = row.get("id")
        if not job_id:
            return
        self._selected = dict(row)
        self._section = "overview"
        self.ids.detail_slot.clear_widgets()
        self.ids.detail_slot.add_widget(
            DokuCard(title="Job details", body="Loading job details…")
        )

        try:
            payload = client.get(f"printing/jobs/{job_id}/")
        except DokuAPIError as exc:
            self.ids.detail_slot.clear_widgets()
            self.ids.detail_slot.add_widget(error_state(exc, "The job could not be loaded."))
            return
        self._detail = dict(payload.get("data") or row)
        self._section_errors = {}
        self._extras = {
            "production": self._fetch_related(
                f"printing/jobs/{job_id}/production/", "production", "Production records"
            ),
            "quality": self._fetch_related(
                f"printing/jobs/{job_id}/quality-checks/", "quality", "Quality checks"
            ),
            "files": self._fetch_related(
                f"printing/jobs/{job_id}/files/", "files", "Files"
            ),
        }
        self.render_detail()

    def render_detail(self) -> None:
        """Render the sectioned workspace for the selected job."""
        self.ids.detail_slot.clear_widgets()
        row = self._detail or self._selected
        if row is None:
            self._render_detail_placeholder()
            return

        scroll = MDScrollView(bar_width=dp(6), do_scroll_x=False)
        card = DokuCard(
            title=f"{row.get('job_number') or 'Job'} · {row.get('job_title') or ''}".strip(" ·")
        )
        card.add_content(self._section_switcher())
        card.add_content(self._section_content(row))
        scroll.add_widget(card)
        self.ids.detail_slot.add_widget(scroll)

    def _section_switcher(self) -> MDScrollView:
        scroll = MDScrollView(
            do_scroll_y=False,
            bar_width=dp(4),
            size_hint_y=None,
            height=dp(44),
        )
        row = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.sm),
            adaptive_width=True,
            size_hint_x=None,
        )
        for key, label in SECTIONS:
            row.add_widget(
                self._chip(label, key == self._section, lambda value=key: self.set_section(value))
            )
        scroll.add_widget(row)
        return scroll

    def set_section(self, section: str) -> None:
        """Switch the detail section without refetching the job."""
        if section not in {key for key, _ in SECTIONS} or section == self._section:
            return
        self._section = section
        self.render_detail()

    def _section_content(self, row: dict[str, Any]) -> MDBoxLayout:
        box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(6),
            adaptive_height=True,
            size_hint_y=None,
        )
        error = self._section_errors.get(self._section)
        if error:
            box.add_widget(self._empty(error))
            return box
        if self._section == "overview":
            pairs = [
                ("Job", str(row.get("job_number") or "—")),
                ("Title", str(row.get("job_title") or "—")),
                ("Customer", str(row.get("customer_name") or "Walk-in")),
                ("Status", str(row.get("job_status") or "—")),
                ("Priority", str(row.get("priority") or "Normal")),
                ("Branch", str(row.get("branch_name") or "—")),
                ("Received by", str(row.get("received_by_name") or "—")),
                ("Assigned to", str(row.get("assigned_to_name") or "Unassigned")),
                ("Received", str(tokens.format_datetime(row.get("received_at")))),
                ("Due", str(tokens.format_datetime(row.get("expected_completion_at")))),
                ("Description", str(row.get("job_description") or "—")),
            ]
            for label, value in pairs:
                box.add_widget(self._field(label, value))
            return box

        if self._section == "specifications":
            spec = row.get("specification") or {}
            if not spec:
                box.add_widget(self._empty("No production specification recorded."))
                return box
            for label, value in (
                ("Document", str(spec.get("document_type") or "—")),
                ("Paper size", str(spec.get("paper_size") or "—")),
                ("Paper type", str(spec.get("paper_type") or "—")),
                ("Colour", str(spec.get("colour_mode") or "—")),
                ("Orientation", str(spec.get("orientation") or "—")),
                ("Pages", str(spec.get("page_count") or "—")),
                ("Copies", str(spec.get("copies") or "—")),
                ("Finishing", str(spec.get("finishing_type") or "—")),
                ("Instructions", str(spec.get("special_instructions") or "—")),
            ):
                box.add_widget(self._field(label, value))
            return box

        if self._section == "quotations":
            quotes = row.get("quotations") or []
            if not quotes:
                box.add_widget(self._empty("No quotation recorded for this job."))
                return box
            for quote in quotes:
                box.add_widget(self._field("Quotation", str(quote.get("quotation_number") or "—")))
                box.add_widget(self._field("Status", str(quote.get("quotation_status") or "—")))
                box.add_widget(self._field("Total", str(quote.get("total") or "—")))
                box.add_widget(self._field("Currency", str(quote.get("currency_code") or "—")))
                box.add_widget(self._field("Prepared by", str(quote.get("prepared_by_name") or "—")))
                box.add_widget(self._field("Notes", str(quote.get("notes") or "—")))
            return box

        if self._section == "production":
            records = self._extras.get("production") or []
            if not records:
                box.add_widget(self._empty("No production records recorded."))
                return box
            for record in records:
                box.add_widget(self._field("Status", str(record.get("production_status") or "—")))
                box.add_widget(self._field("Operator", str(record.get("assigned_to_name") or "Unassigned")))
                box.add_widget(self._field("Started", str(tokens.format_datetime(record.get("started_at")))))
                completed = str(tokens.format_datetime(record.get("completed_at")))
                box.add_widget(self._field("Completed", completed))
                box.add_widget(self._field("Notes", str(record.get("notes") or "—")))
            return box

        if self._section == "quality":
            checks = self._extras.get("quality") or []
            if not checks:
                box.add_widget(self._empty("No quality checks recorded."))
                return box
            for check in checks:
                box.add_widget(self._field("Result", str(check.get("result") or "—")))
                box.add_widget(self._field("Checked by", str(check.get("checked_by_name") or "—")))
                box.add_widget(self._field("Comments", str(check.get("comments") or "—")))
                box.add_widget(self._field("Checked", str(tokens.format_datetime(check.get("created_at")))))
            return box

        files = self._extras.get("files") or []
        if not files:
            box.add_widget(self._empty("No files attached to this job."))
            return box
        for file_row in files:
            box.add_widget(self._field("File", str(file_row.get("original_filename") or "—")))
            box.add_widget(self._field("Role", str(file_row.get("file_role") or "—")))
            box.add_widget(self._field("Uploaded by", str(file_row.get("uploaded_by") or "—")))
            box.add_widget(self._field("Uploaded", str(tokens.format_datetime(file_row.get("created_at")))))
        return box

    @staticmethod
    def _empty(message: str) -> MDLabel:
        return MDLabel(
            text=message,
            size_hint_y=None,
            height=dp(28),
            theme_text_color="Custom",
            text_color=_C.on_surface_muted,
            theme_font_size="Custom",
            font_size=dp(_T.body.size),
        )

    # -- widgets -------------------------------------------------------------

    @staticmethod
    def _field(label: str, value: str) -> MDBoxLayout:
        line = MDBoxLayout(
            orientation="horizontal",
            adaptive_height=True,
            spacing=dp(8),
        )
        line.add_widget(
            MDLabel(
                text=f"{label}:",
                bold=True,
                size_hint_x=0.34,
                size_hint_y=None,
                height=dp(20),
                theme_text_color="Custom",
                text_color=_C.on_surface_muted,
                theme_font_size="Custom",
                font_size=dp(_T.caption.size),
            )
        )
        value_label = MDLabel(
            text=value,
            size_hint_x=0.66,
            size_hint_y=None,
            height=dp(20),
            theme_text_color="Custom",
            text_color=_C.on_surface,
            theme_font_size="Custom",
            font_size=dp(_T.caption.size),
        )
        value_label.bind(
            width=lambda instance, width: setattr(instance, "text_size", (width, None))
        )
        line.add_widget(value_label)
        return line

    @staticmethod
    def _chip(label: str, active: bool, on_press: Any) -> MDButton:
        button = MDButton(
            style="filled" if active else "outlined",
            size_hint=(None, None),
            height=dp(36),
            width=dp(max(76, len(label) * 8)),
            on_release=lambda _instance: on_press(),
        )
        button.add_widget(
            MDButtonText(
                text=label,
                text_color=_C.on_primary if active else _C.on_surface,
            )
        )
        return button

    @staticmethod
    def _action_button(label: str, on_press: Any) -> MDButton:
        button = MDButton(
            style="text",
            size_hint_y=None,
            height=dp(32),
            on_release=lambda _instance: on_press(),
        )
        button.add_widget(MDButtonText(text=label))
        return button

    def set_status(self, status: str) -> None:
        """Switch the queue filter; the backend re-runs the status query."""
        if status == self._status:
            return
        self._status = status
        self._selected = None
        self.refresh()

    def _open_intake(self) -> None:
        """Launch the six-stage new-job wizard."""
        self.app.show("New Print Job")
