"""
Authentication Client

Specialized API client for authentication endpoints.
"""

from typing import Optional, Dict, Any
from .api_client import ApiClient


class AuthenticationClient:
    """
    Authentication-specific API client.

    Provides typed methods for auth endpoints.
    """

    def __init__(self, api_client: ApiClient):
        self._api = api_client

    async def login(self, email: str, password: str, business_id: str = None) -> Dict[str, Any]:
        """Login user."""
        payload = {"email": email, "password": password}
        if business_id:
            payload["business_id"] = business_id
        return await self._api.apost("/auth/login", json=payload)

    async def logout(self) -> Dict[str, Any]:
        """Logout user."""
        return await self._api.apost("/auth/logout")

    async def refresh(self, refresh_token: str) -> Dict[str, Any]:
        """Refresh access token."""
        return await self._api.apost("/auth/refresh", json={"refresh_token": refresh_token})

    async def me(self) -> Dict[str, Any]:
        """Get current user info."""
        return await self._api.aget("/auth/me")

    async def change_password(self, current: str, new: str) -> Dict[str, Any]:
        """Change password."""
        return await self._api.apost("/auth/change-password", json={
            "current_password": current,
            "new_password": new,
        })

    async def request_password_reset(self, email: str) -> Dict[str, Any]:
        """Request password reset."""
        return await self._api.apost("/auth/password-reset", json={"email": email})

    async def verify_password_reset(self, token: str, new_password: str) -> Dict[str, Any]:
        """Verify password reset token."""
        return await self._api.apost("/auth/password-reset/verify", json={
            "token": token,
            "new_password": new_password,
        })

    async def register(self, email: str, password: str, name: str, business_name: str) -> Dict[str, Any]:
        """Register new user and business."""
        return await self._api.apost("/auth/register", json={
            "email": email,
            "password": password,
            "name": name,
            "business_name": business_name,
        })