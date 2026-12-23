"""Apply the Doku design tokens to a KivyMD 2.0 application.

KivyMD 2.0 is built on Material 3 dynamic colour.  The theme manager still
exposes a ``primary_palette`` seed, but the generated scheme is derived through
HCT tonal mapping, which means the on-screen colours are not the exact brand
values used by custom components.  :func:`apply_theme` therefore does three
things:

1. seeds KivyMD with the Doku primary colour and forces the light theme;
2. overwrites the derived scheme with the exact Doku token colours so stock
   KivyMD widgets (text fields, buttons, snackbars) match custom components;
3. registers an optional brand font (if present in an asset folder) and installs
   the Doku type ramp into ``theme_cls.font_styles``.

Usage
-----
Call :func:`apply_theme` at the **start of** ``MDApp.build`` and before creating
any widgets::

    from kivymd.app import MDApp
    from doku_ui.theme import apply_theme

    class DokuApp(MDApp):
        def build(self):
            apply_theme(self)
            return build_shell()

If no application is available the function logs a warning and returns a
snapshot instead of raising.  This keeps imports, CLI tools and unit tests
usable without a running window.
"""

from __future__ import annotations

import os
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import Any

from kivy import Logger
from kivy.core.text import LabelBase

from . import tokens

__all__ = [
    "DokuTheme",
    "apply_theme",
    "register_fonts",
    "status_color",
    "status_background",
    "status_style",
    "priority_color",
    "UI_FONT_NAME",
    "MONO_FONT_NAME",
]


class _DokuTheme:
    """Static accessor for Doku design tokens in KV rules.

    This class provides read-only access to the token values defined in
    :mod:`doku_ui.tokens` so they can be used in KV ``#:import`` directives.
    It does not hold any state and should not be instantiated.
    """

    @classmethod
    def __getattr__(cls, name: str) -> str:
        if hasattr(tokens.COLORS, name):
            return getattr(tokens.COLORS, name)
        raise AttributeError(f"module 'doku_ui.theme' has no attribute '{name}'")


DokuTheme = _DokuTheme()

#: Resolved UI font family (``"Roboto"`` until a brand font is installed).
UI_FONT_NAME: str = "Roboto"

#: Resolved monospace family used for tabular money figures.
MONO_FONT_NAME: str = "DokuMono"

#: Font families are tried in order.  Drop the matching files into
#: ``assets/fonts`` (or ``packages/doku_ui/fonts``) to activate them.
_FONT_FAMILIES: tuple[tuple[str, str], ...] = (
    ("Manrope", "Manrope"),
    ("IBMPlexSans", "IBMPlexSans"),
    ("SourceSans3", "SourceSans3"),
    ("PublicSans", "PublicSans"),
    ("DokuSans", "DokuSans"),
)

_MONO_FAMILIES: tuple[tuple[str, str], ...] = (
    ("DokuMono", "DokuMono"),
    ("IBMPlexMono", "IBMPlexMono"),
    ("JetBrainsMono", "JetBrainsMono"),
    ("RobotoMono", "RobotoMono"),
)

_VARIANT_SUFFIXES: Mapping[str, str] = {
    "regular": "regular",
    "book": "regular",
    "normal": "regular",
    "bold": "bold",
    "semibold": "bold",
    "semi-bold": "bold",
    "demibold": "bold",
    "medium": "bold",
    "italic": "italic",
    "oblique": "italic",
    "bolditalic": "bolditalic",
    "bold-italic": "bolditalic",
}

_REGISTERED: dict[str, dict[str, Any]] = {}


def _font_search_dirs(font_dirs: Iterable[str | os.PathLike[str]] | None = None) -> list[Path]:
    """Return the ordered list of directories searched for brand fonts."""

    dirs: list[Path] = []
    if font_dirs:
        dirs.extend(Path(p) for p in font_dirs)

    env = os.environ.get("DOKU_FONT_DIR", "")
    if env:
        dirs.extend(Path(p) for p in env.split(os.pathsep) if p.strip())

    module_dir = Path(__file__).resolve().parent
    repo_root = module_dir.parents[1]
    dirs.extend(
        [
            module_dir / "fonts",
            repo_root / "assets" / "fonts",
            repo_root / "packages" / "doku_ui" / "fonts",
            repo_root / "apps" / "desktop" / "assets" / "fonts",
        ]
    )

    seen: set[Path] = set()
    ordered: list[Path] = []
    for directory in dirs:
        try:
            resolved = directory.resolve()
        except OSError:  # pragma: no cover - unusual filesystem failure
            resolved = directory
        if resolved not in seen and resolved.is_dir():
            seen.add(resolved)
            ordered.append(resolved)
    return ordered


