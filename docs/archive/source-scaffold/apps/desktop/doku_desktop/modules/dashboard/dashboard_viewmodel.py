"""
Dashboard ViewModel

Coordinates dashboard screen state and business logic.
"""

from typing import Dict, Any, List
from dataclasses import dataclass
from datetime import datetime, timedelta
from kivy import Logger

from ....services.api_client import ApiClient
from ....state.session_state import SessionState


@dataclass
class MetricData:
    """Dashboard metric data."""
    label: str
    value: str
    trend: str = ""  # e.g., "+12.5%"
    trend_positive: bool = True
    icon: str = ""
    color: str = "primary"


@dataclass
class ActivityItem:
    """Recent activity item."""
    action: str
    entity: str
    detail: str
    time: datetime
    user: str = "System"


class DashboardViewModel:
    """
    Dashboard ViewModel.

    Fetches and prepares data for the dashboard screen.
    Handles business logic and API communication.
    """

    def __init__(self, api_client: ApiClient, session_state: SessionState):
        self._api = api_client
        self._session = session_state
        self._cached_metrics: Dict[str, MetricData] = {}
        self._cached_activities: List[ActivityItem] = []
        self._last_refresh: datetime | None = None
        self._refresh_interval = 300  # 5 minutes

    async def load_dashboard_data(self) -> Dict[str, Any]:
        """
        Load all dashboard data.

        Returns:
            Dictionary with metrics, activities, and chart data.
        """
        # Check cache
        if self._is_cache_valid():
            return self._get_cached_data()

        try:
            # Fetch from API (parallel in real implementation)
            metrics = await self._fetch_metrics()
            activities = await self._fetch_recent_activity()
            chart_data = await self._fetch_chart_data()

            # Cache results
            self._cached_metrics = {m.label: m for m in metrics}
            self._cached_activities = activities
            self._last_refresh = datetime.now()

            return {
                "metrics": metrics,
                "activities": activities,
                "chart_data": chart_data,
            }

        except Exception as e:
            Logger.error(f"DashboardViewModel: Failed to load data: {e}")
            # Return cached or mock data on failure
            return self._get_mock_data()

    def _is_cache_valid(self) -> bool:
        """Check if cached data is still valid."""
        if not self._last_refresh:
            return False
        elapsed = (datetime.now() - self._last_refresh).total_seconds()
        return elapsed < self._refresh_interval

    def _get_cached_data(self) -> Dict[str, Any]:
        """Get cached dashboard data."""
        return {
            "metrics": list(self._cached_metrics.values()),
            "activities": self._cached_activities,
            "chart_data": self._get_mock_chart_data(),
        }

    def _get_mock_data(self) -> Dict[str, Any]:
        """Get mock data for development."""
        return {
            "metrics": [
                MetricData("Today's Sales", "$12,345.67", "+12.5%", True, "trending-up", "success"),
                MetricData("Orders", "47", "+5", True, "package-variant", "primary"),
                MetricData("Customers", "1,234", "+3", True, "account-group", "info"),
                MetricData("Low Stock", "5", "", False, "alert-circle", "warning"),
            ],
            "activities": [
                ActivityItem("Sale completed", "Sale", "#1234 - $234.56", datetime.now() - timedelta(minutes=2)),
                ActivityItem("Customer created", "Customer", "Acme Corp added", datetime.now() - timedelta(minutes=15)),
                ActivityItem("Stock updated", "Product", "Widget Pro +50 units", datetime.now() - timedelta(hours=1)),
                ActivityItem("Payment received", "Invoice", "#567 - $1,200", datetime.now() - timedelta(hours=2)),
            ],
            "chart_data": self._get_mock_chart_data(),
        }

    async def _fetch_metrics(self) -> List[MetricData]:
        """Fetch metrics from API."""
        # TODO: Implement actual API calls
        # Example:
        # sales = await self._api.get("/sales/today")
        # orders = await self._api.get("/orders/count")
        # ...
        return self._get_mock_data()["metrics"]

    async def _fetch_recent_activity(self) -> List[ActivityItem]:
        """Fetch recent activity from API."""
        # TODO: Implement actual API call
        return self._get_mock_data()["activities"]

    async def _fetch_chart_data(self) -> Dict[str, Any]:
        """Fetch chart data from API."""
        # TODO: Implement actual API call
        return self._get_mock_chart_data()

    def _get_mock_chart_data(self) -> Dict[str, Any]:
        """Get mock chart data."""
        return {
            "sales_weekly": {
                "labels": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
                "datasets": [{
                    "label": "Sales",
                    "data": [1200, 1900, 3000, 5000, 2300, 3400, 4100],
                    "borderColor": "#1976D2",
                    "backgroundColor": "rgba(25, 118, 210, 0.1)",
                }],
            },
            "top_products": {
                "labels": ["Widget Pro", "Gadget Plus", "Tool Master", "Device Ultra", "Item Supreme"],
                "data": [45, 32, 28, 21, 15],
            },
        }

    def _get_cached_data(self) -> Dict[str, Any]:
        """Get cached dashboard data."""
        return {
            "metrics": list(self._cached_metrics.values()),
            "activities": self._cached_activities,
            "chart_data": self._get_mock_chart_data(),
        }

    def refresh(self) -> None:
        """Force refresh of dashboard data."""
        self._last_refresh = None
        # Data will be re-fetched on next load_dashboard_data call