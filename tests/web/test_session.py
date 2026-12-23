"""Web client tests for session expiry and the AUTH-02 lock screen.

The server is the authority: once a session is idle past the configured
policy, every application URL redirects to the lock screen and no business
screens render until the password is confirmed.
"""

import re
import time

from django.conf import settings
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from web.session import SESSION_ACTIVITY_KEY as ACTIVITY
from web.session import SESSION_LOCKED_KEY as SECURITY

from modules.identity.services import add_membership, bootstrap_business, create_user
from modules.products.models import Product

PASSWORD = "correct horse battery staple"
GENERIC_UNLOCK_ERROR = "The password is incorrect."
EMPTY_UNLOCK_ERROR = "Enter your password to unlock."


def _extract_csrf_token(html: str) -> str:
    match = re.search(r'name="csrfmiddlewaretoken"\s+value="([^"]+)"', html)
    if not match:
        raise AssertionError("CSRF token not found in lock page")
    return match.group(1)


class SessionTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.business, cls.branch, cls.owner = bootstrap_business(
            business_name="Kumul Stationery & Printing",
            owner_username="owner",
            owner_password=PASSWORD,
            owner_email="owner@kumul.example",
        )
        cls.user = create_user(
            username="cashier",
            password=PASSWORD,
            first_name="Mary",
            last_name="Kila",
        )
        add_membership(
            user=cls.user,
            business=cls.business,
            role_names=["Cashier"],
            assigned_by=cls.owner,
        )

    def setUp(self):
        self.client.force_login(self.user)

    def _force_idle(self, seconds_ago=901):
        session = self.client.session
        session[SECURITY] = False
        session[ACTIVITY] = time.time() - seconds_ago
        session.save()

    def _force_locked(self):
        session = self.client.session
        session[SECURITY] = True
        session[ACTIVITY] = time.time() - 901
        session.save()


class SessionPolicyTests(TestCase):
    def test_session_policy_defaults_are_configured(self):
        self.assertEqual(settings.SESSION_COOKIE_AGE, 86400)
        self.assertEqual(settings.DOKU_SESSION_IDLE_LOCK_SECONDS, 900)
        self.assertTrue(settings.SESSION_COOKIE_HTTPONLY)
        self.assertEqual(settings.SESSION_COOKIE_SAMESITE, "Lax")

    def test_active_session_timestamp_is_refreshed(self):
        user = create_user(username="active-clerk", password=PASSWORD)
        client = Client()
        client.force_login(user)
        session = client.session
        session[ACTIVITY] = time.time() - 100
        session.save()

        response = client.get(reverse("web:app"))

        self.assertEqual(response.status_code, 200)
        refreshed = client.session[ACTIVITY]
        self.assertGreater(refreshed, time.time() - 5)

    @override_settings(DOKU_SESSION_IDLE_LOCK_SECONDS=0)
    def test_idle_lock_can_be_disabled_by_configuration(self):
        user = create_user(username="unlocked-clerk", password=PASSWORD)
        client = Client()
        client.force_login(user)
        session = client.session
        session[ACTIVITY] = time.time() - 100000
        session.save()

        response = client.get(reverse("web:app"))

        self.assertEqual(response.status_code, 200)


class IdleLockTests(SessionTestCase):
    def test_idle_session_redirects_to_lock_screen_before_app_content(self):
        self._force_idle()

        response = self.client.get(reverse("web:app"))

        self.assertRedirects(
            response,
            f"{reverse('web:lock')}?next=/app/",
            fetch_redirect_response=False,
        )
        lock = self.client.get(response.url)
        self.assertEqual(lock.status_code, 200)
        self.assertTemplateUsed(lock, "web/lock.html")
        self.assertTrue(self.client.session[SECURITY])

    def test_locked_session_blocks_module_screens_and_form_posts(self):
        self._force_locked()

        listing = self.client.get(reverse("web:products"))
        self.assertRedirects(
            listing,
            f"{reverse('web:lock')}?next=/app/products/",
            fetch_redirect_response=False,
        )

        created = self.client.post(
            reverse("web:product_new"),
            {
                "sku": "LOCK-001",
                "name": "Locked Attempt",
                "unit_of_measure": "Each",
                "selling_price": "9.00",
                "purchase_cost": "4.00",
                "reorder_level": "1",
                "track_inventory": "on",
            },
        )
        self.assertEqual(created.status_code, 302)
        self.assertTrue(created.url.startswith(reverse("web:lock")))
        self.assertFalse(Product.objects.filter(sku="LOCK-001").exists())


class LockScreenTests(SessionTestCase):
    def test_lock_screen_shows_identity_and_safe_unlock_form_only(self):
        self._force_locked()
        response = self.client.get(reverse("web:lock"), {"next": "/app/products/"})

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "web/lock.html")
        self.assertTemplateNotUsed(response, "web/base_app.html")
        html = response.content.decode()

        # AUTH-02 elements: business identity, current user, password unlock,
        # switch user.
        self.assertIn("Kumul Stationery &amp; Printing", html)
        self.assertIn("Mary Kila", html)
        self.assertIn('id="password"', html)
        self.assertIn('name="password"', html)
        self.assertIn('type="password"', html)
        self.assertIn('autocomplete="current-password"', html)
        self.assertIn("required", html)
        self.assertIn("Unlock", html)
        self.assertIn("Switch user", html)
        self.assertIn('action="/lock/"', html)
        self.assertIn('action="/logout/"', html)
        self.assertIn('name="csrfmiddlewaretoken"', html)
        self.assertIn('name="next" value="/app/products/"', html)

        # No workspace shell, navigation or business data while locked.
        self.assertNotIn('id="main-content"', html)
        self.assertNotIn('href="/app/products/"', html)
        self.assertNotIn("Command Centre", html)
        self.assertNotIn("PEN-001", html)

    def test_unlock_page_requires_authentication(self):
        self.client.logout()

        response = self.client.get(reverse("web:lock"))

        self.assertRedirects(
            response,
            reverse("web:login"),
            fetch_redirect_response=False,
        )

    def test_unlocked_session_is_redirected_away_from_lock(self):
        response = self.client.get(reverse("web:lock"))

        self.assertRedirects(
            response,
            reverse("web:app"),
            fetch_redirect_response=False,
        )

    def test_idle_request_creates_lock_before_any_app_output(self):
        self._force_idle()

        response = self.client.get(reverse("web:products"))

        self.assertEqual(response.status_code, 302)
        self.assertNotIn("Ballpoint", response.content.decode(errors="ignore"))


