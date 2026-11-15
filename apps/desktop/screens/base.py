"""Shared plumbing for Doku desktop screens.

Every screen package under ``screens/`` follows the same contract:

* the layout lives in the package's ``.kv`` file (root rule named after the
  view class);
* the Python class owns behaviour only — fetching data, handling errors and
  filling the placeholder widgets declared in KV via ``self.ids``;
* dynamic content goes into ``id: content_slot`` style containers; static
  chrome (paddings, headings, cards) lives entirely in KV.

Helpers here keep those contracts mechanical so each screen stays small.
"""

from __future__ import annotations

from typing import Any

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.scrollview import MDScrollView

from desktop.api import DokuAPIError
from doku_ui.components import DokuDataTable, DokuEmptyState, TableColumn

__all__ = ["DokuView", "build_table", "error_state"]


class DokuView(MDBoxLayout):
    """Base class for workspace views placed inside the application shell."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(**kwargs)
        self.app = app

    # -- id shortcuts --------------------------------------------------------

    @property
    def slot(self) -> Any:
        """The ``content_slot`` container declared in the view's KV file."""
        return self.ids.content_slot


def build_table(
    columns: list[TableColumn],
    rows: list[dict[str, Any]],
    on_row_click: Any = None,
) -> MDScrollView:
    """Build a scrollable data table from already-fetched rows."""
    table = DokuDataTable(
        columns=columns,
        rows=rows,
        on_row_click=on_row_click,
    )
    scroll = MDScrollView()
    scroll.add_widget(table)
    return scroll


def error_state(exc: DokuAPIError, retry_hint: str = "") -> DokuEmptyState:
    """Standard error placeholder for a screen that failed to load."""
    message = "Check that the local backend is running, then try this screen again."
    if retry_hint:
        message = f"{message} {retry_hint}"
    return DokuEmptyState(title=exc.message, message=message)
