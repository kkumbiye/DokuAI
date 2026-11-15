"""HTTP client for the local Doku backend.

The desktop app never touches the database — all reads and writes go through
the local Django REST API over loopback.  This module wraps requests with:

* JWT access/refresh tokens (auto-refresh once on 401);
* the mandatory ``X-Doku-Business-ID`` header once a business is selected;
* the standard Doku envelope handling (``{"success": …}`` / error codes).
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import requests

_REPO_ROOT = Path(__file__).resolve().parents[2]
_DEFAULT_BASE = "http://127.0.0.1:8000"


class DokuAPIError(Exception):
    """Raised for any non-success backend response."""

    def __init__(self, message: str, code: str = "INTERNAL_ERROR", status: int = 0):
        super().__init__(message)
        self.message = message
        self.code = code
        self.status = status

    @property
    def is_auth_problem(self) -> bool:
        return self.code in {"AUTHENTICATION_REQUIRED", "INSUFFICIENT_PERMISSION"} and self.status in {
            401,
            403,
        }


def _load_env() -> None:
    try:
        from dotenv import load_dotenv

        load_dotenv(_REPO_ROOT / ".env")
    except Exception:  # pragma: no cover - dotenv is optional for the UI
        pass


_load_env()


def backend_base_url() -> str:
    host = os.environ.get("DOKU_API_HOST", "127.0.0.1")
    port = os.environ.get("DOKU_API_PORT", "8000")
    return f"http://{host}:{port}"


class DokuClient:
    """Small stateful wrapper around the Doku REST API."""

    def __init__(self, base_url: str | None = None):
        self.base_url = (base_url or backend_base_url()).rstrip("/")
        self.access_token: str | None = None
        self.refresh_token: str | None = None
        self.business_id: str | None = None
        self.branch_id: str | None = None
        self.username: str | None = None
        self.display_name: str = ""

    # -- auth ------------------------------------------------------------

    def login(self, username: str, password: str) -> dict[str, Any]:
        payload = self._request(
            "POST", "auth/login/", json={"username": username, "password": password},
            _no_auth=True,
        )
        data = payload.get("data") or {}
        self.access_token = data.get("access_token")
        self.refresh_token = data.get("refresh_token")
        self.username = username
        return data

    def logout(self) -> None:
        if self.refresh_token:
            try:
                self._request("POST", "auth/logout/", json={"refresh_token": self.refresh_token})
            except DokuAPIError:
                pass
        self.access_token = None
        self.refresh_token = None

    def health(self) -> dict[str, Any] | None:
        try:
            response = requests.get(f"{self.base_url}/health/", timeout=3)
            if response.status_code == 200:
                return response.json().get("data") or {}
        except requests.RequestException:
            pass
        return None

    # -- request plumbing -------------------------------------------------

    def _headers(self, *, with_auth: bool = True) -> dict[str, str]:
        headers: dict[str, str] = {}
        if with_auth and self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"
        if self.business_id:
            headers["X-Doku-Business-ID"] = str(self.business_id)
        if self.branch_id:
            headers["X-Doku-Branch-ID"] = str(self.branch_id)
        return headers

    def request(self, method: str, path: str, *, params=None, json=None) -> dict[str, Any]:
        return self._request(method, path, params=params, json=json)

    def get(self, path: str, *, params=None) -> dict[str, Any]:
        return self.request("GET", path, params=params)

    def post(self, path: str, *, json=None, params=None) -> dict[str, Any]:
        return self.request("POST", path, params=params, json=json)

    def _request(
        self,
        method: str,
        path: str,
        *,
        params=None,
        json=None,
        _no_auth: bool = False,
        _retry: bool = True,
    ) -> dict[str, Any]:
        url = f"{self.base_url}/api/v1/{path.lstrip('/')}"
        try:
            response = requests.request(
                method,
                url,
                params=params,
                json=json,
                headers=self._headers(with_auth=not _no_auth),
                timeout=15,
            )
        except requests.ConnectionError as exc:
            raise DokuAPIError(
                "Cannot reach the local Doku service. Start the backend and try again.",
                code="SERVICE_UNAVAILABLE",
            ) from exc
        except requests.Timeout as exc:
            raise DokuAPIError(
                "The local Doku service took too long to respond. Please try again.",
                code="TIMEOUT",
            ) from exc

        if response.status_code == 401 and not _no_auth and _retry and self.refresh_token:
            if self._refresh_tokens():
                return self._request(method, path, params=params, json=json, _retry=False)

        try:
            payload = response.json()
        except ValueError:
            payload = {}

        if response.status_code >= 400 or payload.get("success") is False:
            error = payload.get("error") or {}
            raise DokuAPIError(
                error.get("message") or f"Request failed (HTTP {response.status_code}).",
                code=error.get("code") or "INTERNAL_ERROR",
                status=response.status_code,
            )
        return payload

    def _refresh_tokens(self) -> bool:
        try:
            response = requests.post(
                f"{self.base_url}/api/v1/auth/refresh/",
                json={"refresh_token": self.refresh_token},
                timeout=10,
            )
            if response.status_code == 200:
                data = response.json().get("data") or {}
                self.access_token = data.get("access_token") or self.access_token
                self.refresh_token = data.get("refresh_token") or self.refresh_token
                return True
        except requests.RequestException:
            pass
        return False

    # -- convenience reads -------------------------------------------------

    def paginate(self, path: str, *, page_size: int = 100, params: dict | None = None) -> list[dict]:
        """Fetch all (or the first ``page_size``) rows of a list endpoint."""
        merged = {"page": 1, "page_size": page_size}
        if params:
            merged.update(params)
        payload = self.get(path, params=merged)
        data = payload.get("data") or {}
        if isinstance(data, dict):
            return data.get("results") or data.get("items") or []
        return data if isinstance(data, list) else []


#: Application-wide backend client.  Screens, the shell and the login flow all
#: share this instance so the JWT session (and business context) stays unique.
client = DokuClient()
