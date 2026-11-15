"""Screen registry for the Doku desktop application.

Each destination is one package under ``screens/`` with a ``.py`` behaviour
module and a ``.kv`` layout file.  :data:`VIEWS` maps navigation destinations
to view classes; :data:`VIEW_META` carries the workspace header titles.
"""

from __future__ import annotations

from desktop.screens.customers.customers_screen import CustomersView
from desktop.screens.dashboard.dashboard_screen import DashboardView
from desktop.screens.inventory.inventory_screen import InventoryView
from desktop.screens.pos.pos_screen import PosView
from desktop.screens.printing.printing_screen import PrintingView
from desktop.screens.reports.reports_screen import ReportsView
from desktop.screens.sales_history.sales_history_screen import SalesHistoryView

__all__ = ["VIEWS", "VIEW_META"]

#: Destination name -> view class (instantiated with the running app).
VIEWS: dict[str, type] = {
    "Command Centre": DashboardView,
    "Point of Sale": PosView,
    "Inventory": InventoryView,
    "Customers": CustomersView,
    "Printing & Orders": PrintingView,
    "Sales History": SalesHistoryView,
    "Reports": ReportsView,
}

#: Destination name -> (workspace header title, subtitle).
VIEW_META: dict[str, tuple[str, str]] = {
    "Command Centre": ("Command Centre", ""),
    "Point of Sale": ("Point of Sale", "Search, cart and checkout"),
    "Inventory": ("Inventory", "Products and stock levels"),
    "Customers": ("Customers", ""),
    "Printing & Orders": ("Printing & Orders", "Job queue and quotations"),
    "Sales History": ("Sales History", "Completed and held sales"),
    "Reports": ("Reports", "Daily sales and cash summary"),
}
