"""Inventory screen — behaviour.

Layout: ``inventory_screen.kv``.  Shows the product catalogue with prices and
status; row click opens a record detail dialog owned by the app.
"""

from __future__ import annotations

from typing import Any

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView, build_table, error_state
from doku_ui import tokens
from doku_ui.components import TableColumn


class InventoryView(DokuView):
    """Product catalogue with prices and stock-relevant attributes."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        try:
            rows = client.paginate("products/", page_size=100)
            self.slot.add_widget(build_table(
                columns=[
                    TableColumn("sku", "SKU", width=160),
                    TableColumn("name", "Product"),
                    TableColumn("selling_price", "Price", width=130, align="right",
                                formatter=tokens.format_money),
                    TableColumn("unit_of_measure", "Unit", width=90),
                    TableColumn("status", "Status", width=110),
                ],
                rows=rows,
                on_row_click=lambda index, row: app.show_detail(row, DETAIL_FIELDS),
            ))
        except DokuAPIError as exc:
            self.slot.add_widget(error_state(exc))


DETAIL_FIELDS = [
    "sku", "name", "description", "selling_price", "purchase_cost",
    "unit_of_measure", "track_inventory", "reorder_level", "status",
]
