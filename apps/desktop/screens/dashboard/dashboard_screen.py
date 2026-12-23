"""Command Centre (dashboard) — composition and data.

Layout: ``dashboard_screen.kv`` — a two-column grid of headline tiles above a
stack of widget cards.

Each widget loads independently.  A failing endpoint removes that widget's
numbers and shows its empty text; it never breaks the rest of the screen.

Widget visibility is the V1 toggle surface only (see
``desktop.modules.command_centre.dashboard_config``).  Call
``set_widget_visible(key, False)`` to hide one and rebuild the screen.
"""

from __future__ import annotations

from collections.abc import Callable
from decimal import Decimal, InvalidOperation
from typing import Any

from desktop.api import DokuAPIError, client
from desktop.modules.command_centre.dashboard_config import (
    CLOSED_JOB_STATUSES,
    DEFAULT_WIDGET_VISIBILITY,
)
from desktop.screens.base import DokuView
from desktop.ui.cards import AlertCard, ListCard
from doku_ui import tokens
from doku_ui.components import DokuCard, DokuMetricTile

#: Rows shown per card.  The headline tile always carries the full count.
ROW_LIMIT = 5

#: Task statuses that still need someone to act.
OPEN_TASK_STATUSES = frozenset({"open", "in_progress"})


def _decimal(value: Any) -> Decimal:
    try:
        return Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return Decimal("0")


def _quantity_text(value: Decimal) -> str:
    """Plain fixed-point text: 20.000 -> "20", 1.500 -> "1.5"."""
    text = f"{value:.3f}".rstrip("0").rstrip(".")
    return text or "0"


# -- data loaders ------------------------------------------------------------
# Each loader raises DokuAPIError on failure; the view decides what to show.


def latest_sales_day() -> dict[str, Any]:
    payload = client.get("reports/daily-sales/")
    rows = (payload.get("data") or {}).get("rows") or []
    return rows[-1] if rows else {}


def low_stock_products() -> list[dict[str, Any]]:
    """Low-stock rows, straight from the authoritative backend report.

    The report owns the low-stock rule (tracked product, positive reorder
    level, on-hand quantity at or below the reorder level) and exposes both the
    ``low_stock_count`` and the ``low_stock_products`` rows.  The navigation
    badge and this card therefore cannot disagree: they read the same payload.
    """
    payload = client.get("reports/inventory-summary/")
    data = payload.get("data") or {}
    rows = data.get("low_stock_products") or []
    items: list[dict[str, Any]] = []
    for row in rows:
        quantity = _decimal(row.get("quantity_on_hand"))
        level = _decimal(row.get("reorder_level"))
        items.append(
            {
                "title": row.get("product_name") or "Product",
                "meta": f"{_quantity_text(quantity)} / {_quantity_text(level)}",
                "_quantity": quantity,
            }
        )
    items.sort(key=lambda item: item["_quantity"])
    return items


def open_printing_jobs() -> list[dict[str, Any]]:
    payload = client.get("printing/jobs/", params={"page": 1, "page_size": 100})
    jobs = [
        job
        for job in (payload.get("data") or [])
        if job.get("job_status") not in CLOSED_JOB_STATUSES
    ]
    jobs.sort(key=lambda job: job.get("expected_completion_at") or "9999")
    return [
        {
            "title": " · ".join(
                str(part) for part in (job.get("job_number"), job.get("customer_name")) if part
            ),
            "meta": job.get("job_status") or "",
        }
        for job in jobs
    ]


def pending_approvals() -> list[dict[str, Any]]:
    payload = client.get("approvals/", params={"decision": "pending"})
    return [
        {
            "title": str(row.get("action_code") or "Approval").replace("_", " ").title(),
            "meta": tokens.format_date(row.get("requested_at")),
        }
        for row in (payload.get("data") or [])
    ]


def open_tasks() -> list[dict[str, Any]]:
    payload = client.get("administration/tasks/", params={"page": 1, "page_size": 100})
    tasks = [
        task
        for task in (payload.get("data") or [])
        if str(task.get("status") or "").lower() in OPEN_TASK_STATUSES
    ]
    tasks.sort(key=lambda task: task.get("due_date") or "9999")
    return [
        {
            "title": task.get("title") or "Task",
            "meta": tokens.format_date(task.get("due_date"))
            if task.get("due_date")
            else str(task.get("priority") or ""),
        }
        for task in tasks
    ]


