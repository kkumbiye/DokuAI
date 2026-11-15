"""Printing & Orders screen — behaviour.

Layout: ``printing_screen.kv``.  Shows the printing job queue with status and
priority; row click opens a record detail dialog owned by the app.
"""

from __future__ import annotations

from typing import Any

from desktop.api import DokuAPIError, client
from desktop.screens.base import DokuView, build_table, error_state
from doku_ui.components import TableColumn

DETAIL_FIELDS = [
    "job_number", "job_title", "job_description", "job_status", "priority",
    "assigned_to_name", "expected_completion_at", "completed_at",
]


class PrintingView(DokuView):
    """Printing job queue with status and priority."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(app, **kwargs)
        try:
            rows = client.paginate("printing/jobs/", page_size=100)
            self.slot.add_widget(build_table(
                columns=[
                    TableColumn("job_number", "Job", width=150),
                    TableColumn("job_title", "Title"),
                    TableColumn("job_status", "Status", width=180),
                    TableColumn("priority", "Priority", width=110),
                    TableColumn("assigned_to_name", "Assigned", width=140),
                ],
                rows=rows,
                on_row_click=lambda index, row: app.show_detail(row, DETAIL_FIELDS),
            ))
        except DokuAPIError as exc:
            self.slot.add_widget(error_state(exc))
