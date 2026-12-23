#!/usr/bin/env python3
"""
Doku Desktop Application Entry Point

This is the main entry point for the Doku desktop application.
It initializes the KivyMD application and starts the main event loop.
"""

import os
import sys
from pathlib import Path

# Add the desktop package to the path
DESKTOP_ROOT = Path(__file__).parent
sys.path.insert(0, str(DESKTOP_ROOT))

# Load environment variables early
from dotenv import load_dotenv

ENV_FILE = DESKTOP_ROOT.parent.parent / ".env"
if ENV_FILE.exists():
    load_dotenv(ENV_FILE)

# Configure Kivy logging before importing kivy
os.environ.setdefault("KIVY_NO_ARGS", "1")
os.environ.setdefault("KIVY_NO_CONFIG", "1")

# Now import Kivy and application
from kivy import Logger
from kivy.config import Config

# Basic Kivy configuration
Config.set("graphics", "width", "1280")
Config.set("graphics", "height", "800")
Config.set("graphics", "minimum_width", "1024")
Config.set("graphics", "minimum_height", "768")
Config.set("graphics", "resizable", "1")
Config.set("graphics", "multisamples", "0")
Config.set("kivy", "log_level", os.getenv("DESKTOP_LOG_LEVEL", "INFO"))
Config.set("kivy", "log_dir", str(DESKTOP_ROOT.parent.parent / "logs"))
Config.set("kivy", "log_name", "doku_desktop_%Y-%m-%d_%_.log")

# Ensure log directory exists
log_dir = DESKTOP_ROOT.parent.parent / "logs"
log_dir.mkdir(exist_ok=True)

from doku_desktop.bootstrap.startup import startup
from doku_desktop.application.app import DokuApp


def main() -> int:
    """Main entry point."""
    Logger.info("DokuDesktop: Starting Doku Desktop Application")

    try:
        # Run startup checks and initialization
        startup()

        # Create and run the application
        app = DokuApp()
        app.run()

        Logger.info("DokuDesktop: Application exited normally")
        return 0

    except Exception as e:
        Logger.exception(f"DokuDesktop: Fatal error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())