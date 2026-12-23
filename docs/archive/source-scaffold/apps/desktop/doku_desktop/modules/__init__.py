"""
Modules Package

Feature modules for the desktop application.
Each module contains screens, components, services, and state for a specific business domain.
"""

# Module registry for dynamic loading
MODULES = [
    "dashboard",
    "pos",
    "customers",
    "products",
    "inventory",
    "suppliers",
    "orders",
    "printing",
    "procurement",
    "finance",
    "reports",
    "administration",
]

__all__ = ["MODULES"]