class DashboardView(DokuView):
    """The Command Centre: headline tiles and the operational widgets."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        self.visibility: dict[str, bool] = dict(DEFAULT_WIDGET_VISIBILITY)
        self.refresh()

    def set_widget_visible(self, key: str, visible: bool) -> None:
        """Toggle one widget and rebuild.  The only V1 customisation."""
        if key in self.visibility:
            self.visibility[key] = bool(visible)
            self.refresh()

    def refresh(self) -> None:
        self.ids.metrics_slot.clear_widgets()
        self.slot.clear_widgets()
        tiles: list[Any] = []
        self._add_sales(tiles)
        self._add_stock_alerts(tiles)
        self._add_printing_queue(tiles)
        self._add_approvals(tiles)
        self._add_tasks(tiles)
        for tile in tiles:
            self.ids.metrics_slot.add_widget(tile)
        self._add_intelligence_stub()

    # -- widgets ------------------------------------------------------------

    def _add_sales(self, tiles: list[Any]) -> None:
        if not self.visibility.get("sales_summary"):
            return
        latest = self._load(latest_sales_day)
        latest = latest or {}
        tiles.append(
            self._tile(
                "Sales — latest day",
                tokens.format_money(latest.get("net")) if latest else "—",
                tokens.format_date(latest.get("date")) if latest else "no completed sales",
                "cash-multiple",
            )
        )
        tiles.append(
            self._tile(
                "Transactions",
                str(latest.get("transaction_count")) if latest else "—",
                "latest day",
                "receipt-text-outline",
            )
        )

    def _add_stock_alerts(self, tiles: list[Any]) -> None:
        if not self.visibility.get("stock_alerts"):
            return
        rows = self._load(low_stock_products)
        tiles.append(
            self._tile(
                "Low stock",
                "—" if rows is None else str(len(rows)),
                "at or below reorder level",
                "alert-outline",
            )
        )
        self.slot.add_widget(
            AlertCard(
                title="Stock alerts",
                tone="warning",
                message="Products at or below their reorder level." if rows else "",
                items=(rows or [])[:ROW_LIMIT],
                empty_text=(
                    "No product is at or below its reorder level."
                    if rows is not None
                    else "Stock levels are unavailable."
                ),
                action_text="Open inventory",
                on_action=lambda: self.app.show("Inventory"),
            )
        )

    def _add_printing_queue(self, tiles: list[Any]) -> None:
        if not self.visibility.get("printing_queue"):
            return
        jobs = self._load(open_printing_jobs)
        tiles.append(
            self._tile(
                "Open print jobs",
                "—" if jobs is None else str(len(jobs)),
                "not yet completed",
                "printer-outline",
            )
        )
        self.slot.add_widget(
            ListCard(
                title="Print queue",
                items=(jobs or [])[:ROW_LIMIT],
                empty_text=(
                    "No printing job is waiting."
                    if jobs is not None
                    else "The print queue is unavailable."
                ),
                action_text="Open printing",
                on_action=lambda: self.app.show("Printing & Orders"),
            )
        )

    def _add_approvals(self, tiles: list[Any]) -> None:
        if not self.visibility.get("pending_approvals"):
            return
        rows = self._load(pending_approvals)
        tiles.append(
            self._tile(
                "Approvals",
                "—" if rows is None else str(len(rows)),
                "waiting for a decision",
                "check-decagram-outline",
            )
        )
        self.slot.add_widget(
            ListCard(
                title="Pending approvals",
                items=(rows or [])[:ROW_LIMIT],
                empty_text=(
                    "Nothing is waiting for a decision."
                    if rows is not None
                    else "Approvals are unavailable."
                ),
            )
        )

    def _add_tasks(self, tiles: list[Any]) -> None:
        if not self.visibility.get("workforce_tasks"):
            return
        rows = self._load(open_tasks)
        tiles.append(
            self._tile(
                "Open tasks",
                "—" if rows is None else str(len(rows)),
                "open or in progress",
                "clipboard-check-outline",
            )
        )
        self.slot.add_widget(
            ListCard(
                title="Tasks",
                items=(rows or [])[:ROW_LIMIT],
                empty_text=(
                    "No task is open." if rows is not None else "Tasks are unavailable."
                ),
            )
        )

    def _add_intelligence_stub(self) -> None:
        if not self.visibility.get("doku_intelligence_briefing"):
            return
        self.slot.add_widget(
            DokuCard(
                title="Doku Intelligence",
                body="Briefings are not generated yet. This card is a placeholder for a later release.",
            )
        )

    # -- helpers ------------------------------------------------------------

    @staticmethod
    def _load(loader: Callable[[], Any]) -> Any:
        """Run one loader; return ``None`` when its endpoint fails."""
        try:
            return loader()
        except DokuAPIError:
            return None

    @staticmethod
    def _tile(label: str, value: str, caption: str, icon: str) -> DokuMetricTile:
        return DokuMetricTile(label=label, value=value, caption=caption, icon=icon)
