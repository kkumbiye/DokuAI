"""
Main Application Shell

The primary container for the Doku desktop application UI.
Manages navigation, workspaces, and top-level layout.
"""

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.screen import MDScreen
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.navigationdrawer import MDNavigationDrawer, MDNavigationDrawerMenu
from kivymd.uix.list import MDListItem, MDListItemHeadlineText
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.label import MDLabel
from kivy.properties import ObjectProperty, StringProperty
from kivy import Logger

from ..application.app import DokuApp
from .navigation import NavigationManager
from .command_bar import CommandBar
from .activity_centre import ActivityCentre
from .assistant_panel import AssistantPanel


class MainShell(MDScreen):
    """
    Main application shell.

    Contains:
    - Top app bar with navigation and actions
    - Navigation drawer for module switching
    - Main content area for workspace screens
    - Command bar for quick actions
    - Activity centre for notifications/tasks
    - Assistant panel for AI assistance
    """

    app = ObjectProperty(None)
    current_screen = StringProperty("login")

    def __init__(self, app: DokuApp, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        self.name = "main_shell"

        # Navigation manager
        self.navigation = NavigationManager(shell=self)

        # UI components
        self._top_app_bar: MDTopAppBar | None = None
        self._nav_drawer: MDNavigationDrawer | None = None
        self._content_area: MDBoxLayout | None = None
        self._command_bar: CommandBar | None = None
        self._activity_centre: ActivityCentre | None = None
        self._assistant_panel: AssistantPanel | None = None

        # Screen registry
        self._screens: dict[str, MDScreen] = {}

        self._build_ui()
        Logger.info("MainShell: Initialized")

    def _build_ui(self) -> None:
        """Build the main shell UI layout."""
        # Root layout
        root = MDBoxLayout(orientation="vertical")
        self.add_widget(root)

        # Top app bar
        self._top_app_bar = MDTopAppBar(
            title="DokuAI",
            elevation=4,
            pos_hint={"top": 1},
        )
        self._top_app_bar.left_action_items = [
            ["menu", lambda x: self._toggle_nav_drawer()],
        ]
        self._top_app_bar.right_action_items = [
            ["magnify", lambda x: self._show_command_bar()],
            ["bell", lambda x: self._show_activity_centre()],
            ["robot", lambda x: self._show_assistant_panel()],
            ["account", lambda x: self._show_account_menu()],
        ]
        root.add_widget(self._top_app_bar)

        # Main content area with navigation drawer
        content_layout = MDBoxLayout(orientation="horizontal")
        root.add_widget(content_layout)

        # Navigation drawer
        self._nav_drawer = MDNavigationDrawer(
            radius=(0, 16, 16, 0),
        )

        nav_menu = MDNavigationDrawerMenu()
        self._build_nav_menu(nav_menu)
        self._nav_drawer.add_widget(nav_menu)

        content_layout.add_widget(self._nav_drawer)

        # Content area
        self._content_area = MDBoxLayout(orientation="vertical")
        content_layout.add_widget(self._content_area)

        # Initialize child components
        self._command_bar = CommandBar(shell=self)
        self._activity_centre = ActivityCentre(shell=self)
        self._assistant_panel = AssistantPanel(shell=self)

        # Add overlay components to root (they float on top)
        root.add_widget(self._command_bar)
        root.add_widget(self._activity_centre)
        root.add_widget(self._assistant_panel)

        # Initially show login
        self.show_login()

    def _build_nav_menu(self, menu: MDNavigationDrawerMenu) -> None:
        """Build the navigation menu items."""
        modules = [
            ("dashboard", "Dashboard", "view-dashboard"),
            ("pos", "Point of Sale", "cash-register"),
            ("customers", "Customers", "account-group"),
            ("products", "Products", "package-variant"),
            ("inventory", "Inventory", "warehouse"),
            ("suppliers", "Suppliers", "truck-delivery"),
            ("orders", "Orders", "clipboard-list"),
            ("printing", "Printing", "printer"),
            ("procurement", "Procurement", "cart-outline"),
            ("finance", "Finance", "currency-usd"),
            ("reports", "Reports", "chart-bar"),
            ("administration", "Administration", "cog"),
        ]

        for screen_name, title, icon in modules:
            item = MDListItem(
                MDListItemHeadlineText(text=title),
                on_release=lambda x, s=screen_name: self._on_nav_item_selected(s),
            )
            item.icon = icon
            menu.add_widget(item)

    def _on_nav_item_selected(self, screen_name: str) -> None:
        """Handle navigation item selection."""
        self.navigate_to(screen_name)
        self._close_nav_drawer()

    def _toggle_nav_drawer(self) -> None:
        """Toggle navigation drawer."""
        if self._nav_drawer:
            self._nav_drawer.set_state("toggle")

    def _close_nav_drawer(self) -> None:
        """Close navigation drawer."""
        if self._nav_drawer:
            self._nav_drawer.set_state("close")

    def _show_command_bar(self) -> None:
        """Show command bar."""
        if self._command_bar:
            self._command_bar.open()

    def _show_activity_centre(self) -> None:
        """Show activity centre."""
        if self._activity_centre:
            self._activity_centre.open()

    def _show_assistant_panel(self) -> None:
        """Show assistant panel."""
        if self._assistant_panel:
            self._assistant_panel.open()

    def _show_account_menu(self) -> None:
        """Show account menu."""
        # TODO: Implement account dropdown menu
        Logger.debug("MainShell: Account menu clicked")

    # Screen management
    def register_screen(self, screen_name: str, screen: MDScreen) -> None:
        """Register a screen for navigation."""
        self._screens[screen_name] = screen
        Logger.debug(f"MainShell: Registered screen: {screen_name}")

    def navigate_to(self, screen_name: str, **kwargs) -> None:
        """Navigate to a registered screen."""
        if screen_name in self._screens:
            self._content_area.clear_widgets()
            self._content_area.add_widget(self._screens[screen_name])
            self.current_screen = screen_name

            # Update top app bar title
            if self._top_app_bar:
                screen = self._screens[screen_name]
                self._top_app_bar.title = getattr(screen, "screen_title", screen_name.capitalize())

            Logger.info(f"MainShell: Navigated to {screen_name}")
        else:
            Logger.warning(f"MainShell: Screen not registered: {screen_name}")

    def show_login(self) -> None:
        """Show login screen."""
        # Create a simple login screen if not registered
        if "login" not in self._screens:
            from ..modules.dashboard import DashboardScreen
            login_screen = MDScreen(name="login")
            login_screen.screen_title = "Login"
            # TODO: Add actual login form
            label = MDLabel(text="Login Screen - TODO", halign="center", valign="center")
            login_screen.add_widget(label)
            self.register_screen("login", login_screen)

        self.navigate_to("login")

    def show_workspace(self, workspace_id: str | None = None) -> None:
        """Show the main workspace (dashboard by default)."""
        if workspace_id and workspace_id in self._screens:
            self.navigate_to(workspace_id)
        elif "dashboard" in self._screens:
            self.navigate_to("dashboard")
        else:
            # Create default dashboard
            from ..modules.dashboard import DashboardScreen
            dashboard = DashboardScreen(app=self.app)
            self.register_screen("dashboard", dashboard)
            self.navigate_to("dashboard")