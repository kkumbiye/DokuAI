"""
Identity API Tests

Tests for identity API endpoints.
"""

import pytest
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from django.urls import reverse

User = get_user_model()


@pytest.mark.django_db
class TestUserAPI:
    """Tests for User API endpoints."""

    def test_list_users_unauthenticated(self, api_client):
        """Test unauthenticated access denied."""
        url = reverse("user-list")
        response = api_client.get(url)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_list_users_authenticated(self, authenticated_client):
        """Test authenticated user list."""
        url = reverse("user-list")
        response = authenticated_client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert "results" in response.data

    def test_get_current_user(self, authenticated_client, user):
        """Test get current user."""
        url = reverse("user-me")
        response = authenticated_client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert response.data["email"] == user.email

    def test_update_current_user(self, authenticated_client, user):
        """Test update current user."""
        url = reverse("user-update-me")
        response = authenticated_client.patch(url, {"first_name": "Updated"})
        assert response.status_code == status.HTTP_200_OK
        assert response.data["first_name"] == "Updated"

    def test_create_user_admin(self, admin_client, business):
        """Test create user as admin."""
        url = reverse("user-list")
        data = {
            "email": "newuser@example.com",
            "password": "testpass123",
            "password_confirm": "testpass123",
            "first_name": "New",
            "last_name": "User",
        }
        response = admin_client.post(url, data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["email"] == "newuser@example.com"


@pytest.mark.django_db
class TestSessionAPI:
    """Tests for Session API endpoints."""

    def test_list_sessions(self, authenticated_client, user):
        """Test list user sessions."""
        url = reverse("session-list")
        response = authenticated_client.get(url)
        assert response.status_code == status.HTTP_200_OK

    def test_cannot_access_other_sessions(self, authenticated_client, user2):
        """Test user cannot access other user's sessions."""
        # This test would need session creation for user2
        pass


@pytest.mark.django_db
class TestAPIKeyAPI:
    """Tests for API Key API endpoints."""

    def test_create_api_key(self, authenticated_client, business):
        """Test create API key."""
        url = reverse("api-key-list")
        data = {
            "name": "Test API Key",
            "scopes": ["read", "write"],
        }
        response = authenticated_client.post(url, data)
        assert response.status_code == status.HTTP_201_CREATED
        assert "full_key" in response.data
        assert response.data["name"] == "Test API Key"

    def test_list_api_keys(self, authenticated_client):
        """Test list API keys."""
        url = reverse("api-key-list")
        response = authenticated_client.get(url)
        assert response.status_code == status.HTTP_200_OK

    def test_revoke_api_key(self, authenticated_client, api_key):
        """Test revoke API key."""
        url = reverse("api-key-revoke", kwargs={"pk": api_key.pk})
        response = authenticated_client.post(url)
        assert response.status_code == status.HTTP_200_OK

    def test_regenerate_api_key(self, authenticated_client, api_key):
        """Test regenerate API key."""
        url = reverse("api-key-regenerate", kwargs={"pk": api_key.pk})
        response = authenticated_client.post(url)
        assert response.status_code == status.HTTP_200_OK
        assert "full_key" in response.data