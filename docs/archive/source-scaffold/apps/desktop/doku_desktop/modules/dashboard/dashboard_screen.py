"""
Dashboard Screen

Main dashboard with overview widgets, metrics, and quick actions.
"""

from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDButton, MDButtonText, MDButtonIcon
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.toolbar import MDTopAppBar
from kivy.metrics import dp, sp
from kivy.properties import StringProperty, ObjectProperty
from kivy import Logger

from ....application.app import DokuApp


class DashboardScreen(MDScreen):
    """
    Main dashboard screen.

    Displays key metrics, recent activity, and quick access to common tasks.
    """

    screen_title = StringProperty("Dashboard")
    app = ObjectProperty(None)

    def __init__(self, app: DokuApp = None, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        self.name = "dashboard"
        self._build_ui()
        Logger.debug("DashboardScreen: Initialized")

    def _build_ui(self) -> None:
        """Build the dashboard UI."""
        # Main scrollable layout
        scroll = MDScrollView()
        self.add_widget(scroll)

        main_layout = MDBoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(16),
            adaptive_height=True,
        )
        scroll.add_widget(main_layout)

        # Header section
        header = self._build_header()
        main_layout.add_widget(header)

        # Metrics cards
        metrics = self._build_metrics()
        main_layout.add_widget(metrics)

        # Quick actions
        actions = self._build_quick_actions()
        main_layout.add_widget(actions)

        # Recent activity / charts placeholder
        charts = self._build_charts_section()
        main_layout.add_widget(charts)

    def _build_header(self) -> MDBoxLayout:
        """Build header with welcome and date."""
        header = MDBoxLayout(orientation="horizontal", size_hint_y=None, height=dp(60), spacing=dp(16))

        # Welcome text
        welcome_layout = MDBoxLayout(orientation="vertical", spacing=dp(4))
        user_name = "User"
        if self.app and self.app.session_state.user_name:
            user_name = self.app.session_state.user_name

        welcome_layout.add_widget(MDLabel(
            text=f"Welcome back, {user_name}!",
            font_style="Headline",
            role="large",
            adaptive_height=True,
        ))
        welcome_layout.add_widget(MDLabel(
            text="Here's what's happening with your business today",
            font_style="Body",
            role="medium",
            theme_text_color="Hint",
            adaptive_height=True,
        ))
        header.add_widget(welcome_layout)

        # Spacer
        header.add_widget(MDBoxLayout())

        # Date/time
        from datetime import datetime
        header.add_widget(MDLabel(
            text=datetime.now().strftime("%A, %B %d, %Y"),
            font_style="Title",
            role="medium",
            theme_text_color="Secondary",
            halign="right",
            adaptive_height=True,
        ))

        return header

    def _build_metrics(self) -> MDGridLayout:
        """Build metrics cards grid."""
        grid = MDGridLayout(
            cols=4,
            adaptive_height=True,
            spacing=dp(16),
            padding=dp(0),
            row_force_default=True,
            row_default_height=dp(120),
        )

        metrics_data = [
            ("Today's Sales", "$12,345.67", "trending-up", "success", "+12.5% vs yesterday"),
            ("Orders", "47", "package-variant", "primary", "5 pending"),
            ("Customers", "1,234", "account-group", "info", "3 new today"),
            ("Low Stock", "5", "alert-circle", "warning", "Requires attention"),
        ]

        for title, value, icon, color, subtitle in metrics_data:
            card = self._create_metric_card(title, value, icon, color, subtitle)
            grid.add_widget(card)

        return grid

    def _create_metric_card(self, title: str, value: str, icon: str, color: str, subtitle: str) -> MDCard:
        """Create a metric card."""
        card = MDCard(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(8),
            radius=dp(12),
            elevation=2,
        )

        # Icon and trend
        top_row = MDBoxLayout(orientation="horizontal")
        top_row.add_widget(MDLabel(text=icon, font_style="Icon", font_size=sp(24), theme_text_color=color))
        top_row.add_widget(MDBoxLayout())  # Spacer
        card.add_widget(top_row)

        # Value
        card.add_widget(MDLabel(
            text=value,
            font_style="Headline",
            role="medium",
            adaptive_height=True,
        ))

        # Title
        card.add_widget(MDLabel(
            text=title,
            font_style="Label",
            role="large",
            theme_text_color="Secondary",
            adaptive_height=True,
        ))

        # Subtitle
        card.add_widget(MDLabel(
            text=subtitle,
            font_style="Label",
            role="small",
            theme_text_color="Hint",
            adaptive_height=True,
        ))

        return card

    def _build_quick_actions(self) -> MDBoxLayout:
        """Build quick actions section."""
        section = MDBoxLayout(orientation="vertical", spacing=dp(12), adaptive_height=True)

        # Section title
        section.add_widget(MDLabel(
            text="Quick Actions",
            font_style="Title",
            role="large",
            adaptive_height=True,
        ))

        # Actions grid
        actions_grid = MDGridLayout(
            cols=4,
            adaptive_height=True,
            spacing=dp(12),
            row_force_default=True,
            row_default_height=dp(100),
        )

        actions = [
            ("New Sale", "cash-register", "primary", lambda: self._nav("pos")),
            ("Add Customer", "account-plus", "secondary", lambda: self._nav("customers")),
            ("Add Product", "package-variant-plus", "secondary", lambda: self._nav("products")),
            ("New Order", "clipboard-plus", "secondary", lambda: self._nav("orders")),
            ("Check Stock", "warehouse", "secondary", lambda: self._nav("inventory")),
            ("Create PO", "cart-plus", "secondary", lambda: self._nav("procurement")),
            ("Print Receipt", "printer", "secondary", lambda: self._nav("printing")),
            ("View Reports", "chart-bar", "secondary", lambda: self._nav("reports")),
        ]

        for title, icon, style, callback in actions:
            btn = self._create_action_button(title, icon, style, callback)
            actions_grid.add_widget(btn)

        section.add_widget(actions_grid)
        return section

    def _create_action_button(self, title: str, icon: str, style: str, callback) -> MDButton:
        """Create an action button."""
        btn = MDButton(
            MDButtonIcon(icon=icon, pos_hint={"center_x": 0.5}),
            MDButtonText(text=title, pos_hint={"center_x": 0.5}),
            style="outlined" if style == "secondary" else "filled",
            orientation="vertical",
            pos_hint={"center_x": 0.5},
            on_release=lambda x: callback(),
        )
        return btn

    def _build_charts_section(self) -> MDBoxLayout:
        """Build charts/activity section."""
        section = MDBoxLayout(orientation="vertical", spacing=dp(12), adaptive_height=True)

        section.add_widget(MDLabel(
            text="Sales Overview",
            font_style="Title",
            role="large",
            adaptive_height=True,
        ))

        # Placeholder chart card
        chart_card = MDCard(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(8),
            radius=dp(12),
            elevation=2,
            size_hint_y=None,
            height=dp(200),
        )

        chart_card.add_widget(MDLabel(
            text="📈 Sales Chart Placeholder",
            halign="center",
            valign="center",
            theme_text_color="Hint",
        ))

        chart_card.add_widget(MDLabel(
            text="Weekly sales trend chart will appear here",
            halign="center",
            theme_text_color="Hint",
            font_style="Body",
            role="small",
        ))

        section.add_widget(chart_card)

        # Recent activity
        section.add_widget(MDLabel(
            text="Recent Activity",
            font_style="Title",
            role="large",
            adaptive_height=True,
        ))

        activity_card = MDCard(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(8),
            radius=dp(12),
            elevation=2,
            adaptive_height=True,
        )

        activities = [
            ("Sale completed", "#1234 - $234.56", "2 min ago"),
            ("New customer", "Acme Corp added", "15 min ago"),
            ("Stock updated", "Widget Pro +50 units", "1 hour ago"),
            ("Payment received", "Invoice #567 - $1,200", "2 hours ago"),
        ]

        for action, detail, time in activities:
            item = MDBoxLayout(orientation="horizontal", size_hint_y=None, height=dp(48), spacing=dp(12))
            item.add_widget(MDLabel(text=action, font_style="Body", role="medium", size_hint_x=0.4))
            item.add_widget(MDLabel(text=detail, font_style="Body", role="small", theme_text_color="Secondary", size_hint_x=0.4))
            item.add_widget(MDLabel(text=time, font_style="Label", role="small", theme_text_color="Hint", halign="right", size_hint_x=0.2))
            activity_card.add_widget(item)

        section.add_widget(activity_card)

        return section

    def _nav(self, screen_name: str) -> None:
        """Navigate to a screen."""
        if self.app:
            self.app.navigate_to(screen_name)