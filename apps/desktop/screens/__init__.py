"""Screen registry for the Doku desktop application.

Each destination is one package under ``screens/`` with a ``.py`` behaviour
module and a ``.kv`` layout file.  :data:`VIEWS` maps navigation destinations
to view classes; :data:`VIEW_META` carries the workspace header titles;
:data:`NAV_GROUPS` carries the grouped navigation structure.
"""

from __future__ import annotations

from desktop.screens.approvals.approvals_screen import ApprovalsView
from desktop.screens.customers.customers_screen import CustomersView
from desktop.screens.dashboard.dashboard_screen import DashboardView
from desktop.screens.inventory.inventory_screen import InventoryView
from desktop.screens.notifications.notifications_screen import NotificationsView
from desktop.screens.pos.pos_screen import PosView
from desktop.screens.printing.intake_wizard import PrintIntakeWizardView
from desktop.screens.printing.printing_screen import PrintingView
from desktop.screens.reports.reports_screen import ReportsView
from desktop.screens.sales_history.sales_history_screen import SalesHistoryView

__all__ = ["NAV_GROUPS", "VIEWS", "VIEW_META"]

#: Grouped navigation structure for the shell rail.
#:
#: Group titles follow the pilot structure in the Global Navigation UI
#: specification (§22.3): a top-level Command Centre, then BUSINESS and
#: FINANCE.  ADMINISTRATION and SYSTEM are omitted until a destination exists
#: for them — the specification requires the rail to show only capabilities
#: that are installed, available and permitted.
#:
#: A destination appears only when the signed-in user holds ``permission``;
#: items without one are public.  Groups whose every destination is hidden are
#: dropped entirely, so ``title: None`` marks the ungrouped top level.
NAV_GROUPS: list[dict] = [
    {
        "title": None,
        "items": [
            {"destination": "Command Centre", "icon": "view-dashboard-outline"},
        ],
    },
    {
        "title": "BUSINESS",
        "items": [
            {
                "destination": "Point of Sale",
                "icon": "point-of-sale",
                "permission": "sales.create",
            },
            {
                "destination": "Inventory",
                "icon": "package-variant-closed",
                "permission": "products.view",
            },
            {
                "destination": "Printing & Orders",
                "icon": "printer-outline",
                "permission": "printing.view",
            },
            {
                "destination": "Customers",
                "icon": "account-multiple-outline",
                "permission": "customers.view",
            },
            {
                "destination": "Sales History",
                "icon": "receipt-text-outline",
                "permission": "sales.view",
            },
        ],
    },
    {
        "title": "FINANCE",
        "items": [
            {
                "destination": "Reports",
                "icon": "chart-box-outline",
                "permission": "reports.view",
            },
        ],
    },
    {
        "title": "ADMINISTRATION",
        "items": [
            {
                "destination": "Approvals",
                "icon": "clipboard-check-outline",
                "permission": "approvals.view",
            },
        ],
    },
]

#: Destination name -> view class (instantiated with the running app).
VIEWS: dict[str, type] = {
    "Command Centre": DashboardView,
    "Approvals": ApprovalsView,
    "Notifications": NotificationsView,
    "Point of Sale": PosView,
    "Inventory": InventoryView,
    "Customers": CustomersView,
    "Printing & Orders": PrintingView,
    "New Print Job": PrintIntakeWizardView,
    "Sales History": SalesHistoryView,
    "Reports": ReportsView,
}

#: Destination name -> (workspace header title, subtitle).
VIEW_META: dict[str, tuple[str, str]] = {
    "Command Centre": ("Command Centre", ""),
    "Approvals": ("Approvals", "Decisions within your authority"),
    "Notifications": ("Notifications", "Alerts and activity"),
    "Point of Sale": ("Point of Sale", "Search, cart and checkout"),
    "Inventory": ("Inventory", "Products and stock levels"),
    "Customers": ("Customers", ""),
    "Printing & Orders": ("Printing & Orders", "Job queue and quotations"),
    "New Print Job": ("New Print Job", "Intake, quotation and customer approval"),
    "Sales History": ("Sales History", "Completed and held sales"),
    "Reports": ("Reports", "Daily sales and cash summary"),
}