def _scan_family(family_stem: str, dirs: Sequence[Path]) -> dict[str, str] | None:
    """Find font files for ``family_stem`` and return a variant map.

    The returned mapping contains absolute paths keyed by ``regular``,
    ``bold``, ``italic`` and ``bolditalic``.  ``None`` means no regular face
    was found, so the family cannot be registered.
    """

    wanted = family_stem.replace(" ", "").lower()
    variants: dict[str, str] = {}

    for directory in dirs:
        try:
            entries = list(directory.iterdir())
        except OSError:  # pragma: no cover
            continue
        for entry in entries:
            if entry.suffix.lower() not in {".ttf", ".otf"}:
                continue
            stem = entry.stem.replace(" ", "").lower()
            if not stem.startswith(wanted):
                continue
            remainder = stem[len(wanted) :].lstrip("-_")
            key = _VARIANT_SUFFIXES.get(remainder)
            if key and key not in variants:
                variants[key] = str(entry)

    if "regular" not in variants:
        return None
    variants.setdefault("italic", variants["regular"])
    variants.setdefault("bold", variants["regular"])
    variants.setdefault("bolditalic", variants["bold"])
    return variants


def _register_family(name: str, variants: Mapping[str, str]) -> bool:
    try:
        LabelBase.register(
            name=name,
            fn_regular=variants["regular"],
            fn_italic=variants["italic"],
            fn_bold=variants["bold"],
            fn_bolditalic=variants["bolditalic"],
        )
        return True
    except (OSError, ValueError) as exc:  # pragma: no cover
        Logger.warning(f"Doku theme: could not register font '{name}': {exc}")
        return False


def _register_bundled_mono() -> None:
    """Register the Roboto Mono face shipped with Kivy for money columns."""

    global MONO_FONT_NAME

    try:
        import kivy

        path = Path(kivy.__file__).resolve().parent / "data" / "fonts" / "RobotoMono-Regular.ttf"
        if path.is_file():
            LabelBase.register(name="DokuMono", fn_regular=str(path))
            MONO_FONT_NAME = "DokuMono"
    except Exception as exc:  # pragma: no cover - bundled asset always exists
        Logger.warning(f"Doku theme: monospace font unavailable: {exc}")


def register_fonts(
    font_dirs: Iterable[str | os.PathLike[str]] | None = None,
) -> dict[str, Any]:
    """Register Doku brand fonts if their files are present.

    Fonts are optional.  When no brand files exist the function falls back to
    KivyMD's bundled Roboto and the bundled Roboto Mono, so the UI still renders
    consistently on a clean checkout.

    :param font_dirs: Extra directories to search before the default asset
        folders.  ``DOKU_FONT_DIR`` (path-separator separated) is also read.
    :returns: A dictionary with ``ui``, ``mono``, ``dirs`` and ``custom`` keys.
    """

    global UI_FONT_NAME, MONO_FONT_NAME

    cache_key = tuple(str(p) for p in (font_dirs or ()))
    if cache_key in _REGISTERED:
        return _REGISTERED[cache_key]

    dirs = _font_search_dirs(font_dirs)
    ui_name = "Roboto"
    custom = False

    for family, stem in _FONT_FAMILIES:
        variants = _scan_family(stem, dirs)
        if variants and _register_family(family, variants):
            ui_name = family
            custom = True
            break

    mono_name = "DokuMono"
    for family, stem in _MONO_FAMILIES:
        variants = _scan_family(stem, dirs)
        if variants and _register_family(family, variants):
            mono_name = family
            break
    else:
        _register_bundled_mono()
        mono_name = MONO_FONT_NAME

    UI_FONT_NAME = ui_name
    MONO_FONT_NAME = mono_name

    result = {
        "ui": ui_name,
        "mono": mono_name,
        "dirs": [str(d) for d in dirs],
        "custom": custom,
    }
    _REGISTERED[cache_key] = result
    return result


# ---------------------------------------------------------------------------
# Theme colours
# ---------------------------------------------------------------------------


