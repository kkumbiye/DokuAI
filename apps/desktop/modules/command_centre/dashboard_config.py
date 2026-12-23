
# apps/desktop/modules/command_centre/dashboard_config.py

# This dictionary defines the default visibility of widgets in the Command Centre.
# In V1, this is a simple toggle. Future versions will support ordering and layout.
DEFAULT_WIDGET_VISIBILITY = {
    "sales_summary": True,
    "stock_alerts": True,
    "printing_queue": True,
    "pending_approvals": True,
    "workforce_tasks": True,
    "doku_intelligence_briefing": True, # This will be the stub card
}

#: Printing job statuses that are finished, so a job in one of them is not
#: part of the production queue.  Shared by the Command Centre and the
#: navigation badge for Printing & Orders.
CLOSED_JOB_STATUSES = frozenset({"Completed", "Cancelled"})
