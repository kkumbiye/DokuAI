"""
Django Testing Settings

Test environment configuration with fast, isolated settings.
"""

from .base import *  # noqa: F403,F401

# =============================================================================
# TESTING OVERRIDES
# =============================================================================

DEBUG = False

# Use in-memory SQLite for fast tests
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}

# Disable migrations for faster tests
class DisableMigrations:
    def __contains__(self, item):
        return True

    def __getitem__(self, item):
        return None

MIGRATION_MODULES = DisableMigrations()

# Password hashing - use fast hasher for tests
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.MD5PasswordHasher",
]

# Email - use locmem backend
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

# Cache - use dummy cache
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.dummy.DummyCache",
    }
}

# Media - use temporary directory
import tempfile
MEDIA_ROOT = tempfile.mkdtemp()

# Static files - use temporary directory
STATIC_ROOT = tempfile.mkdtemp()

# Disable throttling in tests
REST_FRAMEWORK["DEFAULT_THROTTLE_CLASSES"] = []
REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"] = {}

# Celery - run tasks eagerly
CELERY_TASK_ALWAYS_EAGER = True
CELERY_TASK_EAGER_PROPAGATES = True

# Logging - minimal in tests
LOGGING["root"]["level"] = "WARNING"
LOGGING["loggers"]["django"]["level"] = "WARNING"
LOGGING["loggers"]["doku_backend"]["level"] = "WARNING"

# Disable CORS in tests
CORS_ALLOW_ALL_ORIGINS = True

# Disable CSRF in tests
CSRF_TRUSTED_ORIGINS = ["http://testserver"]

# Feature flags - enable all for testing
FEATURE_FLAGS = {k: True for k in FEATURE_FLAGS}

# =============================================================================
# TEST SPECIFIC SETTINGS
# =============================================================================

# Test runner
TEST_RUNNER = "django.test.runner.DiscoverRunner"

# Parallel testing
# TEST_PARALLEL = True  # Uncomment to enable parallel tests

# Coverage
# COVERAGE_MODULE_EXCLUDES = [
#     "tests$",
#     "settings$",
#     "urls$",
#     "locale$",
#     "migrations",
#     "fixtures",
#     "admin$",
#     "django_extensions",
# ]