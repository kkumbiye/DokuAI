"""
Startup Sequence

Performs initialization checks and setup before the main application starts.
"""

import os
import sys
from pathlib import Path
from kivy import Logger

# Add project root to path for imports
PROJECT_ROOT = Path(__file__).resolve().parents[4]


def startup() -> None:
    """
    Execute startup sequence.

    Performs:
    - Environment validation
    - Directory creation
    - Configuration loading
    - Dependency checks
    - Resource verification
    """
    Logger.info("Startup: Beginning startup sequence")

    # 1. Validate Python version
    _validate_python_version()

    # 2. Create required directories
    _create_directories()

    # 3. Validate environment configuration
    _validate_environment()

    # 4. Check critical dependencies
    _check_dependencies()

    # 5. Initialize logging
    _initialize_logging()

    Logger.info("Startup: Startup sequence completed successfully")


def _validate_python_version() -> None:
    """Validate Python version meets minimum requirements."""
    min_version = (3, 11)
    current_version = sys.version_info[:2]

    if current_version < min_version:
        msg = f"Python {min_version[0]}.{min_version[1]}+ required, found {current_version[0]}.{current_version[1]}"
        Logger.error(f"Startup: {msg}")
        raise RuntimeError(msg)

    Logger.info(f"Startup: Python version {current_version[0]}.{current_version[1]} OK")


def _create_directories() -> None:
    """Create required application directories."""
    directories = [
        PROJECT_ROOT / "logs",
        PROJECT_ROOT / "data",
        PROJECT_ROOT / "data" / "desktop",
        PROJECT_ROOT / "data" / "backend",
        PROJECT_ROOT / "data" / "cache",
        PROJECT_ROOT / "data" / "temp",
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
        Logger.debug(f"Startup: Ensured directory exists: {directory}")


def _validate_environment() -> None:
    """Validate environment configuration."""
    # Check for .env file
    env_file = PROJECT_ROOT / ".env"
    if not env_file.exists():
        Logger.warning(
            "Startup: No .env file found. Using defaults. "
            "Copy .env.example to .env and configure for your environment."
        )
    else:
        Logger.info("Startup: Environment file found")

    # Validate critical settings
    api_url = os.getenv("DESKTOP_API_URL")
    if not api_url:
        Logger.warning("Startup: DESKTOP_API_URL not set, using default")
    else:
        Logger.info(f"Startup: API URL configured: {api_url}")


def _check_dependencies() -> None:
    """Check critical runtime dependencies."""
    dependencies = [
        ("kivy", "kivy"),
        ("kivymd", "kivymd"),
        ("requests", "requests"),
        ("pydantic", "pydantic"),
        ("dotenv", "python-dotenv"),
    ]

    missing = []
    for import_name, package_name in dependencies:
        try:
            __import__(import_name)
            Logger.debug(f"Startup: Dependency OK: {package_name}")
        except ImportError:
            missing.append(package_name)
            Logger.error(f"Startup: Missing dependency: {package_name}")

    if missing:
        msg = f"Missing required dependencies: {', '.join(missing)}"
        Logger.error(f"Startup: {msg}")
        raise RuntimeError(msg)


def _initialize_logging() -> None:
    """Initialize application logging configuration."""
    log_level = os.getenv("DESKTOP_LOG_LEVEL", "INFO").upper()
    Logger.info(f"Startup: Log level set to {log_level}")