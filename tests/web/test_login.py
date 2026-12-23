"""Web client tests for the Harbour login screen (SCR-002).

These tests drive the local browser client the way a person does: fetch the
page, submit the HTML form with a CSRF token, and follow the session.
"""

import re

from django.conf import settings
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from modules.identity.services import create_user

PASSWORD = "correct horse battery staple"
GENERIC_ERROR = "The username or password is incorrect."
MOCKUPS_USERNAME = "owner"
MOCKUPS_PASSWORD = "doku-demo-2026"


def _extract_csrf_token(html: str) -> str:
    match = re.search(r'name="csrfmiddlewaretoken"\s+value="([^"]+)"', html)
    if not match:
        raise AssertionError("CSRF token not found in login page")
    return match.group(1)


def _input_tag(html: str, name: str) -> str:
    match = re.search(rf"<input\b[^>]*\bname=\"{name}\"[^>]*>", html)
    if not match:
        raise AssertionError(f"input {name!r} not found")
    return match.group(0)


class LoginPageTests(TestCase):
    def setUp(self):
        self.user = create_user(
            username="cashier",
            password=PASSWORD,
            first_name="Mary",
            last_name="Kila",
        )

    def test_login_page_renders_harbour_form_contract(self):
        response = self.client.get(reverse("web:login"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "web/login.html")
        html = response.content.decode()

        # Brand panel with the animated wordmark host.
        self.assertIn("Doku", html)
        self.assertRegex(html, r'class="wordmark(?:\s[^"]*)?"')

        # One real POST form with CSRF.
        self.assertRegex(html, r'<form\b[^>]*method="post"')
        self.assertIn('action="/"', html)
        self.assertIn('name="csrfmiddlewaretoken"', html)

        # Username field: labelled, autofilled, identifier-safe, required, autofocus.
        self.assertIn('for="username"', html)
        username = _input_tag(html, "username")
        self.assertIn('id="username"', username)
        self.assertIn('type="text"', username)
        self.assertIn('autocomplete="username"', username)
        self.assertIn('autocapitalize="none"', username)
        self.assertIn('autocorrect="off"', username)
        self.assertIn('spellcheck="false"', username)
        self.assertIn("required", username)
        self.assertIn("autofocus", username)

        # Password field: masked, labelled, current-password autofill, required.
        self.assertIn('for="password"', html)
        password = _input_tag(html, "password")
        self.assertIn('id="password"', password)
        self.assertIn('type="password"', password)
        self.assertIn('autocomplete="current-password"', password)
        self.assertIn("required", password)
        self.assertNotIn("value=", password)

        # Accessible visibility toggle (button type=button with aria-pressed).
        self.assertRegex(
            html,
            r'<button\b[^>]*type="button"[^>]*aria-pressed="false"[^>]*>',
        )
        self.assertIn('aria-controls="password"', html)

        # Primary submit action and plain-language backend status.
        self.assertIn('type="submit"', html)
        self.assertIn("Sign in", html)
        self.assertIn("Local backend connected", html)

        # Stylesheet built from the design system.
        self.assertIn("/static/web/css/app.css", html)

    def test_login_page_never_prefills_the_password(self):
        response = self.client.get(reverse("web:login"))
        html = response.content.decode()
        password = _input_tag(html, "password")
        self.assertNotIn("value=", password)
        self.assertNotIn(PASSWORD, html)

    def test_valid_credentials_start_a_session_and_open_the_workspace(self):
        response = self.client.post(
            reverse("web:login"),
            {"username": "cashier", "password": PASSWORD},
        )

        self.assertRedirects(response, reverse("web:app"), fetch_redirect_response=False)
        self.assertIn("_auth_user_id", self.client.session)
        self.assertEqual(str(self.user.pk), self.client.session["_auth_user_id"])

        home = self.client.get(reverse("web:app"))
        self.assertEqual(home.status_code, 200)
        self.assertContains(home, "Mary Kila")

    def test_wrong_password_shows_one_generic_error(self):
        response = self.client.post(
            reverse("web:login"),
            {"username": "cashier", "password": "wrong-password"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, GENERIC_ERROR)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_unknown_username_is_indistinguishable_from_wrong_password(self):
        wrong_password = self.client.post(
            reverse("web:login"),
            {"username": "cashier", "password": "wrong-password"},
        )
        unknown_user = self.client.post(
            reverse("web:login"),
            {"username": "nobody-here", "password": "wrong-password"},
        )

        self.assertEqual(wrong_password.status_code, unknown_user.status_code)
        self.assertEqual(wrong_password.context["error"], unknown_user.context["error"])
        html = unknown_user.content.decode()
        self.assertIn(GENERIC_ERROR, html)
        for leak in ("does not exist", "not found", "no account", "unknown user"):
            self.assertNotIn(leak, html.lower())

    def test_inactive_user_cannot_sign_in(self):
        create_user(username="former", password=PASSWORD, is_active=False)

        response = self.client.post(
            reverse("web:login"),
            {"username": "former", "password": PASSWORD},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, GENERIC_ERROR)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_empty_credentials_are_rejected_with_a_plain_message(self):
        response = self.client.post(
            reverse("web:login"),
            {"username": "  ", "password": ""},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter your username and password.")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_failed_attempt_keeps_username_but_never_the_password(self):
        response = self.client.post(
            reverse("web:login"),
            {"username": "cashier", "password": "wrong-password"},
        )

        html = response.content.decode()
        self.assertIn('value="cashier"', html)
        self.assertNotIn("wrong-password", html)

    def test_error_is_announced_and_fields_are_marked_invalid(self):
        response = self.client.post(
            reverse("web:login"),
            {"username": "cashier", "password": "wrong-password"},
        )

        html = response.content.decode()
        error_box = re.search(r'<div\b[^>]*id="login-error"[^>]*>', html)
        self.assertIsNotNone(error_box, "login error region missing")
        self.assertIn('role="alert"', error_box.group(0))
        for name in ("username", "password"):
            tag = _input_tag(html, name)
            self.assertIn('aria-invalid="true"', tag)
            self.assertIn('aria-describedby="login-error"', tag)

    def test_successful_attempt_marks_fields_valid_and_has_no_error_region(self):
        response = self.client.get(reverse("web:login"))
        html = response.content.decode()
        self.assertNotIn('id="login-error"', html)
        for name in ("username", "password"):
            tag = _input_tag(html, name)
            self.assertIn('aria-invalid="false"', tag)

    def test_safe_next_redirect_is_honoured(self):
        response = self.client.post(
            f"{reverse('web:login')}?next=/app/",
            {"username": "cashier", "password": PASSWORD},
        )
        self.assertRedirects(response, "/app/", fetch_redirect_response=False)

    def test_unsafe_next_redirect_falls_back_to_the_workspace(self):
        for unsafe in ("https://evil.example/", "//evil.example/app/"):
            with self.subTest(next=unsafe):
                client = Client()
                response = client.post(
                    f"{reverse('web:login')}?next={unsafe}",
                    {"username": "cashier", "password": PASSWORD},
                )
                self.assertRedirects(response, reverse("web:app"), fetch_redirect_response=False)
                client.logout()

    def test_authenticated_user_is_redirected_from_login_to_workspace(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("web:login"))

        self.assertRedirects(response, reverse("web:app"), fetch_redirect_response=False)


class LoginSecurityTests(TestCase):
    def setUp(self):
        self.user = create_user(username="cashier", password=PASSWORD)

    def test_login_post_requires_a_csrf_token(self):
        strict = Client(enforce_csrf_checks=True)

        missing = strict.post(
            reverse("web:login"),
            {"username": "cashier", "password": PASSWORD},
        )
        self.assertEqual(missing.status_code, 403)

        page = strict.get(reverse("web:login"))
        token = _extract_csrf_token(page.content.decode())
        accepted = strict.post(
            reverse("web:login"),
            {"username": "cashier", "password": PASSWORD, "csrfmiddlewaretoken": token},
        )
        self.assertRedirects(accepted, reverse("web:app"), fetch_redirect_response=False)

    def test_workspace_requires_login(self):
        response = self.client.get(reverse("web:app"))

        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith(reverse("web:login")))

    def test_logout_is_post_only_and_clears_the_session(self):
        self.client.force_login(self.user)

        get_response = self.client.get(reverse("web:logout"))
        self.assertEqual(get_response.status_code, 405)
        self.assertIn("_auth_user_id", self.client.session)

        post_response = self.client.post(reverse("web:logout"))
        self.assertRedirects(post_response, reverse("web:login"), fetch_redirect_response=False)
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertEqual(self.client.get(reverse("web:app")).status_code, 302)

    def test_session_and_csrf_cookie_flags(self):
        self.assertTrue(settings.SESSION_COOKIE_HTTPONLY)
        self.assertEqual(settings.SESSION_COOKIE_SAMESITE, "Lax")
        self.assertEqual(settings.CSRF_COOKIE_SAMESITE, "Lax")


class DemoHintTests(TestCase):
    @override_settings(DEBUG=False)
    def test_demo_credentials_are_hidden_when_not_in_debug(self):
        response = self.client.get(reverse("web:login"))

        self.assertNotContains(response, MOCKUPS_PASSWORD)
        self.assertNotContains(response, "Demo account")

    @override_settings(DEBUG=True, DOKU_DEMO_HINT_ENABLED=True)
    def test_demo_credentials_are_shown_in_development(self):
        response = self.client.get(reverse("web:login"))

        self.assertContains(response, MOCKUPS_USERNAME)
        self.assertContains(response, MOCKUPS_PASSWORD)
        self.assertContains(response, "Demo account")

    @override_settings(DEBUG=True, DOKU_DEMO_HINT_ENABLED=False)
    def test_demo_hint_can_be_switched_off_explicitly(self):
        response = self.client.get(reverse("web:login"))

        self.assertNotContains(response, MOCKUPS_PASSWORD)
