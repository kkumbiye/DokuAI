"""
Django Settings Package

Environment-specific settings for the Doku backend.
"""

from .base import *  # noqa: F403,F401

# Determine environment and load appropriate settings
import os

ENV = os.getenv("DJANGO_ENV", "development")

if ENV == "production":
    from .production import *  # noqa: F403,F401
elif ENV == "testing":
    from .testing import *  # noqa: F403,F401
else:
    from .development import *  # noqa: F403,F401