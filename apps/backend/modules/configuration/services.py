"""Configuration services: business settings and per-user preferences."""

import json

from django.db import transaction

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from modules.configuration import selectors
from modules.configuration.models import BusinessSetting, UserPreference

#: Settings every business starts with. Idempotent to seed.
DEFAULT_SETTINGS: dict[str, object] = {
    "business.country_code": "PG",
    "business.default_currency": "PGK",
    "pos.receipt_footer": "Thank you for your business.",
    "pos.default_payment_method": "Cash",
    "printing.default_paper_size": "A4",
    "regional.date_format": "DD/MM/YYYY",
    "regional.money_format": "PGK 1,234.56",
    "accessibility.text_scale": "standard",
    "accessibility.reduced_motion": False,
}


def _business_id(business):
    return getattr(business, "id", business)


def _normalise_key(key: str) -> str:
    key = (key or "").strip()
    if not key:
        raise DokuAPIError(
            "A setting key is required.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        )
    if len(key) > 100:
        raise DokuAPIError(
            "The setting key is too long.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"max_length": 100},
        )
    return key


def _validate_value(value):
    try:
        json.dumps(value)
    except (TypeError, ValueError) as exc:
        raise DokuAPIError(
            "The setting value must be JSON serialisable.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
        ) from exc
    return value


def get_setting(business, key, default=None):
    row = selectors.setting_for_key(_business_id(business), key)
    return default if row is None else row.setting_value


def get_settings(business, prefixes=None) -> dict:
    return {
        row.setting_key: row.setting_value
        for row in selectors.settings_for_business(_business_id(business), prefixes)
    }


@transaction.atomic
def set_setting(business, key, value, actor=None) -> BusinessSetting:
    key = _normalise_key(key)
    _validate_value(value)
    row, _ = BusinessSetting.objects.update_or_create(
        business_id=_business_id(business),
        setting_key=key,
        defaults={"setting_value": value},
    )
    return row


@transaction.atomic
def set_settings(business, values: dict, actor=None) -> dict:
    written = {}
    for key, value in values.items():
        row = set_setting(business, key, value, actor=actor)
        written[row.setting_key] = row.setting_value
    return written


def get_preferences(user) -> dict:
    return {
        row.preference_key: row.preference_value
        for row in selectors.preferences_for_user(user)
    }


@transaction.atomic
def set_preference(user, key, value) -> UserPreference:
    key = _normalise_key(key)
    _validate_value(value)
    row, _ = UserPreference.objects.update_or_create(
        user_id=getattr(user, "id", user),
        preference_key=key,
        defaults={"preference_value": value},
    )
    return row


@transaction.atomic
def set_preferences(user, values: dict) -> dict:
    written = {}
    for key, value in values.items():
        row = set_preference(user, key, value)
        written[row.preference_key] = row.preference_value
    return written


@transaction.atomic
def ensure_default_settings(business) -> dict:
    """Seed the V1 defaults once per business. Existing values are kept."""
    business_id = _business_id(business)
    created = {}
    for key, value in DEFAULT_SETTINGS.items():
        _, was_created = BusinessSetting.objects.get_or_create(
            business_id=business_id,
            setting_key=key,
            defaults={"setting_value": value},
        )
        if was_created:
            created[key] = value
    return created
