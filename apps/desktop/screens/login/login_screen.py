"""Login screen — behaviour.

Layout: ``login_screen.kv``.  The class only handles sign-in: it reads the
form fields declared in KV via ``self.ids``, authenticates against the local
backend and hands control back to the running :class:`~desktop.app.DokuApp`.
"""

from __future__ import annotations

from typing import Any

from kivymd.uix.screen import MDScreen

from desktop.api import DokuAPIError, client


class LoginScreen(MDScreen):
    """Login card shown when the app starts or the session expires."""

    def __init__(self, app: Any, **kwargs: Any):
        super().__init__(**kwargs)
        self.app = app
        self.name = "login"

    def sign_in(self, *args: Any) -> None:
        username = (self.ids.username_field.text or "").strip()
        password = self.ids.password_field.text or ""
        if not username or not password:
            self.ids.message_label.text = "Enter your username and password."
            return
        self.ids.message_label.text = "Signing in…"
        try:
            client.login(username, password)
            self.ids.message_label.text = ""
            self.app.on_authenticated()
        except DokuAPIError as exc:
            self.ids.message_label.text = exc.message
