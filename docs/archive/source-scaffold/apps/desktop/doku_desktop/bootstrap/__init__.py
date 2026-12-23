"""
Bootstrap Package

Handles application startup, shutdown, and health checks.
"""

from .startup import startup
from .shutdown import shutdown
from .health_check import health_check

__all__ = ["startup", "shutdown", "health_check"]