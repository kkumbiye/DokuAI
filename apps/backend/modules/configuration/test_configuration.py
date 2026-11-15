"""Configuration service tests."""

import pytest

from modules.configuration import services
from modules.identity.models import User
from modules.organisation.models import Business

pytestmark = pytest.mark.django_db


@pytest.fixture
def business():
    return Business.objects.create(name="Doku Stationery")


@pytest.fixture
def user():
    return User.objects.create_user(
        username="clerk", email="clerk@example.com", password="secret-pass-123"
    )


def test_ensure_default_settings_seeds_once(business):
    created = services.ensure_default_settings(business)

    assert "pos.default_payment_method" in created
    assert services.get_setting(business, "pos.default_payment_method") == "Cash"
    assert services.get_setting(business, "accessibility.reduced_motion") is False
    assert services.get_setting(business, "missing.key", "fallback") == "fallback"

    assert services.ensure_default_settings(business) == {}


def test_set_setting_roundtrip_keeps_existing_value(business, user):
    services.ensure_default_settings(business)

    services.set_setting(business, "pos.default_payment_method", "EFTPOS", actor=user)

    assert services.get_setting(business, "pos.default_payment_method") == "EFTPOS"
    services.ensure_default_settings(business)
    assert services.get_setting(business, "pos.default_payment_method") == "EFTPOS"


def test_set_settings_returns_written_group(business, user):
    written = services.set_settings(
        business,
        {"printing.default_paper_size": "A3", "printing.duplex": True},
        actor=user,
    )

    assert written == {"printing.default_paper_size": "A3", "printing.duplex": True}
    assert services.get_settings(business, prefixes=("printing.",)) == written


def test_preferences_roundtrip(user):
    services.set_preference(user, "ui.theme", "dark")
    services.set_preferences(user, {"ui.contrast": "high"})

    preferences = services.get_preferences(user)

    assert preferences["ui.theme"] == "dark"
    assert preferences["ui.contrast"] == "high"
