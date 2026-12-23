"""
Doku Main Application Class

The primary KivyMD application class for the Doku desktop client.
"""

from kivymd.app import MDApp
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager
from kivy import Logger

from ..shell.main_shell import MainShell
from ..state.session_state import SessionState
from ..services.authentication_service import AuthenticationService
from ..api.api_client import ApiClient


class DokuApp(MDApp):
    """
    Main Doku Desktop Application.

    Manages the application lifecycle, screen navigation,
    and coordination between UI and services.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = "DokuAI"
        self.icon = "resources/icons/doku_icon.png"

        # Core services
        self._api_client: ApiClient | None = None
        self._auth_service: AuthenticationService | None = None
        self._session_state: SessionState | None = None

        # UI components
        self._screen_manager: ScreenManager | None = None
        self._main_shell: MainShell | None = None

        Logger.info("DokuApp: Application instance created")

    def build(self):
        """Build the application UI."""
        Logger.info("DokuApp: Building application UI")

        # Configure theme
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.accent_palette = "Amber"

        # Configure window
        Window.minimum_width = 1024
        Window.minimum_height = 768

        # Initialize core services
        self._initialize_services()

        # Create screen manager
        self._screen_manager = ScreenManager()

        # Create main shell (contains navigation, workspaces, etc.)
        self._main_shell = MainShell(app=self)
        self._screen_manager.add_widget(self._main_shell)

        Logger.info("DokuApp: Application UI built successfully")
        return self._screen_manager

    def _initialize_services(self) -> None:
        """Initialize core application services."""
        # API client
        self._api_client = ApiClient()

        # Authentication service
        self._auth_service = AuthenticationService(api_client=self._api_client)

        # Session state
        self._session_state = SessionState()

        Logger.debug("DokuApp: Core services initialized")

    def on_start(self) -> None:
        """Called when the application starts."""
        Logger.info("DokuApp: Application started")

        # Check for existing session
        self._session_state.load_session()

        # If authenticated, restore session
        if self._session_state.is_authenticated:
            self._auth_service.restore_session(self._session_state.auth_token)
            self._main_shell.show_workspace()
        else:
            self._main_shell.show_login()

    def on_stop(self) -> None:
        """Called when the application stops."""
        Logger.info("DokuApp: Application stopping")

        # Save session state
        self._session_state.save_session()

        # Cleanup services
        if self._api_client:
            self._api_client.close()

    # Property accessors for services
    @property
    def api_client(self) -> ApiClient:
        return self._api_client

    @property
    def auth_service(self) -> AuthenticationService:
        return self._auth_service

    @property
    def session_state(self) -> SessionState:
        return self._session_state

    @property
    def screen_manager(self) -> ScreenManager:
        return self._screen_manager

    @property
    def main_shell(self) -> MainShell:
        return self._main_shell

    # Navigation helpers
    def navigate_to(self, screen_name: str, **kwargs) -> None:
        """Navigate to a specific screen."""
        if self._main_shell:
            self._main_shell.navigate_to(screen_name, **kwargs)

    def show_workspace(self, workspace_id: str | None = None) -> None:
        """Show the main workspace."""
        if self._main_shell:
            self._main_shell.show_workspace(workspace_id)

    def show_login(self) -> None:
        """Show the login screen."""
        if self._main_shell:
            self._main_shell.show_login()