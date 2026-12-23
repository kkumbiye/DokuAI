"""Doku desktop application - lifecycle and routing.

Structure (behaviour / layout separation):

* ``api.py`` - the backend HTTP client (single shared instance).
* ``ui/`` - reusable widget templates (``.py`` class + ``.kv`` layout).
* ``screens/<name>/`` - one package per screen: behaviour in ``.py``,
  layout in ``.kv``.
* ``resources/`` - reference docs and best practices used to build the app.

This module only wires the shell: KV loading, theme application, login ->
workspace switching, destination routing and the shared record-detail dialog.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

# Make the shared UI package (packages/doku_ui) importable no matter how the
# app is launched.  This must run before any kivy or doku_ui import below.
_ROOT = Path(__file__).resolve().parents[2]
_PACKAGES = _ROOT / "packages"
if str(_PACKAGES) not in sys.path:
    sys.path.insert(0, str(_PACKAGES))

from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.screenmanager import ScreenManager, SlideTransition
from kivymd.app import MDApp
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.dialog import (
    MDDialog,
    MDDialogButtonContainer,
    MDDialogHeadlineText,
    MDDialogSupportingText,
)

from desktop.api import DokuAPIError, client
from desktop.screens import VIEW_META, VIEWS
from desktop.screens.login.login_screen import LoginScreen
from desktop.screens.shell.main_screen import MainScreen, fetch_nav_badges
from doku_ui.components import DokuEmptyState, DokuToast
from doku_ui.theme import apply_theme

# Load every layout file: reusable templates first, then screens.
_DESKTOP_DIR = Path(__file__).resolve().parent
for _kv_path in sorted(_DESKTOP_DIR.glob("ui/*.kv")) + sorted(
    _DESKTOP_DIR.glob("screens/*/*.kv")
):
    Builder.load_file(str(_kv_path))


def fetch_permission_codes() -> tuple[set[str], bool]:
    """The signed-in user's effective permission codes plus a load flag.

    ``identity/me/permissions/`` requires the ``X-Doku-Business-ID`` header
    (it resolves the caller's membership in that business), so the caller must
    have set ``client.business_id`` first.  Returns ``(codes, True)`` on
    success, ``(set(), False)`` when the request failed -- callers warn and fall
    back to public destinations only.
    """
    try:
        payload = client.get("identity/me/permissions/")
        return set((payload.get("data") or {}).get("permissions") or []), True
    except DokuAPIError:
        return set(), False


class DokuApp(MDApp):
    """Main application class."""

    def __init__(self, **kwargs: Any):
        super().__init__(**kwargs)
        self.title = "Doku"
        self.manager: ScreenManager | None = None
        self.login_screen: LoginScreen | None = None
        self.main_screen: MainScreen | None = None
        self.current_destination: str | None = None
        self._dialog: MDDialog | None = None

    # -- KivyMD theme hook ---------------------------------------------------

    def apply_theme(self, *_args: Any) -> None:
        """Let doku_ui own the palette (called by KivyMD on start)."""
        apply_theme(self)

    # -- lifecycle -----------------------------------------------------------

    def build(self) -> ScreenManager:
        from kivy.core.window import Window

        # Register fonts and the token-driven theme before any screen is built.
        # KivyMD does not reliably call the ``apply_theme`` hook on startup.
        self.apply_theme()

        Window.size = (1280, 800)
        Window.minimum_width = dp(1024)
        Window.minimum_height = dp(640)

        manager = ScreenManager(transition=SlideTransition(duration=0.2))
        self.login_screen = LoginScreen(self)
        self.main_screen = MainScreen(self)
        manager.add_widget(self.login_screen)
        manager.add_widget(self.main_screen)
        self.manager = manager

        health = client.health()
        if health and health.get("database") == "ok":
            self.main_screen.set_status("Local backend: connected")
        else:
            self.main_screen.set_status(
                "Local backend: not reachable \u2014 start it with: manage.py runserver"
            )
        return manager

    def on_start(self) -> None:
        self.root.current = "login"

    # -- destination routing -------------------------------------------------

    def show(self, destination: str) -> None:
        """Route to a destination view in the workspace."""
        view_class = VIEWS.get(destination)
        if view_class is None:
            return
        self.current_destination = destination
        screen = self.main_screen
        title, subtitle = VIEW_META.get(destination, (destination, ""))
        screen.ids.header.title = title
        if subtitle:
            screen.ids.header.subtitle = subtitle
        screen.set_active(destination)

        screen.ids.content.clear_widgets()
        try:
            screen.ids.content.add_widget(view_class(self))
        except DokuAPIError as exc:
            screen.ids.content.add_widget(
                DokuEmptyState(
                    title=exc.message,
                    message="Check that the local backend is running, then try this screen again.",
                )
            )

    def on_authenticated(self) -> None:
        try:
            businesses = client.paginate("identity/me/businesses/", page_size=20)
        except DokuAPIError as exc:
            DokuToast.show(exc.message, kind="error")
            return
        if not businesses:
            DokuToast.show("No business is linked to this account yet.", kind="warning")
            return
        active = next(
            (b for b in businesses if b.get("status") == "active"), businesses[0]
        )
        client.business_id = active.get("business") or active.get("id")
        self.main_screen.ids.header.subtitle = (
            active.get("business_name") or active.get("name") or ""
        )

        # Role-aware navigation: fetch effective permissions once and rebuild
        # the rail so the user only sees destinations they can open.
        codes, permissions_loaded = fetch_permission_codes()
        if not permissions_loaded:
            DokuToast.show(
                "Could not load your permissions; showing public destinations only.",
                kind="warning",
            )
        self.main_screen.build_navigation(codes)
        self.main_screen.set_badges(fetch_nav_badges())
        self.main_screen.set_unread(self.main_screen.fetch_notification_unread())

        self.manager.current = "main"
        self.show("Command Centre")

    def refresh_nav_badges(self) -> None:
        """Re-fetch navigation counts after an approval decision."""
        self.main_screen.set_badges(fetch_nav_badges())

    # -- shared dialogs ------------------------------------------------------

    def show_detail(self, row: dict[str, Any], fields: list[str]) -> None:
        """Open the record-detail dialog for a clicked table row."""
        lines = []
        for key in fields:
            value = row.get(key)
            if value in (None, ""):
                continue
            label = key.replace("_", " ").title()
            lines.append(f"{label}: {value}")
        if self._dialog is not None:
            self._dialog.dismiss()
        self._dialog = MDDialog(
            MDDialogHeadlineText(
                text=str(
                    row.get("sale_number")
                    or row.get("name")
                    or row.get("job_number")
                    or "Details"
                )
            ),
            MDDialogSupportingText(text="\n".join(lines) or "No details."),
            MDDialogButtonContainer(
                MDButton(MDButtonText(text="Close"), style="text"),
            ),
        )
        self._dialog.open()


def main() -> None:
    DokuApp().run()


if __name__ == "__main__":
    main()
