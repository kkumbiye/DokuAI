"""Test settings: isolated, fast, and never pointed at business data."""

from .base import *  # noqa: F401,F403

DEBUG = False

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}

PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]

STORAGE_ROOT = None  # tests override with tmp_path

LOGGING["root"]["level"] = "CRITICAL"  # noqa: F405
