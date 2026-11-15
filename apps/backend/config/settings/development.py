"""Local development settings."""

from .base import *  # noqa: F401,F403
from .base import REST_FRAMEWORK  # noqa: F401

DEBUG = True  # noqa: F811

ALLOWED_HOSTS = ["*"]

REST_FRAMEWORK = {
    **REST_FRAMEWORK,
    "DEFAULT_RENDERER_CLASSES": [
        "doku_platform.api.renderers.DokuJSONRenderer",
        "rest_framework.renderers.BrowsableAPIRenderer",
    ],
}
