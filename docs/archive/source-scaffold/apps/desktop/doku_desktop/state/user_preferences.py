"""
User Preferences

Manages user-specific preferences and settings.
"""

from dataclasses import dataclass, field
from typing import Dict, Any, Optional
from pathlib import Path
import json
from kivy import Logger


@dataclass
class UserPreferences:
    """
    User preferences and settings.

    Persisted per user across sessions.
    """

    # Appearance
    theme_style: str = "Light"  # "Light" or "Dark"
    primary_palette: str = "Blue"
    accent_palette: str = "Amber"
    font_scale: float = 1.0
    density: str = "standard"  # "standard", "comfortable", "compact"

    # Language & Region
    language: str = "en"
    date_format: str = "YYYY-MM-DD"
    time_format: str = "24h"
    currency: str = "USD"
    number_format: str = "US"  # "US", "EU", "SI"

    # Behavior
    auto_save_interval: int = 300  # seconds
    confirm_delete: bool = True
    confirm_discard_changes: bool = True
    show_tooltips: bool = True
    animate_transitions: bool = True
    remember_window_state: bool = True

    # Notifications
    notify_low_stock: bool = True
    notify_new_orders: bool = True
    notify_payments: bool = True
    notify_tasks: bool = True
    notification_sound: bool = True

    # Privacy
    analytics_opt_in: bool = False
    crash_reporting: bool = True

    # Advanced
    developer_mode: bool = False
    log_level: str = "INFO"

    # Custom preferences (extensible)
    custom: Dict[str, Any] = field(default_factory=dict)

    # Persistence
    _prefs_file: Path = field(
        default_factory=lambda: Path.home() / ".doku" / "user_preferences.json",
        init=False,
        repr=False,
    )

    def __post_init__(self):
        self._prefs_file.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> bool:
        """Load preferences from disk."""
        try:
            if self._prefs_file.exists():
                with open(self._prefs_file, "r", encoding="utf-8") as f:
                    data = json.load(f)

                for key, value in data.items():
                    if hasattr(self, key) and key not in ("_prefs_file", "custom"):
                        setattr(self, key, value)

                # Load custom preferences
                self.custom = data.get("custom", {})

                Logger.info("UserPreferences: Loaded from disk")
                return True
        except Exception as e:
            Logger.warning(f"UserPreferences: Failed to load: {e}")
        return False

    def save(self) -> bool:
        """Save preferences to disk."""
        try:
            data = {}
            for key in dir(self):
                if not key.startswith("_") and not callable(getattr(self, key)):
                    value = getattr(self, key)
                    if key != "custom":
                        data[key] = value

            data["custom"] = self.custom

            with open(self._prefs_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)

            Logger.debug("UserPreferences: Saved to disk")
            return True
        except Exception as e:
            Logger.error(f"UserPreferences: Failed to save: {e}")
            return False

    def reset_to_defaults(self) -> None:
        """Reset all preferences to defaults."""
        # Create a new instance with defaults
        defaults = UserPreferences()
        for key in dir(defaults):
            if not key.startswith("_") and not callable(getattr(defaults, key)):
                setattr(self, key, getattr(defaults, key))
        self.save()
        Logger.info("UserPreferences: Reset to defaults")

    def get(self, key: str, default: Any = None) -> Any:
        """Get a preference value."""
        if key in self.custom:
            return self.custom[key]
        return getattr(self, key, default)

    def set(self, key: str, value: Any) -> bool:
        """Set a preference value."""
        if hasattr(self, key) and not key.startswith("_") and key != "custom":
            setattr(self, key, value)
            return self.save()
        else:
            self.custom[key] = value
            return self.save()

    def apply_to_app(self, app) -> None:
        """Apply preferences to application."""
        # Theme
        app.theme_cls.theme_style = self.theme_style
        app.theme_cls.primary_palette = self.primary_palette
        app.theme_cls.accent_palette = self.accent_palette

        # Font scale
        from kivy.metrics import sp
        from kivy.config import Config
        Config.set("kivy", "font_scale", str(self.font_scale))

        # Density affects spacing
        # TODO: Apply density to UI components

        Logger.debug("UserPreferences: Applied to application")