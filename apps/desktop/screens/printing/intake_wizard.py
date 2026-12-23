"""Six-stage print job intake wizard (spec §6.1)."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any

from kivy.metrics import dp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView
from doku_ui import tokens
from doku_ui.components import DokuCard

_C = tokens.COLORS
_T = tokens.TYPE
_SP = tokens.SPACING

STAGES = [
    "Customer",
    "Files",
    "Print Requirements",
    "Production Options",
    "Quotation",
    "Confirmation",
]

_FIELD_KEYS = [
    "customer_search",
    "branch_id",
    "job_title",
    "job_description",
    "expected_date",
    "priority",
    "page_count",
    "copies",
    "document_type",
    "paper_size",
    "paper_type",
    "colour_mode",
    "orientation",
    "finishing_type",
    "special_instructions",
    "subtotal",
    "discount",
    "tax",
    "quote_notes",
    "approval_evidence",
]


class PrintIntakeWizardView(DokuView):
    """Guides the employee from customer selection to quotation approval."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        self._stage = 0
        self._state: dict[str, str] = {key: "" for key in _FIELD_KEYS}
        self._state["priority"] = "Normal"
        self._customers: list[dict[str, Any]] = []
        self._customer_id: str | None = None
        self._customer_name = "Walk-in"
        self._error: str | None = None
        self._created_job: dict[str, Any] | None = None
        self._created_quotation: dict[str, Any] | None = None
        self.render()

    # -- stage plumbing -------------------------------------------------------

    def render(self) -> None:
        """Rebuild the progress indicator, stage form and actions from state."""
        self.ids.progress_slot.clear_widgets()
        self.ids.form_slot.clear_widgets()
        self.ids.action_slot.clear_widgets()

        self.ids.progress_slot.add_widget(
            MDLabel(
                text=f"Step {self._stage + 1} of {len(STAGES)} — {STAGES[self._stage]}",
                size_hint_y=None,
                height=dp(28),
                bold=True,
                theme_text_color="Custom",
                text_color=_C.on_surface,
                theme_font_size="Custom",
                font_size=dp(_T.body.size),
            )
        )

        card = DokuCard(title=STAGES[self._stage])
        card.add_content(self._stage_content())
        self.ids.form_slot.add_widget(card)
        self._render_actions()

    def _stage_content(self) -> MDBoxLayout:
        box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(_SP.sm),
            adaptive_height=True,
            size_hint_y=None,
        )
        builders = [
            self._customer_content,
            self._files_content,
            self._requirements_content,
            self._options_content,
            self._quotation_content,
            self._confirmation_content,
        ]
        builders[self._stage](box)
        if self._error:
            box.add_widget(self._error_label())
        return box

    def _render_actions(self) -> None:
        if self._created_job is not None:
            self.ids.action_slot.add_widget(
                self._action_button("Back to queue", self._cancel, style="outlined")
            )
            return
        if self._stage > 0:
            self.ids.action_slot.add_widget(
                self._action_button("Back", self._back, style="outlined")
            )
        if self._stage < len(STAGES) - 1:
            self.ids.action_slot.add_widget(self._action_button("Next", self._next))
        else:
            self.ids.action_slot.add_widget(
                self._action_button("Create job & quotation", self._create)
            )
        self.ids.action_slot.add_widget(
            self._action_button("Cancel", self._cancel, style="text")
        )

    def _next(self) -> None:
        self._error = None
        self._stage = min(self._stage + 1, len(STAGES) - 1)
        self.render()

    def _back(self) -> None:
        self._error = None
        self._stage = max(self._stage - 1, 0)
        self.render()

    def _cancel(self) -> None:
        self.app.show("Printing & Orders")

    # -- stage forms ----------------------------------------------------------

    def _customer_content(self, box: MDBoxLayout) -> None:
        box.add_widget(self._text_field("customer_search", "Search by customer name or phone"))
        box.add_widget(self._action_button("Search customers", self._search_customers, style="outlined"))
        box.add_widget(
            self._label(f"Selected customer: {self._customer_name}", bold=True)
        )
        box.add_widget(
            self._action_button("Walk-in customer", self._select_walk_in, style="text")
        )
        for customer in self._customers:
            label = str(customer.get("display_name") or "Customer")
            phone = str(customer.get("phone_number") or "")
            box.add_widget(
                self._action_button(
                    f"{label} · {phone}".rstrip(" ·"),
                    lambda row=customer: self._select_customer(row),
                    style="text",
                )
            )
        box.add_widget(
            self._text_field("branch_id", "Branch ID (blank = first available branch)")
        )

    def _files_content(self, box: MDBoxLayout) -> None:
        box.add_widget(self._label("Supported document types", bold=True))
        box.add_widget(
            self._label("PDF, DOCX, DOC, XLSX, XLS, PPTX, PPT, JPG, JPEG, PNG, TIFF")
        )
        box.add_widget(
            self._label(
                "File import is not available in this build. No files are attached; "
                "continue to specify the production requirements."
            )
        )

    def _requirements_content(self, box: MDBoxLayout) -> None:
        box.add_widget(self._text_field("job_title", "Job title"))
        box.add_widget(
            self._text_field("job_description", "Job description", multiline=True)
        )
        box.add_widget(self._text_field("expected_date", "Expected date (YYYY-MM-DD)"))
        box.add_widget(self._text_field("priority", "Priority (Low / Normal / High)"))
        box.add_widget(self._text_field("page_count", "Page count"))
        box.add_widget(self._text_field("copies", "Copies"))

    def _options_content(self, box: MDBoxLayout) -> None:
        for key, hint in (
            ("document_type", "Document type"),
            ("paper_size", "Paper size"),
            ("paper_type", "Paper type"),
            ("colour_mode", "Colour mode (Colour / Monochrome)"),
            ("orientation", "Orientation (Portrait / Landscape)"),
            ("finishing_type", "Finishing"),
            ("special_instructions", "Special instructions"),
        ):
            box.add_widget(self._text_field(key, hint))

    def _quotation_content(self, box: MDBoxLayout) -> None:
        box.add_widget(self._text_field("subtotal", "Subtotal"))
        box.add_widget(self._text_field("discount", "Discount"))
        box.add_widget(self._text_field("tax", "Tax"))
        box.add_widget(self._text_field("quote_notes", "Quotation notes"))
        box.add_widget(
            self._label(
                "The backend calculates the total and records the quotation; "
                "no universal price list is hardcoded here."
            )
        )

    def _confirmation_content(self, box: MDBoxLayout) -> None:
        if self._created_quotation is not None:
            quote = self._created_quotation
            job = self._created_job or {}
            for label, value in (
                ("Job", str(job.get("job_number") or "—")),
                ("Quotation", str(quote.get("quotation_number") or "—")),
                ("Status", str(quote.get("quotation_status") or "—")),
                ("Subtotal", str(quote.get("subtotal") or "—")),
                ("Discount", str(quote.get("discount") or "—")),
                ("Tax", str(quote.get("tax") or "—")),
                ("Total", str(quote.get("total") or "—")),
            ):
                box.add_widget(self._line(label, value))
            status = str(quote.get("quotation_status") or "")
            if status in {"Approved", "Rejected"}:
                box.add_widget(
                    self._label(
                        f"Customer approval recorded as {status}. "
                        "This is employee-recorded approval, not an independent digital signature."
                    )
                )
                return
            box.add_widget(
                self._label(
                    "Record employee-observed customer approval; this is not an "
                    "independent digital signature."
                )
            )
            box.add_widget(
                self._text_field(
                    "approval_evidence", "Approval evidence (who received it and when)"
                )
            )
            box.add_widget(
                self._action_button("Approve", self._approve_quotation, style="filled")
            )
            box.add_widget(
                self._action_button("Reject", self._reject_quotation, style="outlined")
            )
            return

        for label, value in (
            ("Customer", self._customer_name),
            ("Job", self._state.get("job_title") or "—"),
            ("Expected", self._state.get("expected_date") or "—"),
            ("Paper", self._state.get("paper_size") or "—"),
            ("Copies", self._state.get("copies") or "—"),
            ("Subtotal", self._state.get("subtotal") or "—"),
            ("Discount", self._state.get("discount") or "—"),
            ("Tax", self._state.get("tax") or "—"),
        ):
            box.add_widget(self._line(label, str(value)))
        box.add_widget(
            self._label(
                "Creating the job and quotation records the quotation as awaiting "
                "customer approval. Approve or reject it on the next screen."
            )
        )

    # -- customers ------------------------------------------------------------

    def _search_customers(self) -> None:
        try:
            payload = client.get(
                "customers/",
                params={"search": self._state.get("customer_search", ""), "page_size": 20},
            )
        except DokuAPIError as exc:
            self._error = exc.message
            self.render()
            return
        self._error = None
        self._customers = [dict(row) for row in payload.get("data") or [] if isinstance(row, dict)]
        self.render()

    def _select_customer(self, customer: dict[str, Any]) -> None:
        self._customer_id = str(customer.get("id")) if customer.get("id") else None
        self._customer_name = str(
            customer.get("display_name")
            or customer.get("organisation_name")
            or "Customer"
        )
        self.render()

    def _select_walk_in(self) -> None:
        self._customer_id = None
        self._customer_name = "Walk-in"
        self.render()

    # -- persistence ----------------------------------------------------------

    def _validate_amounts(self) -> None:
        for key, label in (("subtotal", "Subtotal"), ("discount", "Discount"), ("tax", "Tax")):
            value = self._state.get(key, "").strip()
            if not value:
                if key == "subtotal":
                    raise ValueError("A subtotal is required.")
                continue
            try:
                amount = Decimal(value)
            except InvalidOperation as exc:
                raise ValueError(f"{label} must be a number.") from exc
            if amount < 0:
                raise ValueError(f"{label} cannot be negative.")

    def _resolve_branch_id(self) -> str:
        branch_id = self._state.get("branch_id", "").strip()
        if branch_id:
            return branch_id
        payload = client.get("organisation/branches/", params={"page_size": 20})
        branches = [row for row in payload.get("data") or [] if isinstance(row, dict)]
        if not branches:
            raise ValueError("No branch is available for this job.")
        return str(branches[0]["id"])

    def _job_payload(self) -> dict[str, Any]:
        title = self._state.get("job_title", "").strip()
        if not title:
            raise ValueError("A job title is required.")
        self._validate_amounts()

        date_text = self._state.get("expected_date", "").strip()
        specification: dict[str, Any] = {}
        for key in (
            "document_type",
            "paper_size",
            "paper_type",
            "colour_mode",
            "orientation",
            "finishing_type",
            "special_instructions",
        ):
            value = self._state.get(key, "").strip()
            if value:
                specification[key] = value
        for key in ("page_count", "copies"):
            value = self._state.get(key, "").strip()
            if value:
                try:
                    specification[key] = int(value)
                except ValueError as exc:
                    raise ValueError(f"{key.replace('_', ' ').title()} must be a whole number.") from exc

        return {
            "branch": self._resolve_branch_id(),
            "customer": self._customer_id,
            "job_title": title,
            "job_description": self._state.get("job_description", ""),
            "priority": self._state.get("priority", "").strip() or "Normal",
            "expected_completion_at": f"{date_text}T17:00:00" if date_text else None,
            "specification": specification,
        }

    def _create(self) -> None:
        """Create the job and its quotation; the backend owns status changes."""
        try:
            if self._created_job is None:
                created = client.post("printing/jobs/", json=self._job_payload())
                self._created_job = dict(created.get("data") or {})
            if self._created_quotation is None:
                job_id = (self._created_job or {}).get("id")
                if not job_id:
                    raise ValueError("The created job did not have an id.")
                created_quote = client.post(
                    "printing/quotations/",
                    json={
                        "job": job_id,
                        "subtotal": self._state.get("subtotal", "").strip(),
                        "discount": self._state.get("discount", "").strip() or "0.00",
                        "tax": self._state.get("tax", "").strip() or "0.00",
                        "notes": self._state.get("quote_notes", ""),
                    },
                )
                self._created_quotation = dict(created_quote.get("data") or {})
        except (DokuAPIError, ValueError) as exc:
            self._error = exc.message if isinstance(exc, DokuAPIError) else str(exc)
            self.render()
            return
        self._error = None
        self.render()

    def _approve_quotation(self) -> None:
        self._record_approval("Approved")

    def _reject_quotation(self) -> None:
        self._record_approval("Rejected")

    def _record_approval(self, decision: str) -> None:
        """Record employee-observed customer approval against the quotation."""
        quote = self._created_quotation or {}
        quote_id = quote.get("id")
        if not quote_id:
            self._error = "There is no quotation to approve."
            self.render()
            return
        reason = self._state.get("approval_evidence", "").strip()
        if not reason:
            self._error = "Record who received the customer decision and when."
            self.render()
            return
        try:
            payload = client.post(
                f"printing/quotations/{quote_id}/approve/",
                json={"decision": decision, "reason": reason},
            )
        except DokuAPIError as exc:
            self._error = exc.message
            self.render()
            return
        self._error = None
        self._created_quotation = dict(payload.get("data") or quote)
        self.render()

    # -- widgets --------------------------------------------------------------

    def _text_field(self, key: str, hint: str, *, multiline: bool = False) -> MDTextField:
        field = MDTextField(
            MDTextFieldHintText(text=hint),
            mode="outlined",
            size_hint_y=None,
            height=dp(96 if multiline else 56),
            multiline=multiline,
        )
        field.text = self._state.get(key, "")
        field.bind(text=lambda _instance, value, field_key=key: self._state.__setitem__(field_key, value))
        return field

    def _label(self, text: str, *, bold: bool = False) -> MDLabel:
        return MDLabel(
            text=text,
            size_hint_y=None,
            height=dp(28),
            bold=bold,
            theme_text_color="Custom",
            text_color=_C.on_surface_muted,
            theme_font_size="Custom",
            font_size=dp(_T.caption.size if not bold else _T.body.size),
        )

    def _line(self, label: str, value: str) -> MDBoxLayout:
        line = MDBoxLayout(orientation="horizontal", adaptive_height=True, spacing=dp(8))
        line.add_widget(
            MDLabel(
                text=f"{label}:",
                bold=True,
                size_hint_x=0.34,
                size_hint_y=None,
                height=dp(24),
                theme_text_color="Custom",
                text_color=_C.on_surface_muted,
                theme_font_size="Custom",
                font_size=dp(_T.caption.size),
            )
        )
        line.add_widget(
            MDLabel(
                text=value,
                size_hint_x=0.66,
                size_hint_y=None,
                height=dp(24),
                theme_text_color="Custom",
                text_color=_C.on_surface,
                theme_font_size="Custom",
                font_size=dp(_T.caption.size),
            )
        )
        return line

    def _error_label(self) -> MDLabel:
        label = self._label(self._error or "", bold=True)
        label.text_color = _C.danger
        return label

    def _action_button(self, label: str, on_press: Any, *, style: str = "filled") -> MDButton:
        button = MDButton(
            style=style,
            size_hint=(None, None),
            height=dp(40),
            width=dp(max(112, len(label) * 8)),
            on_release=lambda _instance: on_press(),
        )
        button.add_widget(MDButtonText(text=label))
        return button
