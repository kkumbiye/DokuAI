"""
Command Bar

Quick action palette for keyboard-driven navigation and commands.
"""

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import MDTextField
from kivymd.uix.list import MDList, MDListItem, MDListItemHeadlineText, MDListItemSupportingText
from kivymd.uix.scrollview import MDScrollView
from kivy.properties import ObjectProperty, ListProperty
from kivy.metrics import dp
from kivy import Logger


class CommandBar(MDBoxLayout):
    """
    Command palette for quick actions.

    Activated via Ctrl+K or search icon.
    Provides fuzzy search over commands, navigation, and actions.
    """

    shell = ObjectProperty(None)
    commands = ListProperty([])

    def __init__(self, shell, **kwargs):
        super().__init__(**kwargs)
        self.shell = shell
        self.orientation = "vertical"
        self.size_hint = (None, None)
        self.size = (dp(600), dp(400))
        self.pos_hint = {"center_x": 0.5, "center_y": 0.5}
        self.opacity = 0
        self._is_open = False

        # Build command list
        self._build_commands()

        # Build UI
        self._build_ui()

        Logger.debug("CommandBar: Initialized")

    def _build_commands(self) -> None:
        """Build the available commands list."""
        self.commands = [
            {"id": "nav.dashboard", "title": "Go to Dashboard", "subtitle": "Navigate to dashboard", "action": lambda: self._nav("dashboard")},
            {"id": "nav.pos", "title": "Point of Sale", "subtitle": "Open POS screen", "action": lambda: self._nav("pos")},
            {"id": "nav.customers", "title": "Customers", "subtitle": "Manage customers", "action": lambda: self._nav("customers")},
            {"id": "nav.products", "title": "Products", "subtitle": "Manage products", "action": lambda: self._nav("products")},
            {"id": "nav.inventory", "title": "Inventory", "subtitle": "Manage inventory", "action": lambda: self._nav("inventory")},
            {"id": "nav.suppliers", "title": "Suppliers", "subtitle": "Manage suppliers", "action": lambda: self._nav("suppliers")},
            {"id": "nav.orders", "title": "Orders", "subtitle": "Manage orders", "action": lambda: self._nav("orders")},
            {"id": "nav.printing", "title": "Printing", "subtitle": "Printing jobs", "action": lambda: self._nav("printing")},
            {"id": "nav.procurement", "title": "Procurement", "subtitle": "Manage procurement", "action": lambda: self._nav("procurement")},
            {"id": "nav.finance", "title": "Finance", "subtitle": "Financial management", "action": lambda: self._nav("finance")},
            {"id": "nav.reports", "title": "Reports", "subtitle": "View reports", "action": lambda: self._nav("reports")},
            {"id": "nav.admin", "title": "Administration", "subtitle": "System administration", "action": lambda: self._nav("administration")},
            {"id": "action.new_sale", "title": "New Sale", "subtitle": "Create a new sale", "action": self._new_sale},
            {"id": "action.new_customer", "title": "New Customer", "subtitle": "Add a new customer", "action": self._new_customer},
            {"id": "action.new_product", "title": "New Product", "subtitle": "Add a new product", "action": self._new_product},
            {"id": "action.settings", "title": "Settings", "subtitle": "Open application settings", "action": self._open_settings},
            {"id": "action.shortcuts", "title": "Keyboard Shortcuts", "subtitle": "View keyboard shortcuts", "action": self._show_shortcuts},
            {"id": "action.help", "title": "Help & Documentation", "subtitle": "Open help center", "action": self._open_help},
        ]

    def _build_ui(self) -> None:
        """Build the command bar UI."""
        # Search field
        self.search_field = MDTextField(
            hint_text="Type a command or search...",
            mode="outlined",
            size_hint_y=None,
            height=dp(56),
        )
        self.search_field.bind(text=self._on_search_text)
        self.add_widget(self.search_field)

        # Results list
        self.results_list = MDList()
        scroll = MDScrollView()
        scroll.add_widget(self.results_list)
        self.add_widget(scroll)

        # Initially populate with all commands
        self._update_results(self.commands)

    def _on_search_text(self, instance, text: str) -> None:
        """Filter commands based on search text."""
        if not text.strip():
            self._update_results(self.commands)
            return

        text_lower = text.lower()
        filtered = [
            cmd for cmd in self.commands
            if text_lower in cmd["title"].lower() or text_lower in cmd["subtitle"].lower()
        ]
        self._update_results(filtered)

    def _update_results(self, commands: list) -> None:
        """Update the results list with commands."""
        self.results_list.clear_widgets()

        for cmd in commands[:20]:  # Limit to 20 results
            item = MDListItem(
                MDListItemHeadlineText(text=cmd["title"]),
                MDListItemSupportingText(text=cmd["subtitle"]),
                on_release=lambda x, c=cmd: self._execute_command(c),
            )
            self.results_list.add_widget(item)

    def _execute_command(self, command: dict) -> None:
        """Execute a command and close the bar."""
        try:
            command["action"]()
            Logger.debug(f"CommandBar: Executed {command['id']}")
        except Exception as e:
            Logger.error(f"CommandBar: Command failed: {command['id']}: {e}")
        finally:
            self.close()

    def _nav(self, screen_name: str) -> None:
        """Navigate to a screen."""
        self.shell.navigate_to(screen_name)

    def _new_sale(self) -> None:
        """Create new sale."""
        # TODO: Implement
        Logger.info("CommandBar: New sale action")

    def _new_customer(self) -> None:
        """Create new customer."""
        # TODO: Implement
        Logger.info("CommandBar: New customer action")

    def _new_product(self) -> None:
        """Create new product."""
        # TODO: Implement
        Logger.info("CommandBar: New product action")

    def _open_settings(self) -> None:
        """Open settings."""
        # TODO: Implement
        Logger.info("CommandBar: Settings action")

    def _show_shortcuts(self) -> None:
        """Show keyboard shortcuts."""
        # TODO: Implement
        Logger.info("CommandBar: Shortcuts action")

    def _open_help(self) -> None:
        """Open help."""
        # TODO: Implement
        Logger.info("CommandBar: Help action")

    def open(self) -> None:
        """Open the command bar."""
        if not self._is_open:
            self._is_open = True
            self.opacity = 1
            self.search_field.text = ""
            self.search_field.focus = True
            self._update_results(self.commands)
            Logger.debug("CommandBar: Opened")

    def close(self) -> None:
        """Close the command bar."""
        if self._is_open:
            self._is_open = False
            self.opacity = 0
            self.search_field.focus = False
            Logger.debug("CommandBar: Closed")

    def toggle(self) -> None:
        """Toggle the command bar."""
        if self._is_open:
            self.close()
        else:
            self.open()