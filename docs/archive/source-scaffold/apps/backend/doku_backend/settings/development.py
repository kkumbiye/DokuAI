"""
Django Development Settings

Local development configuration with debug enabled.
"""

from .base import *  # noqa: F403,F401

# =============================================================================
# DEVELOPMENT OVERRIDES
# =============================================================================

DEBUG = True

# Allow all hosts in development
ALLOWED_HOSTS = ["*"]

# Disable password validators for easier development
AUTH_PASSWORD_VALIDATORS = []

# Email to console
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Disable cache
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.dummy.DummyCache",
    }
}

# CORS - allow all in development
CORS_ALLOW_ALL_ORIGINS = True

# CSRF - allow all in development
CSRF_TRUSTED_ORIGINS = ["http://localhost:8000", "http://127.0.0.1:8000", "http://localhost:3000"]

# Logging - more verbose in development
LOGGING["root"]["level"] = "DEBUG"
LOGGING["loggers"]["django"]["level"] = "DEBUG"
LOGGING["loggers"]["doku_backend"]["level"] = "DEBUG"

# Django Debug Toolbar
INSTALLED_APPS += ["debug_toolbar"]
MIDDLEWARE = ["debug_toolbar.middleware.DebugToolbarMiddleware"] + MIDDLEWARE
INTERNAL_IPS = ["127.0.0.1", "localhost"]

# Silk profiler (optional)
# INSTALLED_APPS += ["silk"]
# MIDDLEWARE += ["silk.middleware.SilkyMiddleware"]

# Disable HTTPS requirements
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# Allow insecure for development
SECURE_HSTS_SECONDS = 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False

# Django Extensions for development tools
INSTALLED_APPS += ["django_extensions"]

# SHELL_PLUS for better shell
SHELL_PLUS = "ipython"
SHELL_PLUS_PRINT_SQL = True
SHELL_PLUS_IMPORTS = [
    "from django.db import models",
    "from decimal import Decimal",
    "from datetime import datetime, date, timedelta",
]

# =============================================================================
# DEVELOPMENT DATABASE (SQLite by default)
# =============================================================================

# Already configured in base.py with DATABASE_ENGINE=sqlite

# =============================================================================
# DEVELOPMENT ONLY SETTINGS
# =============================================================================

# Allow self-signed certificates for local testing
import ssl
ssl._create_default_https_context = ssl._create_unverified_context