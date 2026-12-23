"""
API Configuration

Configuration management for API client.
"""

from dataclasses import dataclass, field
from typing import Optional
import os


@dataclass
class ApiConfiguration:
    """
    API client configuration.

    Loads from environment variables with defaults.
    """
    base_url: str = field(default_factory=lambda: os.getenv("DESKTOP_API_URL", "http://localhost:8000/api/v1/"))
    timeout: int = 30
    max_retries: int = 3
    retry_backoff: float = 1.0
    verify_ssl: bool = True
    user_agent: str = "DokuDesktop/1.0"

    # Rate limiting
    rate_limit_requests: int = 100
    rate_limit_window: int = 60  # seconds

    # Cache
    enable_cache: bool = False
    cache_ttl: int = 300  # seconds

    @classmethod
    def from_env(cls) -> "ApiConfiguration":
        """Create configuration from environment variables."""
        return cls(
            base_url=os.getenv("DESKTOP_API_URL", cls.base_url),
            timeout=int(os.getenv("API_TIMEOUT", cls.timeout)),
            max_retries=int(os.getenv("API_MAX_RETRIES", cls.max_retries)),
            verify_ssl=os.getenv("API_VERIFY_SSL", "true").lower() == "true",
        )

    def validate(self) -> bool:
        """Validate configuration."""
        if not self.base_url:
            raise ValueError("base_url is required")
        if self.timeout <= 0:
            raise ValueError("timeout must be positive")
        return True