def _theme_override_map() -> dict[str, Any]:
    """Return the exact KivyMD colour attributes for the Doku palette."""

    c = tokens.COLORS
    return {
        # Base and surfaces ------------------------------------------------
        "backgroundColor": c.background,
        "surfaceColor": c.surface_0,
        "surfaceDimColor": c.surface_3,
        "surfaceBrightColor": c.surface_0,
        "surfaceContainerLowestColor": c.surface_0,
        "surfaceContainerLowColor": c.surface_0,
        "surfaceContainerColor": c.surface_1,
        "surfaceContainerHighColor": c.surface_2,
        "surfaceContainerHighestColor": c.surface_3,
        "surfaceVariantColor": c.surface_2,
        "surfaceTintColor": c.primary,
        "onSurfaceColor": c.on_surface,
        "onSurfaceVariantColor": c.on_surface_muted,
        # Lines and inverse ------------------------------------------------
        "outlineColor": c.outline_strong,
        "outlineVariantColor": c.outline,
        "dividerColor": c.divider,
        "inverseSurfaceColor": c.surface_inverse,
        "inverseOnSurfaceColor": c.on_surface_inverse,
        "inversePrimaryColor": c.primary_container,
        "scrimColor": c.scrim,
        "shadowColor": "#0F172A33",
        # Primary ----------------------------------------------------------
        "primaryColor": c.primary,
        "primaryDimColor": c.primary_pressed,
        "onPrimaryColor": c.on_primary,
        "primaryContainerColor": c.primary_container,
        "onPrimaryContainerColor": c.on_primary_container,
        # Secondary --------------------------------------------------------
        "secondaryColor": c.secondary,
        "secondaryDimColor": c.secondary_hover,
        "onSecondaryColor": c.on_secondary,
        "secondaryContainerColor": c.secondary_container,
        "onSecondaryContainerColor": c.on_secondary_container,
        # Tertiary (used sparingly by stock components) --------------------
        "tertiaryColor": c.data_teal,
        "onTertiaryColor": "#FFFFFF",
        "tertiaryContainerColor": "#CCFBF1",
        "onTertiaryContainerColor": "#134E4A",
        # Error ------------------------------------------------------------
        "errorColor": c.danger,
        "errorDimColor": c.danger_pressed,
        "onErrorColor": c.on_danger,
        "errorContainerColor": c.danger_container,
        "onErrorContainerColor": c.on_danger_container,
        # Text states ------------------------------------------------------
        "disabledTextColor": c.disabled_text,
        "rippleColor": c.primary,
    }


def _apply_colour_overrides(theme_cls: Any) -> None:
    for attr, value in _theme_override_map().items():
        try:
            setattr(theme_cls, attr, value)
        except (AttributeError, ValueError, TypeError) as exc:
            # A future KivyMD release may rename a scheme attribute.  Missing a
            # single override must not take the whole application down.
            Logger.debug(f"Doku theme: skipped colour override {attr}: {exc}")


def _font_entry(font_name: str, token: tokens.TypeToken, *, size: int | None = None) -> dict[str, Any]:
    return {
        "font-name": font_name,
        "font-size": size if size is not None else token.size,
        "line-height": token.line_height,
    }


def _build_font_styles(existing: Mapping[str, Any], font_name: str) -> dict[str, Any]:
    """Build a KivyMD 2.0 ``font_styles`` map from the Doku type ramp."""

    icon = dict(existing.get("Icon", {})) if existing else {}
    if not icon:
        icon = {"large": {"line-height": 1, "font-name": "Icons", "font-size": 24.0}}

    t = tokens.TYPE
    return {
        "Display": {
            "large": _font_entry(font_name, t.display),
            "medium": _font_entry(font_name, t.display, size=32),
            "small": _font_entry(font_name, t.display, size=28),
        },
        "Headline": {
            "large": _font_entry(font_name, t.title),
            "medium": _font_entry(font_name, t.subtitle),
            "small": _font_entry(font_name, t.heading),
        },
        "Title": {
            "large": _font_entry(font_name, t.heading),
            "medium": _font_entry(font_name, t.body_large),
            "small": _font_entry(font_name, t.body),
        },
        "Body": {
            "large": _font_entry(font_name, t.body_large),
            "medium": _font_entry(font_name, t.body),
            "small": _font_entry(font_name, t.caption),
        },
        "Label": {
            "large": _font_entry(font_name, t.label),
            "medium": _font_entry(font_name, t.caption),
            "small": _font_entry(font_name, t.overline),
        },
        "Icon": icon,
    }


