"""Point of Sale terminal — behaviour.

Layout: ``pos_screen.kv``.  A two-pane terminal:

* LEFT — product search (``GET products/?search=...&page_size=20``) and the
  result list.  Clicking a result (or pressing Enter in the search field) adds
  the product to the cart.
* RIGHT — branch/customer context, the cart (qty +/- and remove per line), a
  display-only subtotal and the action row (Hold / Clear / Add Customer /
  Checkout — Checkout is the single primary action).

Checkout opens the payment dialog, then POSTs ``sales/`` with string
quantities and POSTs ``sales/{id}/complete/`` with the payment.  The backend
recomputes every authoritative total; the subtotal shown here is only the sum
of the line amounts for display.  Held sales live in a module-level list (with
their product payloads) so they survive navigation — the view is rebuilt on
every visit.
"""

from __future__ import annotations

from collections.abc import Callable
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Any

from kivy.animation import Animation
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.properties import ObjectProperty, StringProperty
from kivy.uix.behaviors import ButtonBehavior
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonIcon, MDButtonText
from kivymd.uix.card import MDCard
from kivymd.uix.dialog import (
    MDDialog,
    MDDialogButtonContainer,
    MDDialogContentContainer,
    MDDialogHeadlineText,
    MDDialogSupportingText,
)
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView, error_state
from doku_ui import tokens
from doku_ui.components import (
    DokuConfirmDialog,
    DokuEmptyState,
    DokuFormField,
    DokuToast,
)

PAYMENT_METHODS = ("Cash", "Bank Transfer", "EFTPOS", "Digital")
_QUANTITY = Decimal("0.001")
_MONEY = Decimal("0.01")
_QUANTITY_STEP = Decimal("1.000")
_SEARCH_DEBOUNCE = 0.35

#: Held tickets survive navigation because views are rebuilt per visit.
#: Each ticket stores its own product payloads, so a restored line can still
#: be rendered and re-priced without re-fetching the catalogue.
HELD_SALES: list[dict[str, Any]] = []


def _quantity_text(qty: Decimal) -> str:
    """Quantities always travel as 3-decimal strings."""
    return f"{qty.quantize(_QUANTITY)}"


def _money_text(amount: Decimal) -> str:
    return f"{amount.quantize(_MONEY, rounding=ROUND_HALF_UP)}"


def _parse_decimal(text: Any) -> Decimal | None:
    try:
        return Decimal(str(text).strip())
    except (InvalidOperation, AttributeError):
        return None


def _to_decimal(value: Any) -> Decimal:
    parsed = _parse_decimal(value)
    return parsed if parsed is not None else Decimal("0")


# ---------------------------------------------------------------------------
# Row widgets (layout rules live in pos_screen.kv)
# ---------------------------------------------------------------------------


class ResultRow(MDBoxLayout, ButtonBehavior):
    """One catalogue/customer/branch row: detail, reference, trailing text."""

    name = StringProperty("")
    sku = StringProperty("")
    price_text = StringProperty("")
    on_add = ObjectProperty(None, allownone=True)

    def __init__(self, **kwargs: Any):
        kwargs.setdefault("orientation", "horizontal")
        kwargs.setdefault("size_hint_y", None)
        kwargs.setdefault("height", dp(52))
        kwargs.setdefault("padding", [dp(12), dp(6), dp(12), dp(6)])
        kwargs.setdefault("spacing", dp(12))
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("md_bg_color", tokens.COLORS.surface_0)
        kwargs.setdefault("radius", [dp(8)] * 4)
        super().__init__(**kwargs)
        self._normal_bg = tokens.COLORS.surface_0
        self._pressed_bg = tokens.COLORS.table_row_hover

    def on_press(self) -> None:
        """Immediate press feedback (≤150 ms rule)."""

        self.md_bg_color = self._pressed_bg

    def on_release(self) -> None:
        self.md_bg_color = self._normal_bg
        if callable(self.on_add):
            self.on_add()


class CartLine(MDBoxLayout):
    """One cart line: name/total on top, qty stepper and remove below."""

    name = StringProperty("")
    sku = StringProperty("")
    quantity_text = StringProperty("")
    total_text = StringProperty("")
    on_dec = ObjectProperty(None, allownone=True)
    on_inc = ObjectProperty(None, allownone=True)
    on_remove = ObjectProperty(None, allownone=True)

    def dec(self) -> None:
        if callable(self.on_dec):
            self.on_dec()

    def inc(self) -> None:
        if callable(self.on_inc):
            self.on_inc()

    def remove(self) -> None:
        if callable(self.on_remove):
            self.on_remove()


