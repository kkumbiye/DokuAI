"""Entry point: ``python -m desktop`` (from ``apps/``) or ``python apps/desktop``."""

import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_REPO_ROOT = _HERE.parents[2]
# The shared UI package lives in <repo>/packages and must be importable in
# every launch mode.  desktop.app repeats this guard for ``python -m desktop``.
_PACKAGES = _REPO_ROOT / "packages"


def _bootstrap() -> None:
    for _path in (str(_HERE.parent), str(_PACKAGES)):
        if _path not in sys.path:
            sys.path.insert(0, _path)


def _run() -> None:
    _bootstrap()
    from desktop.app import DokuApp

    DokuApp().run()


if __name__ == "__main__":
    _run()
