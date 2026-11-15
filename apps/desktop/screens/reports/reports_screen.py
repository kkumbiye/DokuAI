"""Reports screen — behaviour.

Layout: ``reports_screen.kv``.  Renders the daily-sales report and the
payment-method breakdown as two tables inside the scroll grid declared in KV.
"""

from __future__ import annotations

from typing import Any

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView, build_table, error_state
from doku_ui import tokens
from doku_ui.components import TableColumn


class ReportsView(DokuView):
    """Daily sales and payment-method breakdown."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        try:
            payload = client.get("reports/daily-sales/", params={"page_size": 30})
            data = payload.get("data") or {}
            rows = data.get("rows") or []
            for row in rows:
                row["net_label"] = tokens.format_money(row.get("net"))
            breakdown = data.get("payment_method_breakdown") or []
            for row in breakdown:
                row["amount_label"] = tokens.format_money(row.get("total"))
        except DokuAPIError as exc:
            self.slot.add_widget(error_state(exc))
            return

        self.slot.add_widget(build_table(
            columns=[
                TableColumn("date", "Date", width=140, formatter=tokens.format_date),
                TableColumn("gross", "Gross", width=140, align="right", formatter=tokens.format_money),
                TableColumn("discounts", "Discounts", width=140, align="right", formatter=tokens.format_money),
                TableColumn("tax", "Tax", width=140, align="right", formatter=tokens.format_money),
                TableColumn("net", "Net", width=140, align="right", formatter=tokens.format_money),
                TableColumn("transaction_count", "Sales", width=100),
            ],
            rows=rows,
        ))
        if breakdown:
            self.slot.add_widget(build_table(
                columns=[
                    TableColumn("payment_method", "Payment method", width=220),
                    TableColumn("amount_label", "Amount", align="right"),
                ],
                rows=breakdown,
            ))