class UnlockTests(SessionTestCase):
    def test_correct_password_unlocks_and_returns_to_next(self):
        self._force_locked()

        response = self.client.post(
            reverse("web:lock"),
            {"password": PASSWORD, "next": "/app/products/"},
        )

        self.assertRedirects(
            response,
            "/app/products/",
            fetch_redirect_response=False,
        )
        self.assertFalse(self.client.session[SECURITY])
        self.assertGreater(self.client.session[ACTIVITY], time.time() - 5)

        page = self.client.get("/app/products/")
        self.assertEqual(page.status_code, 200)

    def test_wrong_password_keeps_lock_with_generic_error(self):
        self._force_locked()

        response = self.client.post(
            reverse("web:lock"),
            {"password": "wrong-password", "next": "/app/"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, GENERIC_UNLOCK_ERROR)
        self.assertTrue(self.client.session[SECURITY])

        app = self.client.get(reverse("web:app"))
        self.assertEqual(app.status_code, 302)
        self.assertTrue(app.url.startswith(reverse("web:lock")))

    def test_empty_password_prompts_for_password(self):
        self._force_locked()

        response = self.client.post(reverse("web:lock"), {"password": ""})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, EMPTY_UNLOCK_ERROR)
        self.assertTrue(self.client.session[SECURITY])

    def test_unlock_rejects_external_or_non_app_next(self):
        self._force_locked()

        external = self.client.post(
            reverse("web:lock"),
            {"password": PASSWORD, "next": "https://evil.example/steal"},
        )
        self.assertRedirects(
            external,
            reverse("web:app"),
            fetch_redirect_response=False,
        )

        self._force_locked()
        login_loop = self.client.post(
            reverse("web:lock"),
            {"password": PASSWORD, "next": reverse("web:login")},
        )
        self.assertRedirects(
            login_loop,
            reverse("web:app"),
            fetch_redirect_response=False,
        )

    def test_switch_user_logs_out_and_clears_session(self):
        self._force_locked()

        response = self.client.post(reverse("web:logout"))

        self.assertRedirects(
            response,
            reverse("web:login"),
            fetch_redirect_response=False,
        )
        self.assertNotIn("_auth_user_id", self.client.session)
        app = self.client.get(reverse("web:app"))
        self.assertEqual(app.status_code, 302)
        self.assertTrue(app.url.startswith(reverse("web:login")))

    def test_expired_session_redirects_to_login_with_next(self):
        self.client.logout()

        response = self.client.get(reverse("web:products"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("web:login"), response.url)
        self.assertIn("next=/app/products/", response.url)

    def test_unlock_post_requires_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)
        session = client.session
        session[SECURITY] = True
        session[ACTIVITY] = time.time() - 901
        session.save()

        blocked = client.post(reverse("web:lock"), {"password": PASSWORD, "next": "/app/"})
        self.assertEqual(blocked.status_code, 403)

        page = client.get(reverse("web:lock"), {"next": "/app/"})
        token = _extract_csrf_token(page.content.decode())
        unlocked = client.post(
            reverse("web:lock"),
            {"password": PASSWORD, "next": "/app/", "csrfmiddlewaretoken": token},
        )
        self.assertEqual(unlocked.status_code, 302)
        self.assertEqual(unlocked.url, reverse("web:app"))


class KeepAliveTests(SessionTestCase):
    def test_keepalive_refreshes_activity_for_unlocked_session(self):
        session = self.client.session
        session[ACTIVITY] = time.time() - 600
        session.save()

        response = self.client.post(reverse("web:lock_keepalive"))

        self.assertEqual(response.status_code, 204)
        self.assertGreater(self.client.session[ACTIVITY], time.time() - 5)

    def test_keepalive_rejects_locked_and_anonymous_requests(self):
        self._force_locked()
        locked = self.client.post(reverse("web:lock_keepalive"))
        self.assertEqual(locked.status_code, 409)

        self.client.logout()
        anonymous = self.client.post(reverse("web:lock_keepalive"))
        self.assertEqual(anonymous.status_code, 401)

    def test_app_shell_exposes_idle_policy_and_warning_hooks(self):
        response = self.client.get(reverse("web:app"))

        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        self.assertIn('data-idle-lock-seconds="900"', html)
        self.assertIn(f'data-keepalive-url="{reverse("web:lock_keepalive")}"', html)
        self.assertIn('id="session-warning"', html)
        self.assertIn('id="session-countdown"', html)
        self.assertIn('id="session-stay"', html)
        self.assertIn("/static/web/js/session.js", html)
