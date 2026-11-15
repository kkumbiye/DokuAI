"""Sales History screen — behaviour.

Layout: ``sales_history_screen.kv``.  Lists sales with totals and payment
state; row click opens a record detail dialog owned by the app.
"""

from __future__ import annotations

from typing import Any

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView, build_table, error_state
from doku_ui import tokens
from doku_ui.components import TableColumn

DETAIL_FIELDS = [
    "sale_number", "sale_date", "customer_name", "cashier_name", "subtotal",
    "discount_total", "tax_total", "grand_total", "payment_status", "sale_status",
]


class SalesHistoryView(DokuView):
    """Completed and held sales."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        try:
            rows = client.paginate("sales/", page_size=100)
            self.slot.add_widget(build_table(
                columns=[
                    TableColumn("sale_number", "Sale", width=150),
                    TableColumn("sale_date", "Date", width=120, formatter=tokens.format_date),
                    TableColumn("customer_name", "Customer"),
                    TableColumn("grand_total", "Total", width=130, align="right",
                                formatter=tokens.format_money),
                    TableColumn("payment_status", "Payment", width=140),
                    TableColumn("sale_status", "Status", width=140),
                ],
                rows=rows,
                on_row_click=lambda index, row: app.show_detail(row, DETAIL_FIELDS),
            ))
        except DokuAPIError as exc:
            self.slot.add_widget(error_state(exc))
