"""
Activity Centre

Centralized notifications, tasks, and activity feed.
"""

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.list import MDList, MDListItem, MDListItemHeadlineText, MDListItemSupportingText
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.tab import MDTabs, MDTabsItem, MDTabsLabel
from kivymd.uix.label import MDLabel
from kivy.properties import ObjectProperty
from kivy.metrics import dp
from kivy import Logger
from datetime import datetime
from typing import List, Dict, Any


class ActivityCentre(MDBoxLayout):
    """
    Activity centre panel.

    Shows notifications, background tasks, and recent activity.
    Accessible via bell icon in top bar.
    """

    shell = ObjectProperty(None)

    def __init__(self, shell, **kwargs):
        super().__init__(**kwargs)
        self.shell = shell
        self.orientation = "vertical"
        self.size_hint = (None, None)
        self.size = (dp(400), dp(500))
        self.pos_hint = {"right": 1, "top": 1}
        self.opacity = 0
        self._is_open = False

        # Sample data
        self._notifications: List[Dict[str, Any]] = []
        self._tasks: List[Dict[str, Any]] = []
        self._activity: List[Dict[str, Any]] = []

        self._build_ui()
        self._load_sample_data()

        Logger.debug("ActivityCentre: Initialized")

    def _build_ui(self) -> None:
        """Build the activity centre UI."""
        # Tabs for different views
        self.tabs = MDTabs()
        self.add_widget(self.tabs)

        # Notifications tab
        notifications_tab = MDTabsItem()
        notifications_label = MDTabsLabel(text="Notifications")
        notifications_tab.add_widget(notifications_label)

        self.notifications_list = MDList()
        notifications_scroll = MDScrollView()
        notifications_scroll.add_widget(self.notifications_list)
        notifications_tab.add_widget(notifications_scroll)

        self.tabs.add_widget(notifications_tab)

        # Tasks tab
        tasks_tab = MDTabsItem()
        tasks_label = MDTabsLabel(text="Tasks")
        tasks_tab.add_widget(tasks_label)

        self.tasks_list = MDList()
        tasks_scroll = MDScrollView()
        tasks_scroll.add_widget(self.tasks_list)
        tasks_tab.add_widget(tasks_scroll)

        self.tabs.add_widget(tasks_tab)

        # Activity tab
        activity_tab = MDTabsItem()
        activity_label = MDTabsLabel(text="Activity")
        activity_tab.add_widget(activity_label)

        self.activity_list = MDList()
        activity_scroll = MDScrollView()
        activity_scroll.add_widget(self.activity_list)
        activity_tab.add_widget(activity_scroll)

        self.tabs.add_widget(activity_tab)

        self._refresh_lists()

    def _load_sample_data(self) -> None:
        """Load sample data for demonstration."""
        self._notifications = [
            {"id": "1", "title": "Welcome to DokuAI", "message": "Your account has been set up successfully.", "time": "Just now", "read": False, "type": "info"},
            {"id": "2", "title": "Low Stock Alert", "message": "Product 'Widget A' is below reorder level (5 remaining).", "time": "5 min ago", "read": False, "type": "warning"},
            {"id": "3", "title": "Sale Completed", "message": "Sale #1234 completed for $1,234.56", "time": "1 hour ago", "read": True, "type": "success"},
            {"id": "4", "title": "Print Job Finished", "message": "Receipt printing completed for order #5678", "time": "2 hours ago", "read": True, "type": "info"},
        ]

        self._tasks = [
            {"id": "1", "title": "Sync with backend", "status": "running", "progress": 45, "type": "sync"},
            {"id": "2", "title": "Generate daily report", "status": "pending", "progress": 0, "type": "report"},
            {"id": "3", "title": "Backup database", "status": "completed", "progress": 100, "type": "backup"},
        ]

        self._activity = [
            {"id": "1", "action": "Created", "entity": "Customer", "name": "Acme Corp", "time": "Just now", "user": "You"},
            {"id": "2", "action": "Updated", "entity": "Product", "name": "Widget Pro", "time": "10 min ago", "user": "You"},
            {"id": "3", "action": "Completed", "entity": "Sale", "name": "#1234", "time": "1 hour ago", "user": "You"},
            {"id": "4", "action": "Printed", "entity": "Receipt", "name": "#5678", "time": "2 hours ago", "user": "System"},
        ]

    def _refresh_lists(self) -> None:
        """Refresh all lists with current data."""
        # Notifications
        self.notifications_list.clear_widgets()
        for notif in self._notifications:
            item = MDListItem(
                MDListItemHeadlineText(text=notif["title"]),
                MDListItemSupportingText(text=f"{notif['message']} • {notif['time']}"),
                on_release=lambda x, n=notif: self._on_notification_click(n),
            )
            if not notif["read"]:
                item.md_bg_color = (0.9, 0.95, 1, 1)  # Light blue for unread
            self.notifications_list.add_widget(item)

        # Tasks
        self.tasks_list.clear_widgets()
        for task in self._tasks:
            status_text = task["status"].capitalize()
            if task["progress"] > 0:
                status_text += f" ({task['progress']}%)"
            item = MDListItem(
                MDListItemHeadlineText(text=task["title"]),
                MDListItemSupportingText(text=f"{status_text} • {task['type']}"),
            )
            self.tasks_list.add_widget(item)

        # Activity
        self.activity_list.clear_widgets()
        for act in self._activity:
            item = MDListItem(
                MDListItemHeadlineText(text=f"{act['action']} {act['entity']}: {act['name']}"),
                MDListItemSupportingText(text=f"By {act['user']} • {act['time']}"),
            )
            self.activity_list.add_widget(item)

    def _on_notification_click(self, notification: Dict[str, Any]) -> None:
        """Handle notification click."""
        notification["read"] = True
        self._refresh_lists()
        # TODO: Navigate to relevant screen based on notification type
        Logger.debug(f"ActivityCentre: Notification clicked: {notification['id']}")

    def add_notification(self, title: str, message: str, notif_type: str = "info") -> None:
        """Add a new notification."""
        notif = {
            "id": str(len(self._notifications) + 1),
            "title": title,
            "message": message,
            "time": "Just now",
            "read": False,
            "type": notif_type,
        }
        self._notifications.insert(0, notif)
        self._refresh_lists()

        # Show badge if closed
        if not self._is_open:
            # TODO: Update bell icon badge
            pass

    def add_task(self, title: str, task_type: str = "custom") -> str:
        """Add a new background task."""
        task_id = str(len(self._tasks) + 1)
        task = {
            "id": task_id,
            "title": title,
            "status": "pending",
            "progress": 0,
            "type": task_type,
        }
        self._tasks.insert(0, task)
        self._refresh_lists()
        return task_id

    def update_task(self, task_id: str, status: str = None, progress: int = None) -> None:
        """Update a task's status or progress."""
        for task in self._tasks:
            if task["id"] == task_id:
                if status is not None:
                    task["status"] = status
                if progress is not None:
                    task["progress"] = progress
                self._refresh_lists()
                break

    def add_activity(self, action: str, entity: str, name: str, user: str = "You") -> None:
        """Add an activity entry."""
        act = {
            "id": str(len(self._activity) + 1),
            "action": action,
            "entity": entity,
            "name": name,
            "time": "Just now",
            "user": user,
        }
        self._activity.insert(0, act)
        self._refresh_lists()

    def open(self) -> None:
        """Open the activity centre."""
        if not self._is_open:
            self._is_open = True
            self.opacity = 1
            self._refresh_lists()
            Logger.debug("ActivityCentre: Opened")

    def close(self) -> None:
        """Close the activity centre."""
        if self._is_open:
            self._is_open = False
            self.opacity = 0
            Logger.debug("ActivityCentre: Closed")

    def toggle(self) -> None:
        """Toggle the activity centre."""
        if self._is_open:
            self.close()
        else:
            self.open()