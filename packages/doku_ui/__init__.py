"""Doku desktop UI package.

The package is split into three independent layers:

``doku_ui.tokens``
    Pure-Python design tokens (no Kivy imports).
``doku_ui.theme``
    Applies the tokens to a KivyMD 2.0 ``MDApp``.
``doku_ui.components``
    Reusable KivyMD widgets built from the tokens.

Modules are intentionally **not** imported eagerly so tools can read tokens
without creating a Kivy window.
"""

from __future__ import annotations

__all__ = ["tokens", "theme", "components", "__version__"]

__version__ = "0.1.0"
