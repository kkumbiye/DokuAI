"""Base Django settings shared by every Doku environment.

Configuration is read from environment variables as defined in the
Developer Setup and Environment Configuration Guide. No secrets are ever
hard-coded for a deployable environment; development supplies a local-only
fallback that production refuses to use.
"""

import os
from datetime import timedelta
from pathlib import Path

from dotenv import load_dotenv

# apps/backend
BASE_DIR = Path(__file__).resolve().parent.parent.parent
REPO_ROOT = BASE_DIR.parent.parent

load_dotenv(REPO_ROOT / ".env")


def env(name: str, default: str | None = None) -> str | None:
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return value


def env_bool(name: str, default: bool = False) -> bool:
    value = env(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def env_int(name: str, default: int) -> int:
    value = env(name)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


DOKU_ENVIRONMENT = env("DOKU_ENVIRONMENT", "development")
DEBUG = env_bool("DJANGO_DEBUG", DOKU_ENVIRONMENT == "development")

SECRET_KEY = env("DJANGO_SECRET_KEY") or "dev-only-insecure-key-do-not-use-in-production"

ALLOWED_HOSTS = [h for h in (env("DOKU_ALLOWED_HOSTS") or "127.0.0.1,localhost").split(",") if h]

# ---------------------------------------------------------------------------
# Applications
# ---------------------------------------------------------------------------

DJANGO_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

THIRD_PARTY_APPS = [
    "rest_framework",
    "rest_framework_simplejwt",
    "rest_framework_simplejwt.token_blacklist",
    "drf_spectacular",
]

PLATFORM_APPS = [
    "doku_platform.database",
    "doku_platform.events",
    "doku_platform.security",
]

BUSINESS_APPS = [
    "modules.identity",
    "modules.organisation",
    "modules.authority",
    "modules.customers",
    "modules.products",
    "modules.services_catalogue",
    "modules.suppliers",
    "modules.inventory",
    "modules.sales",
    "modules.payments",
    "modules.orders",
    "modules.printing",
    "modules.procurement",
    "modules.finance",
    "modules.administration",
    "modules.notifications",
    "modules.documents",
    "modules.reporting",
    "modules.audit",
    "modules.configuration",
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + PLATFORM_APPS + BUSINESS_APPS

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "doku_platform.monitoring.middleware.RequestContextMiddleware",
    "doku_platform.business_context.middleware.BusinessContextMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ]
        },
    }
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

# ---------------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------------

DATABASE_ENGINE = (env("DOKU_DATABASE_ENGINE", "sqlite") or "sqlite").lower()
DATABASE_PATH = env("DOKU_DATABASE_PATH") or str(REPO_ROOT / ".data" / "doku.sqlite3")

if DATABASE_ENGINE in {"postgresql", "postgres"}:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": env("DOKU_DATABASE_NAME", "doku"),
            "USER": env("DOKU_DATABASE_USER", "doku"),
            "PASSWORD": env("DOKU_DATABASE_PASSWORD", ""),
            "HOST": env("DOKU_DATABASE_HOST", "127.0.0.1"),
            "PORT": env("DOKU_DATABASE_PORT", "5432"),
            "CONN_MAX_AGE": env_int("DOKU_DATABASE_CONN_MAX_AGE", 60),
        }
    }
else:
    Path(DATABASE_PATH).parent.mkdir(parents=True, exist_ok=True)
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": DATABASE_PATH,
            "OPTIONS": {"timeout": env_int("DOKU_SQLITE_TIMEOUT", 20)},
        }
    }

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ---------------------------------------------------------------------------
# Authentication and API
# ---------------------------------------------------------------------------

AUTH_USER_MODEL = "identity.User"

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    "DEFAULT_RENDERER_CLASSES": [
        "doku_platform.api.renderers.DokuJSONRenderer",
    ],
    "DEFAULT_PAGINATION_CLASS": "doku_platform.api.pagination.StandardPagination",
    "PAGE_SIZE": env_int("DOKU_DEFAULT_PAGE_SIZE", 20),
    "EXCEPTION_HANDLER": "doku_platform.api.exceptions.doku_exception_handler",
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_THROTTLE_CLASSES": [],
    "UNAUTHENTICATED_USER": "django.contrib.auth.models.AnonymousUser",
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=env_int("DOKU_ACCESS_TOKEN_MINUTES", 15)),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=env_int("DOKU_REFRESH_TOKEN_DAYS", 7)),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
    "UPDATE_LAST_LOGIN": True,
    "ALGORITHM": "HS256",
    "SIGNING_KEY": SECRET_KEY,
    "AUTH_HEADER_TYPES": ("Bearer",),
    "USER_ID_FIELD": "id",
    "USER_ID_CLAIM": "user_id",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "Doku API",
    "DESCRIPTION": "Doku Version 1 business operating environment API.",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "COMPONENT_SPLIT_REQUEST": True,
    "SCHEMA_PATH_PREFIX": "/api/v1",
}

# ---------------------------------------------------------------------------
# Localisation, time and static files
# ---------------------------------------------------------------------------

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

STORAGE_ROOT = Path(env("DOKU_STORAGE_ROOT") or (REPO_ROOT / "storage"))
STORAGE_ROOT.mkdir(parents=True, exist_ok=True)
MEDIA_ROOT = STORAGE_ROOT
MEDIA_URL = "media/"

# ---------------------------------------------------------------------------
# Doku platform configuration
# ---------------------------------------------------------------------------

DOKU_API_PREFIX = "api/v1"
DOKU_DEFAULT_CURRENCY = env("DOKU_DEFAULT_CURRENCY", "PGK")
DOKU_DEFAULT_COUNTRY = env("DOKU_DEFAULT_COUNTRY", "PG")
DOKU_BUSINESS_HEADER = "HTTP_X_DOKU_BUSINESS_ID"
DOKU_BRANCH_HEADER = "HTTP_X_DOKU_BRANCH_ID"
DOKU_IDEMPOTENCY_HEADER = "HTTP_IDEMPOTENCY_KEY"
DOKU_REQUIRE_BUSINESS_CONTEXT = True
DOKU_MAX_UPLOAD_BYTES = env_int("DOKU_MAX_UPLOAD_BYTES", 25 * 1024 * 1024)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "doku": {
            "format": "%(asctime)s %(levelname)s %(name)s %(message)s",
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "doku",
        }
    },
    "root": {
        "handlers": ["console"],
        "level": env("DOKU_LOG_LEVEL", "INFO"),
    },
    "loggers": {
        "django.request": {"level": "WARNING", "propagate": True},
        "doku": {"handlers": ["console"], "level": env("DOKU_LOG_LEVEL", "INFO"), "propagate": False},
    },
}
