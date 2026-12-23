"""
Application State Management

Manages global application state including session, user preferences,
and runtime configuration.
"""

from dataclasses import dataclass, field
from typing import Optional, Dict, Any
from pathlib import Path
import json
from kivy import Logger


@dataclass
class ApplicationState:
    """
    Global application state.

    Persists session data, user preferences, and runtime configuration
    across application restarts.
    """

    # Session
    is_authenticated: bool = False
    auth_token: Optional[str] = None
    refresh_token: Optional[str] = None
    user_id: Optional[str] = None
    user_email: Optional[str] = None
    user_name: Optional[str] = None
    business_id: Optional[str] = None
    business_name: Optional[str] = None
    branch_id: Optional[str] = None
    branch_name: Optional[str] = None

    # Preferences
    theme_style: str = "Light"
    primary_palette: str = "Blue"
    accent_palette: str = "Amber"
    language: str = "en"
    auto_save_interval: int = 300  # seconds
    window_width: int = 1280
    window_height: int = 800
    window_maximized: bool = False

    # Runtime
    current_workspace: Optional[str] = None
    recent_workspaces: list = field(default_factory=list)
    open_tabs: list = field(default_factory=list)
    sidebar_collapsed: bool = False

    # Cache
    _cache: Dict[str, Any] = field(default_factory=dict)

    # Persistence
    _state_file: Path = field(
        default_factory=lambda: Path.home() / ".doku" / "session_state.json",
        init=False,
    )

    def __post_init__(self):
        self._state_file.parent.mkdir(parents=True, exist_ok=True)

    def load_session(self) -> bool:
        """Load session state from disk."""
        try:
            if self._state_file.exists():
                with open(self._state_file, "r", encoding="utf-8") as f:
                    data = json.load(f)

                # Restore session fields
                self.is_authenticated = data.get("is_authenticated", False)
                self.auth_token = data.get("auth_token")
                self.refresh_token = data.get("refresh_token")
                self.user_id = data.get("user_id")
                self.user_email = data.get("user_email")
                self.user_name = data.get("user_name")
                self.business_id = data.get("business_id")
                self.business_name = data.get("business_name")
                self.branch_id = data.get("branch_id")
                self.branch_name = data.get("branch_name")

                # Restore preferences
                self.theme_style = data.get("theme_style", self.theme_style)
                self.primary_palette = data.get("primary_palette", self.primary_palette)
                self.accent_palette = data.get("accent_palette", self.accent_palette)
                self.language = data.get("language", self.language)
                self.auto_save_interval = data.get("auto_save_interval", self.auto_save_interval)
                self.window_width = data.get("window_width", self.window_width)
                self.window_height = data.get("window_height", self.window_height)
                self.window_maximized = data.get("window_maximized", self.window_maximized)

                # Restore runtime
                self.current_workspace = data.get("current_workspace")
                self.recent_workspaces = data.get("recent_workspaces", [])
                self.open_tabs = data.get("open_tabs", [])
                self.sidebar_collapsed = data.get("sidebar_collapsed", False)

                Logger.info("ApplicationState: Session loaded from disk")
                return True

        except Exception as e:
            Logger.warning(f"ApplicationState: Failed to load session: {e}")

        return False

    def save_session(self) -> bool:
        """Save session state to disk."""
        try:
            data = {
                "is_authenticated": self.is_authenticated,
                "auth_token": self.auth_token,
                "refresh_token": self.refresh_token,
                "user_id": self.user_id,
                "user_email": self.user_email,
                "user_name": self.user_name,
                "business_id": self.business_id,
                "business_name": self.business_name,
                "branch_id": self.branch_id,
                "branch_name": self.branch_name,
                "theme_style": self.theme_style,
                "primary_palette": self.primary_palette,
                "accent_palette": self.accent_palette,
                "language": self.language,
                "auto_save_interval": self.auto_save_interval,
                "window_width": self.window_width,
                "window_height": self.window_height,
                "window_maximized": self.window_maximized,
                "current_workspace": self.current_workspace,
                "recent_workspaces": self.recent_workspaces[-10:],  # Keep last 10
                "open_tabs": self.open_tabs,
                "sidebar_collapsed": self.sidebar_collapsed,
            }

            with open(self._state_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)

            Logger.debug("ApplicationState: Session saved to disk")
            return True

        except Exception as e:
            Logger.error(f"ApplicationState: Failed to save session: {e}")
            return False

    def clear_session(self) -> None:
        """Clear all session data."""
        self.is_authenticated = False
        self.auth_token = None
        self.refresh_token = None
        self.user_id = None
        self.user_email = None
        self.user_name = None
        self.business_id = None
        self.business_name = None
        self.branch_id = None
        self.branch_name = None
        self.current_workspace = None
        self.open_tabs = []

        # Remove persisted session file
        try:
            if self._state_file.exists():
                self._state_file.unlink()
        except Exception as e:
            Logger.warning(f"ApplicationState: Failed to remove session file: {e}")

        Logger.info("ApplicationState: Session cleared")

    def set_authenticated(
        self,
        auth_token: str,
        refresh_token: str,
        user_id: str,
        user_email: str,
        user_name: str,
        business_id: str,
        business_name: str,
        branch_id: str | None = None,
        branch_name: str | None = None,
    ) -> None:
        """Set authenticated session data."""
        self.is_authenticated = True
        self.auth_token = auth_token
        self.refresh_token = refresh_token
        self.user_id = user_id
        self.user_email = user_email
        self.user_name = user_name
        self.business_id = business_id
        self.business_name = business_name
        self.branch_id = branch_id
        self.branch_name = branch_name
        self.save_session()

    def update_preferences(self, **kwargs) -> None:
        """Update user preferences."""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self.save_session()

    def add_recent_workspace(self, workspace_id: str) -> None:
        """Add workspace to recent list."""
        if workspace_id in self.recent_workspaces:
            self.recent_workspaces.remove(workspace_id)
        self.recent_workspaces.insert(0, workspace_id)
        self.recent_workspaces = self.recent_workspaces[:10]
        self.save_session()

    def get_cache(self, key: str, default: Any = None) -> Any:
        """Get cached value."""
        return self._cache.get(key, default)

    def set_cache(self, key: str, value: Any) -> None:
        """Set cached value."""
        self._cache[key] = value

    def clear_cache(self) -> None:
        """Clear all cached values."""
        self._cache.clear()