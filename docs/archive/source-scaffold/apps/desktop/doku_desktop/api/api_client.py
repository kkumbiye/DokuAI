"""
API Client

HTTP client for communicating with the Doku backend API.
"""

import asyncio
import json
from typing import Optional, Dict, Any, Union
from urllib.parse import urljoin
from kivy import Logger

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class ApiClient:
    """
    Asynchronous API client for Doku backend.

    Handles:
    - Request/response serialization
    - Authentication headers
    - Error handling
    - Retry logic
    - Request/response logging
    """

    def __init__(self, base_url: str = None, timeout: int = 30):
        self._base_url = base_url or "http://localhost:8000/api/v1/"
        self._timeout = timeout
        self._auth_token: Optional[str] = None
        self._session: Optional[requests.Session] = None
        self._initialize_session()

    def _initialize_session(self) -> None:
        """Initialize requests session with retry strategy."""
        self._session = requests.Session()

        # Configure retry strategy
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "PUT", "DELETE", "OPTIONS", "TRACE", "POST"],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self._session.mount("http://", adapter)
        self._session.mount("https://", adapter)

        # Default headers
        self._session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "DokuDesktop/1.0",
        })

    def set_auth_token(self, token: str) -> None:
        """Set authorization token."""
        self._auth_token = token
        if self._session:
            self._session.headers["Authorization"] = f"Bearer {token}"

    def clear_auth_token(self) -> None:
        """Clear authorization token."""
        self._auth_token = None
        if self._session:
            self._session.headers.pop("Authorization", None)

    def _build_url(self, endpoint: str) -> str:
        """Build full URL from endpoint."""
        return urljoin(self._base_url, endpoint.lstrip("/"))

    def _request(
        self,
        method: str,
        endpoint: str,
        *,
        json: Dict[str, Any] = None,
        params: Dict[str, Any] = None,
        data: Any = None,
        headers: Dict[str, str] = None,
    ) -> Dict[str, Any]:
        """Make HTTP request."""
        url = self._build_url(endpoint)

        # Prepare headers
        request_headers = {}
        if headers:
            request_headers.update(headers)

        # Log request
        Logger.debug(f"API: {method} {url}")

        try:
            response = self._session.request(
                method=method,
                url=url,
                json=json,
                params=params,
                data=data,
                headers=request_headers,
                timeout=self._timeout,
            )

            # Log response
            Logger.debug(f"API: {method} {url} -> {response.status_code}")

            # Handle response
            if response.status_code == 204:
                return {"success": True}

            try:
                result = response.json()
            except json.JSONDecodeError:
                result = {"raw": response.text}

            if response.status_code >= 400:
                error_msg = result.get("detail", result.get("error", f"HTTP {response.status_code}"))
                raise ApiError(response.status_code, error_msg, result)

            return result

        except requests.exceptions.Timeout:
            raise ApiError(408, "Request timeout")
        except requests.exceptions.ConnectionError:
            raise ApiError(503, "Connection failed")
        except requests.exceptions.RequestException as e:
            raise ApiError(500, f"Request failed: {e}")

    # Convenience methods
    def get(self, endpoint: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """GET request."""
        return self._request("GET", endpoint, params=params)

    def post(self, endpoint: str, json: Dict[str, Any] = None, data: Any = None) -> Dict[str, Any]:
        """POST request."""
        return self._request("POST", endpoint, json=json, data=data)

    def put(self, endpoint: str, json: Dict[str, Any] = None) -> Dict[str, Any]:
        """PUT request."""
        return self._request("PUT", endpoint, json=json)

    def patch(self, endpoint: str, json: Dict[str, Any] = None) -> Dict[str, Any]:
        """PATCH request."""
        return self._request("PATCH", endpoint, json=json)

    def delete(self, endpoint: str) -> Dict[str, Any]:
        """DELETE request."""
        return self._request("DELETE", endpoint)

    # Async wrappers for use in async contexts
    async def aget(self, endpoint: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Async GET request."""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, lambda: self.get(endpoint, params))

    async def apost(self, endpoint: str, json: Dict[str, Any] = None, data: Any = None) -> Dict[str, Any]:
        """Async POST request."""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, lambda: self.post(endpoint, json, data))

    async def aput(self, endpoint: str, json: Dict[str, Any] = None) -> Dict[str, Any]:
        """Async PUT request."""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, lambda: self.put(endpoint, json))

    async def apatch(self, endpoint: str, json: Dict[str, Any] = None) -> Dict[str, Any]:
        """Async PATCH request."""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, lambda: self.patch(endpoint, json))

    async def adelete(self, endpoint: str) -> Dict[str, Any]:
        """Async DELETE request."""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, lambda: self.delete(endpoint))

    def close(self) -> None:
        """Close the session."""
        if self._session:
            self._session.close()
            self._session = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


class ApiError(Exception):
    """API error with status code and details."""

    def __init__(self, status_code: int, message: str, details: Dict[str, Any] = None):
        self.status_code = status_code
        self.message = message
        self.details = details or {}
        super().__init__(f"API Error {status_code}: {message}")