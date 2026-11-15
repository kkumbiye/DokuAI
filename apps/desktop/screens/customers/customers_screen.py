"""Customers screen — behaviour.

Layout: ``customers_screen.kv``.  Lists customers with contact details;
row click opens a record detail dialog owned by the app.
"""

from __future__ import annotations

from typing import Any

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView, build_table, error_state
from doku_ui.components import TableColumn

DETAIL_FIELDS = [
    "customer_number", "display_name", "customer_type", "phone_number",
    "email", "address", "credit_enabled", "status",
]


class CustomersView(DokuView):
    """Customer list with contact and credit information."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        try:
            rows = client.paginate("customers/", page_size=100)
            self.slot.add_widget(build_table(
                columns=[
                    TableColumn("customer_number", "Number", width=150),
                    TableColumn("display_name", "Customer"),
                    TableColumn("customer_type", "Type", width=120),
                    TableColumn("phone_number", "Phone", width=150),
                    TableColumn("status", "Status", width=110),
                ],
                rows=rows,
                on_row_click=lambda index, row: app.show_detail(row, DETAIL_FIELDS),
            ))
        except DokuAPIError as exc:
            self.slot.add_widget(error_state(exc))
