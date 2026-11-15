"""Command Centre (dashboard) — behaviour.

Layout: ``dashboard_screen.kv``.  Fetches headline metrics from the reporting
and catalogue endpoints and fills the metric grid declared in KV.
"""

from __future__ import annotations

from typing import Any

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView
from doku_ui import tokens
from doku_ui.components import DokuMetricTile


class DashboardView(DokuView):
    """Headline metrics: latest-day sales, transactions, catalogue counts."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        for label, value in self._collect_metrics():
            self.slot.add_widget(DokuMetricTile(label=label, value=value))

    @staticmethod
    def _collect_metrics() -> list[tuple[str, str]]:
        metrics: list[tuple[str, str]] = []
        try:
            payload = client.get("reports/daily-sales/", params={"page_size": 30})
            data = payload.get("data") or {}
            rows = data.get("rows") if isinstance(data, dict) else (data or [])
            latest = rows[-1] if isinstance(rows, list) and rows else {}
            metrics.append(("SALES — LATEST DAY", tokens.format_money(latest.get("net"))))
            metrics.append(
                ("TRANSACTIONS — LATEST DAY", str(latest.get("transaction_count") or "0"))
            )
        except DokuAPIError:
            metrics.append(("SALES — LATEST DAY", "—"))

        for endpoint, label in (
            ("products/", "PRODUCTS"),
            ("customers/", "CUSTOMERS"),
            ("printing/jobs/", "PRINTING JOBS"),
        ):
            try:
                payload = client.get(endpoint, params={"page": 1, "page_size": 1})
                count = (payload.get("meta") or {}).get("pagination", {}).get("count", "—")
                metrics.append((label, str(count)))
            except DokuAPIError:
                metrics.append((label, "—"))
        return metrics
