"""Development-only entry point for Kivy Reloader.

Run from the repository root with ``python apps/desktop/dev_reload.py``.
The normal ``python -m desktop`` launcher remains unchanged.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]
os.chdir(_REPO_ROOT)

for _path in (_REPO_ROOT / "apps", _REPO_ROOT / "packages"):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))

from kivy_reloader.app import App as ReloaderApp

from desktop.app import DokuApp


class ReloadableDokuApp(ReloaderApp, DokuApp):
    """Run Doku's existing KivyMD app under Kivy Reloader on desktop."""
    
    def _run_prepare(self) -> None:
        # Preserve the KivyMD theme bindings while using the reloader lifecycle.
        self.theme_cls.bind(
            theme_style=self.theme_cls.update_theme_colors,
            primary_palette=self.theme_cls.set_colors,
        )
        self.theme_cls.set_colors()
        super()._run_prepare()


def main() -> None:
    ReloadableDokuApp().run()


if __name__ == "__main__":
    main()
