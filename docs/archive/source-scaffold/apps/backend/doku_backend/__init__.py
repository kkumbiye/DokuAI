"""
Doku Backend

Django application for the Doku platform.
"""

__version__ = "1.0.0-dev"
__author__ = "DokuAI"

# Import shared components
from . import settings  # noqa: F401

default_app_config = "doku_backend.apps.DokuBackendConfig"