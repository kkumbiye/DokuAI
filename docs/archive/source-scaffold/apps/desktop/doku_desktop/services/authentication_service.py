"""
Authentication Service

Handles user authentication, token management, and session restoration.
"""

from typing import Optional, Dict, Any
from dataclasses import dataclass
from kivy import Logger

from ..api.api_client import ApiClient
from ..state.session_state import SessionState


@dataclass
class AuthResult:
    """Authentication result."""
    success: bool
    access_token: str = ""
    refresh_token: str = ""
    user_id: str = ""
    user_email: str = ""
    user_name: str = ""
    business_id: str = ""
    business_name: str = ""
    branch_id: str = ""
    branch_name: str = ""
    error: str = ""


class AuthenticationService:
    """
    Authentication service.

    Manages login, logout, token refresh, and session persistence.
    """

    def __init__(self, api_client: ApiClient, session_state: SessionState = None):
        self._api = api_client
        self._session = session_state
        Logger.debug("AuthenticationService: Initialized")

    async def login(self, email: str, password: str, business_id: str = None) -> AuthResult:
        """
        Authenticate user with email and password.

        Args:
            email: User email
            password: User password
            business_id: Optional business ID for multi-business users

        Returns:
            AuthResult with tokens and user info on success
        """
        try:
            payload = {"email": email, "password": password}
            if business_id:
                payload["business_id"] = business_id

            response = await self._api.post("/auth/login", json=payload)

            if response.get("success"):
                result = AuthResult(
                    success=True,
                    access_token=response["access_token"],
                    refresh_token=response["refresh_token"],
                    user_id=response["user"]["id"],
                    user_email=response["user"]["email"],
                    user_name=response["user"]["name"],
                    business_id=response["business"]["id"],
                    business_name=response["business"]["name"],
                    branch_id=response.get("branch", {}).get("id"),
                    branch_name=response.get("branch", {}).get("name"),
                )

                # Save to session
                if self._session:
                    self._session.set_authenticated(
                        auth_token=result.access_token,
                        refresh_token=result.refresh_token,
                        user_id=result.user_id,
                        user_email=result.user_email,
                        user_name=result.user_name,
                        business_id=result.business_id,
                        business_name=result.business_name,
                        branch_id=result.branch_id,
                        branch_name=result.branch_name,
                    )

                # Set auth header on API client
                self._api.set_auth_token(result.access_token)

                Logger.info(f"AuthenticationService: Login successful for {email}")
                return result

            else:
                error = response.get("error", "Invalid credentials")
                Logger.warning(f"AuthenticationService: Login failed for {email}: {error}")
                return AuthResult(success=False, error=error)

        except Exception as e:
            Logger.error(f"AuthenticationService: Login error: {e}")
            return AuthResult(success=False, error=str(e))

    async def logout(self) -> bool:
        """
        Logout current user.

        Returns:
            True if logout successful
        """
        try:
            # Call logout endpoint
            if self._session and self._session.auth_token:
                await self._api.post("/auth/logout")
        except Exception as e:
            Logger.warning(f"AuthenticationService: Logout API call failed: {e}")

        # Clear session regardless
        if self._session:
            self._session.clear_session()

        # Clear auth token
        self._api.clear_auth_token()

        Logger.info("AuthenticationService: Logout completed")
        return True

    async def refresh_token(self) -> bool:
        """
        Refresh access token using refresh token.

        Returns:
            True if refresh successful
        """
        if not self._session or not self._session.refresh_token:
            return False

        try:
            response = await self._api.post("/auth/refresh", json={
                "refresh_token": self._session.refresh_token
            })

            if response.get("success"):
                new_access = response["access_token"]
                new_refresh = response.get("refresh_token", self._session.refresh_token)

                # Update session
                self._session.auth_token = new_access
                self._session.refresh_token = new_refresh
                self._session.save_session()

                # Update API client
                self._api.set_auth_token(new_access)

                Logger.info("AuthenticationService: Token refreshed")
                return True

        except Exception as e:
            Logger.error(f"AuthenticationService: Token refresh failed: {e}")

        # If refresh fails, logout
        await self.logout()
        return False

    def restore_session(self, auth_token: str) -> bool:
        """
        Restore session with existing access token.

        Args:
            auth_token: Existing access token

        Returns:
            True if session restored successfully
        """
        try:
            self._api.set_auth_token(auth_token)

            # Validate token by fetching user info
            # In real implementation, call /auth/me endpoint
            # For now, assume valid if token exists
            if self._session and self._session.is_authenticated:
                Logger.info("AuthenticationService: Session restored")
                return True

        except Exception as e:
            Logger.error(f"AuthenticationService: Session restore failed: {e}")

        return False

    async def change_password(self, current_password: str, new_password: str) -> bool:
        """Change user password."""
        try:
            response = await self._api.post("/auth/change-password", json={
                "current_password": current_password,
                "new_password": new_password,
            })
            return response.get("success", False)
        except Exception as e:
            Logger.error(f"AuthenticationService: Change password failed: {e}")
            return False

    async def request_password_reset(self, email: str) -> bool:
        """Request password reset email."""
        try:
            response = await self._api.post("/auth/password-reset", json={"email": email})
            return response.get("success", False)
        except Exception as e:
            Logger.error(f"AuthenticationService: Password reset request failed: {e}")
            return False

    async def verify_password_reset(self, token: str, new_password: str) -> bool:
        """Verify password reset token and set new password."""
        try:
            response = await self._api.post("/auth/password-reset/verify", json={
                "token": token,
                "new_password": new_password,
            })
            return response.get("success", False)
        except Exception as e:
            Logger.error(f"AuthenticationService: Password reset verify failed: {e}")
            return False