class HeldTicket(MDCard, ButtonBehavior):
    """A held-sale chip; releasing it restores the ticket into the cart."""

    label = StringProperty("")
    on_restore = ObjectProperty(None, allownone=True)

    def __init__(self, **kwargs: Any):
        kwargs.setdefault("orientation", "horizontal")
        kwargs.setdefault("style", "filled")
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("md_bg_color", tokens.COLORS.primary_soft)
        kwargs.setdefault("radius", [dp(8)] * 4)
        kwargs.setdefault("padding", [dp(10), dp(6), dp(10), dp(6)])
        kwargs.setdefault("size_hint_y", None)
        kwargs.setdefault("height", dp(44))
        super().__init__(**kwargs)
        self._normal_bg = tokens.COLORS.primary_soft
        self._pressed_bg = tokens.COLORS.primary_container

    def on_press(self) -> None:
        self.md_bg_color = self._pressed_bg

    def on_release(self) -> None:
        self.md_bg_color = self._normal_bg
        if callable(self.on_restore):
            self.on_restore()


# ---------------------------------------------------------------------------
# The screen
# ---------------------------------------------------------------------------


class PosView(DokuView):
    """Point of Sale terminal: search → cart → checkout."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        self._cart: dict[str, dict[str, Any]] = {}
        self._cart_order: list[str] = []
        self._results: list[dict[str, Any]] = []
        self._branches: list[dict[str, Any]] = []
        self._branch_id: str | None = getattr(client, "branch_id", None)
        self._branch_name: str = ""
        self._customer: dict[str, Any] | None = None
        self._search_job: Any = None
        self._customer_search_job: Any = None
        self._picker_dialog: MDDialog | None = None
        self._picker_slot: MDBoxLayout | None = None
        self._checkout_dialog: MDDialog | None = None
        self._amount_field: DokuFormField | None = None
        self._change_label: MDLabel | None = None
        self._method_buttons: dict[str, MDButton] = {}
        self._selected_method: str = "Cash"
        self._display_total_value: Decimal = Decimal("0")
        self._submitting = False

        Clock.schedule_once(self._animate_entrance, 0)

        self._load_branch()
        self._run_search("")
        self._refresh_cart()
        self._refresh_held()
        self._refresh_customer_label()

    # -- entrance ----------------------------------------------------------

    def _animate_entrance(self, *_args: Any) -> None:
        """One orchestrated entrance: catalogue first, then the till."""
        for name, delay in (("search_pane", 0.0), ("cart_card", 0.1)):
            pane = self.ids.get(name)
            if pane is None:
                continue
            pane.opacity = 0
            Clock.schedule_once(
                self._start_fade(pane), delay
            )

    @staticmethod
    def _start_fade(pane: Any) -> Callable[..., None]:
        animation = Animation(opacity=1, d=0.3, t="out_quad")
        return lambda *_args: animation.start(pane)

    # -- branch ------------------------------------------------------------

    def _load_branch(self) -> None:
        try:
            self._branches = client.paginate("organisation/branches/", page_size=50)
        except DokuAPIError:
            self._branches = []
        if self._branch_id:
            # A branch fixed by the session: resolve its display name if the
            # list is readable, but never override the context id.
            match = next(
                (b for b in self._branches if str(b.get("id")) == str(self._branch_id)),
                None,
            )
            if match is not None:
                self._branch_name = str(match.get("name") or "")
        else:
            active = [
                branch for branch in self._branches
                if branch.get("status") in (None, "", "active")
            ] or self._branches
            if len(active) == 1:
                self._select_branch(active[0], announce=False)
        self._refresh_branch_label()
        self._sync_buttons()

    def _select_branch(self, branch: dict[str, Any], announce: bool = True) -> None:
        self._branch_id = branch.get("id")
        self._branch_name = str(branch.get("name") or "")
        client.branch_id = self._branch_id  # mirrors business_id for every call
        self._refresh_branch_label()
        self._sync_buttons()
        if announce:
            DokuToast.show(
                f"Branch set to {self._branch_name or 'the selected branch'}.",
                kind="info",
            )

    def _refresh_branch_label(self) -> None:
        label = self.ids.branch_label
        if self._branch_name:
            label.text = self._branch_name
        elif self._branch_id:
            label.text = "Branch (from session)"
        elif self._branches:
            label.text = "Select a branch"
        else:
            label.text = "Branch unavailable"
        change = self.ids.branch_change_button
        if len(self._branches) > 1:
            if change.parent is None:
                self.ids.branch_box.add_widget(change)
        elif change.parent is not None:
            change.parent.remove_widget(change)

    def open_branch_picker(self) -> None:
        if not self._branches:
            DokuToast.show("No branches are available for this business.", kind="warning")
            return
        rows = [
            (
                str(branch.get("name") or "Branch"),
                str(branch.get("branch_code") or ""),
                lambda branch=branch: self._select_branch(branch),
            )
            for branch in self._branches
        ]
        self._open_picker(
            "Choose branch",
            "The branch the stock is sold from.",
            rows,
        )

    # -- customer ----------------------------------------------------------

    def open_customer_picker(self) -> None:
        self._open_picker(
            "Add Customer",
            "Search by name, number, phone or email. Leave empty for a walk-in sale.",
            None,
            searchable=True,
            on_search=self._schedule_customer_search,
        )

    def _schedule_customer_search(self, term: str) -> None:
        """Debounced customer lookup: keystrokes stay instant, queries wait."""
        if self._customer_search_job is not None:
            self._customer_search_job.cancel()
        self._customer_search_job = Clock.schedule_once(
            lambda *_: self._search_customers(term), _SEARCH_DEBOUNCE
        )

    def _search_customers(self, term: str) -> None:
        slot = self._picker_slot
        if slot is None:
            return
        slot.clear_widgets()
        params: dict[str, Any] = {"page_size": 20}
        if term.strip():
            params["search"] = term.strip()
        try:
            rows = client.paginate("customers/", page_size=20, params=params)
        except DokuAPIError as exc:
            slot.add_widget(error_state(exc, retry_hint="Try the search again."))
            return
        if not rows:
            slot.add_widget(DokuEmptyState(
                icon="account-search-outline",
                title="No customers match",
                message="Try another name or number — the sale can stay a walk-in.",
                compact=True,
            ))
            return
        for customer in rows:
            slot.add_widget(ResultRow(
                name=str(customer.get("display_name") or "Unnamed customer"),
                sku=str(customer.get("customer_number") or ""),
                price_text="",
                on_add=lambda selected=customer: self._pick_customer(selected),
            ))

    def _pick_customer(self, customer: dict[str, Any]) -> None:
        self._customer = customer
        self._close_picker()
        self._refresh_customer_label()
        DokuToast.show("Customer added to the sale.", kind="info")

    def clear_customer(self) -> None:
        self._customer = None
        self._refresh_customer_label()

    def _refresh_customer_label(self) -> None:
        label = self.ids.customer_label
        label.text = (
            str(self._customer.get("display_name") or "Customer")
            if self._customer else "Walk-in customer"
        )
        clear = self.ids.customer_clear_button
        if self._customer:
            if clear.parent is None:
                self.ids.customer_box.add_widget(clear)
        elif clear.parent is not None:
            clear.parent.remove_widget(clear)

    # -- shared picker dialog ------------------------------------------------

    def _open_picker(
        self,
        title: str,
        message: str,
        rows: list[tuple[str, str, Callable[[], Any]]] | None,
        *,
        searchable: bool = False,
        on_search: Callable[[str], Any] | None = None,
    ) -> None:
        self._close_picker()
        slot = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(4))
        self._picker_slot = slot
        inner = MDBoxLayout(
            orientation="vertical",
            adaptive_height=True,
            size_hint_y=None,
            spacing=dp(8),
            padding=[dp(4), dp(4), dp(4), dp(4)],
        )
        if searchable and on_search is not None:
            field = MDTextField(
                MDTextFieldHintText(text="Type to search"),
                mode="outlined",
                size_hint_y=None,
                height=dp(56),
            )
            field.bind(text=lambda instance, value: on_search(value))
            inner.add_widget(field)
        inner.add_widget(slot)
        if rows:
            for name, detail, on_pick in rows:
                slot.add_widget(ResultRow(
                    name=name,
                    sku=detail,
                    price_text="",
                    on_add=on_pick,
                ))
        cancel = MDButton(MDButtonText(text="Cancel"), style="text")
        cancel.bind(on_release=lambda *_: self._close_picker())
        self._picker_dialog = MDDialog(
            MDDialogHeadlineText(text=title),
            MDDialogSupportingText(text=message),
            MDDialogContentContainer(inner),
            MDDialogButtonContainer(cancel),
        )
        self._picker_dialog.open()

    def _close_picker(self, *_args: Any) -> None:
        if self._picker_dialog is not None:
            self._picker_dialog.dismiss()
            self._picker_dialog = None
        self._picker_slot = None

    # -- product search --------------------------------------------------------

    def schedule_search(self, term: str) -> None:
        """Debounced live search: keystrokes stay instant, queries wait 350 ms."""
        if self._search_job is not None:
            self._search_job.cancel()
        self._search_job = Clock.schedule_once(
            lambda *_: self._run_search(term), _SEARCH_DEBOUNCE
        )

    def _run_search(self, term: str, *_args: Any) -> None:
        slot = self.ids.results_slot
        slot.clear_widgets()
        params: dict[str, Any] = {"page_size": 20}
        if term.strip():
            params["search"] = term.strip()
        try:
            self._results = client.paginate("products/", page_size=20, params=params)
        except DokuAPIError as exc:
            self._results = []
            slot.add_widget(error_state(exc, retry_hint="Try the search again."))
            return
        if not self._results:
            slot.add_widget(DokuEmptyState(
                icon="magnify",
                title="No products match",
                message="Try a different name, SKU or barcode.",
                compact=True,
            ))
            return
        for product in self._results:
            slot.add_widget(ResultRow(
                name=str(product.get("name") or "Unnamed product"),
                sku=str(product.get("sku") or ""),
                price_text=tokens.format_money(product.get("selling_price")),
                on_add=lambda selected=product: self.add_to_cart(selected),
            ))

    def add_top_result(self) -> None:
        """Enter in the search field adds the top result."""
        if self._results:
            self.add_to_cart(self._results[0])

    # -- cart ---------------------------------------------------------------

    def add_to_cart(self, product: dict[str, Any]) -> None:
        product_id = str(product.get("id") or "")
        if not product_id:
            return
        if product_id in self._cart:
            self._cart[product_id]["qty"] += _QUANTITY_STEP
        else:
            self._cart[product_id] = {
                "product": product,
                "qty": Decimal("1.000"),
                "price": _to_decimal(product.get("selling_price")),
            }
            self._cart_order.append(product_id)
        self._refresh_cart()

    def _step_qty(self, product_id: str, direction: int) -> None:
        line = self._cart.get(product_id)
        if line is None:
            return
        line["qty"] = max(Decimal("1.000"), line["qty"] + _QUANTITY_STEP * direction)
        self._refresh_cart()

    def _remove_line(self, product_id: str) -> None:
        self._cart.pop(product_id, None)
        if product_id in self._cart_order:
            self._cart_order.remove(product_id)
        self._refresh_cart()

    def _display_total(self) -> Decimal:
        return sum(
            (self._cart[pid]["price"] * self._cart[pid]["qty"] for pid in self._cart_order),
            Decimal("0"),
        )

    def _refresh_cart(self, *_args: Any) -> None:
        slot = self.ids.cart_slot
        slot.clear_widgets()
        subtotal = Decimal("0")
        for product_id in self._cart_order:
            line = self._cart[product_id]
            product = line["product"]
            amount = line["price"] * line["qty"]
            subtotal += amount
            slot.add_widget(CartLine(
                name=str(product.get("name") or "Unnamed product"),
                sku=str(product.get("sku") or ""),
                quantity_text=_quantity_text(line["qty"]),
                total_text=tokens.format_money(amount),
                on_dec=lambda pid=product_id: self._step_qty(pid, -1),
                on_inc=lambda pid=product_id: self._step_qty(pid, 1),
                on_remove=lambda pid=product_id: self._remove_line(pid),
            ))
        if not self._cart_order:
            slot.add_widget(DokuEmptyState(
                icon="cart-outline",
                title="Cart is empty",
                message=(
                    "Search for a product on the left, then click it or press "
                    "Enter to add the first line."
                ),
                compact=True,
            ))
        # Display only — the backend recomputes authoritative totals.
        self.ids.subtotal_label.text = tokens.format_money(subtotal)
        self.ids.total_label.text = tokens.format_money(subtotal)
        count = len(self._cart_order)
        self.ids.items_count_label.text = f"{count} line{'s' if count != 1 else ''}"
        self._sync_buttons()

    def _sync_buttons(self, *_args: Any) -> None:
        has_lines = bool(self._cart_order)
        busy = self._submitting
        self.ids.checkout_button.disabled = not has_lines or not self._branch_id or busy
        self.ids.hold_button.disabled = not has_lines or busy
        self.ids.clear_button.disabled = not has_lines or busy

    # -- hold / clear --------------------------------------------------------

    def hold_sale(self) -> None:
        if not self._cart_order:
            return
        HELD_SALES.append({
            "lines": [
                {
                    "product": self._cart[product_id]["product"],
                    "qty": self._cart[product_id]["qty"],
                }
                for product_id in self._cart_order
            ],
            "customer": self._customer,
        })
        self._cart = {}
        self._cart_order = []
        self._refresh_cart()
        self._refresh_held()
        DokuToast.show("Sale held", kind="info")

    def _refresh_held(self) -> None:
        slot = self.ids.held_slot
        slot.clear_widgets()
        for index, ticket in enumerate(HELD_SALES):
            slot.add_widget(HeldTicket(
                label=f"Hold #{index + 1} · {len(ticket['lines'])} lines",
                on_restore=lambda i=index: self._restore_held(i),
            ))

    def _restore_held(self, index: int) -> None:
        def _do_restore() -> None:
            if index >= len(HELD_SALES):
                return
            ticket = HELD_SALES.pop(index)
            self._cart = {}
            self._cart_order = []
            self._customer = ticket.get("customer")
            for entry in ticket["lines"]:
                product = entry["product"]
                product_id = str(product.get("id") or "")
                self._cart[product_id] = {
                    "product": product,
                    "qty": entry["qty"],
                    "price": _to_decimal(product.get("selling_price")),
                }
                self._cart_order.append(product_id)
            self._refresh_customer_label()
            self._refresh_cart()
            self._refresh_held()
            DokuToast.show("Held sale restored", kind="info")

        if self._cart_order:
            DokuConfirmDialog(
                title="Restore this held sale?",
                message="It replaces the lines currently in the cart.",
                confirm_text="Restore ticket",
                on_confirm=_do_restore,
            ).open()
        else:
            _do_restore()

    def clear_cart(self) -> None:
        if not self._cart_order:
            return
        DokuConfirmDialog(
            title="Clear the cart?",
            message="All lines will be removed. Held sales are not affected.",
            confirm_text="Clear cart",
            destructive=True,
            on_confirm=self._do_clear,
        ).open()

    def _do_clear(self, announce: bool = True) -> None:
        self._cart = {}
        self._cart_order = []
        self._refresh_cart()
        if announce:
            DokuToast.show("Cart cleared", kind="info")

    # -- checkout -------------------------------------------------------------

    def open_checkout(self) -> None:
        if not self._cart_order or self._submitting:
            return
        if not self._branch_id:
            DokuToast.show("Select a branch before checking out.", kind="warning")
            self.open_branch_picker()
            return
        self._selected_method = "Cash"
        self._display_total_value = self._display_total()
        self._build_checkout_dialog()
        if self._checkout_dialog is not None:
            self._checkout_dialog.open()

    def _build_checkout_dialog(self) -> None:
        self._close_checkout()
        total = self._display_total_value

        self._method_buttons = {}
        for method in PAYMENT_METHODS:
            button = MDButton(
                MDButtonIcon(icon="checkbox-blank-circle-outline"),
                MDButtonText(text=method),
                style="outlined",
            )
            button.bind(on_release=lambda _btn, name=method: self._select_method(name))
            self._method_buttons[method] = button

        self._amount_field = DokuFormField(
            label="Amount received",
            text=_money_text(total),
            hint_text=_money_text(total),
            helper_text="Cash can be more than the total; change is shown below.",
            input_filter="float",
        )
        self._amount_field.bind(text=lambda *_: self._update_change())
        self._change_label = MDLabel(
            text=f"Change due: {tokens.format_money(Decimal('0'))}",
            halign="left",
            theme_text_color="Custom",
            text_color=tokens.COLORS.on_surface_muted,
            size_hint_y=None,
            height=dp(20),
            theme_font_size="Custom",
            font_size=dp(tokens.TYPE.body.size),
        )

        methods_grid = MDBoxLayout(
            *self._method_buttons.values(),
            orientation="horizontal",
            adaptive_height=True,
            size_hint_y=None,
            spacing=dp(8),
        )
        content_body = MDBoxLayout(
            MDLabel(
                text="Payment method",
                bold=True,
                halign="left",
                theme_text_color="Custom",
                text_color=tokens.COLORS.on_surface,
                size_hint_y=None,
                height=dp(22),
            ),
            methods_grid,
            self._amount_field,
            self._change_label,
            orientation="vertical",
            adaptive_height=True,
            size_hint_y=None,
            spacing=dp(12),
            padding=[dp(8), dp(4), dp(8), dp(4)],
        )

        cancel = MDButton(MDButtonText(text="Cancel"), style="text")
        cancel.bind(on_release=lambda *_: self._close_checkout())
        confirm = MDButton(
            MDButtonIcon(icon="check"),
            MDButtonText(text="Confirm Sale"),
            style="filled",
        )
        confirm.bind(on_release=lambda *_: self._confirm_sale())

        self._checkout_dialog = MDDialog(
            MDDialogHeadlineText(text="Checkout"),
            MDDialogSupportingText(
                text=(
                    f"Display total {tokens.format_money(total)}. "
                    "The backend recalculates the final total."
                )
            ),
            MDDialogContentContainer(content_body),
            MDDialogButtonContainer(cancel, confirm),
        )
        self._select_method("Cash")

    def _select_method(self, method: str) -> None:
        self._selected_method = method
        for name, button in self._method_buttons.items():
            selected = name == method
            button.style = "tonal" if selected else "outlined"
            if selected:
                button.theme_bg_color = "Custom"
                button.md_bg_color = tokens.COLORS.primary_container
            else:
                button.theme_bg_color = None
                button.md_bg_color = None
            # State is icon + colour, never colour alone.
            for child in button.children:
                if isinstance(child, MDButtonIcon):
                    child.icon = "check-circle" if selected else "checkbox-blank-circle-outline"
                    child.theme_icon_color = "Custom"
                    child.icon_color = tokens.COLORS.on_primary_container if selected else tokens.COLORS.primary
        if method != "Cash" and self._amount_field is not None:
            self._amount_field.text = _money_text(self._display_total_value)
        self._update_change()

    def _update_change(self, *_args: Any) -> None:
        if self._change_label is None or self._amount_field is None:
            return
        received = _parse_decimal(self._amount_field.text or "")
        if received is None:
            self._change_label.text = "Change due: —"
            return
        change = received - self._display_total_value
        self._change_label.text = f"Change due: {tokens.format_money(change)}"

    def _confirm_sale(self) -> None:
        if self._amount_field is None:
            return
        received = _parse_decimal(self._amount_field.text or "")
        if received is None or received <= 0:
            self._amount_field.set_error("Enter the amount received, e.g. 20.00.")
            return
        total = self._display_total_value
        if received < total:
            self._amount_field.set_error("The amount received is less than the sale total.")
            return
        if received > total and self._selected_method != "Cash":
            self._amount_field.set_error("Non-cash payments must match the sale total exactly.")
            return
        self._amount_field.clear_error()
        self._close_checkout()
        self._submitting = True
        self._sync_buttons()
        self._submit_sale(received)

    def _submit_sale(self, received: Decimal) -> None:
        payload: dict[str, Any] = {
            "branch": self._branch_id,
            "lines": [
                {
                    "product": product_id,
                    "quantity": _quantity_text(self._cart[product_id]["qty"]),
                }
                for product_id in self._cart_order
            ],
        }
        if self._customer:
            payload["customer"] = self._customer.get("id")

        sale_id: str | None = None
        try:
            created = client.post("sales/", json=payload)
            sale = created.get("data") or created
            sale_id = sale.get("id")
            client.post(
                f"sales/{sale_id}/complete/",
                json={
                    "payments": [{
                        "payment_method": self._selected_method,
                        "amount": _money_text(received),
                    }]
                },
            )
        except DokuAPIError as exc:
            self._submitting = False
            self._sync_buttons()
            message = exc.message
            if sale_id is not None:
                message = (
                    f"{message} The sale was saved as a draft — finish it from "
                    "Sales History."
                )
            DokuToast.show(message, kind="error")
            return

        self._submitting = False
        change = received - self._display_total_value
        message = "Sale completed"
        if change > 0:
            message = f"Sale completed — change due {tokens.format_money(change)}"
        DokuToast.show(message, kind="success")
        self._do_clear(announce=False)

    def _close_checkout(self, *_args: Any) -> None:
        if self._checkout_dialog is not None:
            self._checkout_dialog.dismiss()
            self._checkout_dialog = None