def _resolve_theme_manager(app: Any) -> Any | None:
    if app is None:
        return None

    # Accept a ThemeManager directly as a convenience for tests.
    if hasattr(app, "set_colors") and hasattr(app, "font_styles"):
        return app

    theme_cls = getattr(app, "theme_cls", None)
    if theme_cls is not None:
        return theme_cls

    try:
        from kivymd.theming import ThemeManager

        theme_cls = ThemeManager()
        app.theme_cls = theme_cls
        return theme_cls
    except Exception as exc:  # pragma: no cover - defensive
        Logger.warning(f"Doku theme: no ThemeManager available: {exc}")
        return None


def apply_theme(
    app: Any | None = None,
    *,
    font_dirs: Iterable[str | os.PathLike[str]] | None = None,
) -> dict[str, Any]:
    """Apply Doku tokens to a KivyMD application.

    :param app: An ``MDApp`` instance (or any object exposing ``theme_cls``).
        When omitted, the running app is used if one exists.
    :param font_dirs: Optional extra directories to scan for brand fonts.
    :returns: A snapshot dictionary.  ``snapshot["applied"]`` is ``False`` when
        no application was available; the call never raises in that case.

    The function is safe to call more than once.  It forces the light theme and
    disables Material You dynamic colour so screenshots and business documents
    are stable across machines.
    """

    fonts = register_fonts(font_dirs)

    if app is None:
        try:
            from kivymd.app import MDApp

            app = MDApp.get_running_app()
        except Exception:  # pragma: no cover - defensive
            app = None

    if app is None:
        Logger.warning(
            "Doku theme: no running application; tokens loaded but KivyMD "
            "theme was not applied. Call apply_theme(self) inside MDApp.build()."
        )
        return {
            "applied": False,
            "reason": "no_running_app",
            "theme_style": tokens.THEME_MODE,
            "primary": tokens.COLORS.primary,
            **fonts,
        }

    theme_cls = _resolve_theme_manager(app)
    if theme_cls is None:
        return {
            "applied": False,
            "reason": "no_theme_manager",
            "theme_style": tokens.THEME_MODE,
            "primary": tokens.COLORS.primary,
            **fonts,
        }

    # 1. Force a deterministic light theme and seed the primary hue.  KivyMD
    #    triggers set_colors() from the primary_palette binding, but we call it
    #    explicitly so this also works before app.run() sets up bindings.
    try:
        theme_cls.dynamic_color = False
    except Exception:  # pragma: no cover - very old KivyMD
        pass
    try:
        theme_cls.theme_style = tokens.THEME_MODE
    except Exception:
        pass
    try:
        theme_cls.primary_palette = tokens.COLORS.primary
    except Exception:
        pass
    try:
        theme_cls.dynamic_scheme_name = "TONAL_SPOT"
        theme_cls.dynamic_scheme_contrast = 0.0
    except Exception:
        pass

    try:
        theme_cls.set_colors()
    except Exception as exc:  # pragma: no cover - defensive
        Logger.warning(f"Doku theme: KivyMD set_colors() failed: {exc}")

    # 2. Replace the HCT-derived scheme with exact Doku tokens.
    _apply_colour_overrides(theme_cls)

    # 3. Install the Doku type ramp.
    try:
        existing = dict(theme_cls.font_styles or {})
        theme_cls.font_styles = _build_font_styles(existing, fonts["ui"])
    except Exception as exc:  # pragma: no cover - defensive
        Logger.warning(f"Doku theme: could not install font styles: {exc}")

    # 4. Match the OS window to the application background where possible.
    try:
        from kivy.core.window import Window
        from kivy.utils import get_color_from_hex

        Window.clearcolor = get_color_from_hex(tokens.COLORS.background)
    except Exception:
        pass

    return {
        "applied": True,
        "theme_style": tokens.THEME_MODE,
        "primary": tokens.COLORS.primary,
        "font_styles": getattr(theme_cls, "font_styles", {}),
        **fonts,
    }


# ---------------------------------------------------------------------------
# Semantic helpers used by components and screens
# ---------------------------------------------------------------------------


def status_color(status_name: object) -> str:
    """Return the accessible foreground colour for a status name.

    This is a convenience wrapper around :func:`tokens.status_style`; the chip
    component also uses the returned style's icon and label so colour is never
    the only status signal.
    """

    return tokens.status_style(status_name).foreground


def status_background(status_name: object) -> str:
    """Return the soft container colour for a status chip."""

    return tokens.status_style(status_name).background


def status_style(status_name: object) -> tokens.StatusStyle:
    """Return the full :class:`~doku_ui.tokens.StatusStyle` for a status."""

    return tokens.status_style(status_name)


def priority_color(priority: object = "normal") -> str:
    """Return the semantic colour for a priority name."""

    return tokens.priority_color(priority)
