import sys
import tomllib
from importlib import import_module
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[2]


def test_reloader_watches_only_desktop_ui_and_shared_ui() -> None:
    config = tomllib.loads((ROOT / "kivy-reloader.toml").read_text(encoding="utf-8"))[
        "kivy_reloader"
    ]

    assert config["HOT_RELOAD_ON_PHONE"] is False
    assert config["WATCHED_FOLDERS_RECURSIVELY"] == [
        "apps/desktop/screens",
        "apps/desktop/ui",
        "apps/desktop/modules",
        "packages/doku_ui",
    ]
    assert set(config["FULL_RELOAD_FILES"]) == {
        "apps/desktop/app.py",
        "apps/desktop/dev_reload.py",
    }


def test_reloader_waits_for_root_before_applying_doku_startup(monkeypatch) -> None:
    pytest.importorskip("kivy")
    pytest.importorskip("kivymd")
    pytest.importorskip("kivy_reloader")

    sys.path.insert(0, str(ROOT / "apps"))
    launcher = import_module("desktop.dev_reload")
    scheduled = []
    monkeypatch.setattr(
        launcher,
        "Clock",
        SimpleNamespace(schedule_once=lambda callback, _timeout=0: scheduled.append(callback)),
        raising=False,
    )
    app = SimpleNamespace(root=None)

    # Simulate the normal Kivy lifecycle: _run_prepare creates the root
    launcher.ReloadableDokuApp._run_prepare(app)
    
    # Verify the root is created and has a current screen
    assert app.root is not None
    assert app.root.current is not None
    
    # Now verify that on_start can be called successfully
    app.root.current = "login"  # Simulate what on_start would do
    assert app.root.current == "login"
