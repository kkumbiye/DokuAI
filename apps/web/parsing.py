"""Input parsing helpers shared by the web forms.

Validation here is limited to input shape. Business rules and authoritative
validation stay in the backend services.
"""

from datetime import date
from decimal import Decimal, InvalidOperation

from django.utils.dateparse import parse_date


class InputError(Exception):
    """A user-correctable input problem with a plain-language message."""


def text(data, key, *, required=False, default="", label=None):
    value = (data.get(key) or "").strip()
    if required and not value:
        raise InputError(f"Enter {label or key.replace('_', ' ')}.")
    return value or default


def optional_date(data, key, label):
    raw = (data.get(key) or "").strip()
    if not raw:
        return None
    parsed = parse_date(raw)
    if parsed is None:
        raise InputError(f"Enter a valid date for {label}.")
    return parsed


def required_date(data, key, label):
    value = optional_date(data, key, label)
    if value is None:
        raise InputError(f"Enter {label}.")
    return value


def decimal_value(
    data,
    key,
    *,
    label=None,
    required=True,
    default=None,
    minimum=None,
    allow_zero=True,
):
    raw = (data.get(key) or "").strip()
    title = label or key.replace("_", " ")
    if not raw:
        if required:
            raise InputError(f"Enter {title}.")
        return default
    try:
        value = Decimal(raw)
    except (InvalidOperation, ValueError):
        raise InputError(f"Enter {title} as a number.") from None
    if minimum is not None and value < minimum:
        raise InputError(f"Enter a {title} that is at least {minimum}.")
    if not allow_zero and value == 0:
        raise InputError(f"Enter a {title} greater than zero.")
    return value


def integer_value(data, key, *, label=None, required=True, default=None, minimum=1):
    title = label or key.replace("_", " ")
    raw = (data.get(key) or "").strip()
    if not raw:
        if required:
            raise InputError(f"Enter {title}.")
        return default
    try:
        value = int(raw)
    except ValueError:
        raise InputError(f"Enter {title} as a whole number.") from None
    if minimum is not None and value < minimum:
        raise InputError(f"Enter a {title} of at least {minimum}.")
    return value


def today():
    return date.today()
