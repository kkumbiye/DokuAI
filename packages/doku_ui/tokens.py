"""Doku desktop design tokens.

This module is the single source of truth for the visual language of the Doku
desktop application.  It contains **no Kivy or KivyMD imports** so it can be
used by tooling, tests and documentation generators without creating a window.

The token set is intentionally small and semantic.  Components should consume
tokens by name (``COLORS.primary``, ``SPACING.lg``, ``TYPE.title``) rather than
hard-coding values.  All pixel values are expressed in density-independent
pixels (``dp``); UI code converts them with :func:`kivy.metrics.dp`.

Design direction
----------------
A calm, professional light theme for data-heavy business software:

* ink-blue primary (``#2563EB``) for primary actions and selection;
* cool slate neutrals with five surface levels for layering;
* distinct, contrast-checked semantic colours for success, warning, danger and
  information (each with a soft container tint for chips and banners);
* a compact type scale tuned for desktop reading density;
* a strict 4 px spacing grid and a restrained radius/elevation set.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, fields
from datetime import date, datetime
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Final

__all__ = [
    "DokuTokens",
    "COLORS",
    "COLOR",
    "DokuColors",
    "TYPE",
    "TYPOGRAPHY",
    "TypeToken",
    "TypographyScale",
    "SPACING",
    "SpacingScale",
    "RADIUS",
    "RadiusScale",
    "ELEVATION",
    "ELEVATION_SHADOW_DP",
    "SIZES",
    "ComponentSize",
    "STATUS_STYLES",
    "STATUS_CHIP_COLORS",
    "StatusStyle",
    "PRIORITY_COLORS",
    "MONEY_FORMAT",
    "DATE_FORMAT",
    "format_money",
    "format_date",
    "format_datetime",
    "normalise_status",
    "status_style",
    "priority_color",
]


class _DokuTokens:
    """Static accessor for Doku design tokens in KV rules.

    This class provides read-only access to the token values defined in this
    module so they can be used in KV ``#:import`` directives.  It does not hold
    any state and should not be instantiated.
    """

    @classmethod
    def __getattr__(cls, name: str):
        # Check module-level instances
        if name in globals():
            return globals()[name]
        raise AttributeError(f"module 'doku_ui.tokens' has no attribute '{name}'")


DokuTokens = _DokuTokens()

# ---------------------------------------------------------------------------
# Colour
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class DokuColors:
    """Semantic colour palette for the Doku light theme.

    Every foreground/background pair listed here has been chosen for at least a
    4.5:1 contrast ratio when used as intended (WCAG 2.2 AA for normal text).
    Soft "container" colours are paired with a dark ``on_*`` foreground; they
    must never be used with white text.
    """

    # Brand / primary -------------------------------------------------------
    primary: str = "#2563EB"
    primary_hover: str = "#1D4ED8"
    primary_pressed: str = "#1E40AF"
    primary_container: str = "#DBEAFE"
    on_primary: str = "#FFFFFF"
    on_primary_container: str = "#1E3A8A"
    primary_soft: str = "#EFF6FF"

    # Supporting / secondary ------------------------------------------------
    secondary: str = "#475569"
    secondary_hover: str = "#334155"
    secondary_container: str = "#E2E8F0"
    on_secondary: str = "#FFFFFF"
    on_secondary_container: str = "#1E293B"

    # Neutral surfaces 0-4 (0 = highest / cards, 4 = lowest / wells) --------
    surface_0: str = "#FFFFFF"
    surface_1: str = "#F6F8FA"
    surface_2: str = "#EEF2F6"
    surface_3: str = "#E4EAF0"
    surface_4: str = "#D8E1E9"

    # Convenience aliases used across screens ------------------------------
    background: str = "#F6F8FA"
    surface: str = "#FFFFFF"
    surface_inverse: str = "#0F172A"

    # Text and lines --------------------------------------------------------
    on_surface: str = "#0F172A"
    on_surface_muted: str = "#475569"
    on_surface_subtle: str = "#64748B"
    on_surface_inverse: str = "#F8FAFC"
    outline: str = "#CBD5E1"
    outline_strong: str = "#94A3B8"
    divider: str = "#E2E8F0"

    # States ----------------------------------------------------------------
    focus_ring: str = "#2563EB"
    hover_overlay: str = "#EFF6FF"
    selected: str = "#DBEAFE"
    disabled_bg: str = "#EEF2F6"
    disabled_text: str = "#94A3B8"
    #: 8-digit Kivy-compatible hex (RRGGBBAA), 48% opacity ink.
    scrim: str = "#0F172A7A"

    # Semantic: success -----------------------------------------------------
    success: str = "#15803D"
    success_hover: str = "#166534"
    success_container: str = "#DCFCE7"
    success_border: str = "#86EFAC"
    on_success: str = "#FFFFFF"
    on_success_container: str = "#14532D"

    # Semantic: warning (dark amber text; accent is decorative only) -------
    warning: str = "#B45309"
    warning_hover: str = "#92400E"
    warning_accent: str = "#D97706"
    warning_container: str = "#FEF3C7"
    warning_border: str = "#FCD34D"
    on_warning: str = "#FFFFFF"
    on_warning_container: str = "#78350F"

    # Semantic: danger ------------------------------------------------------
    danger: str = "#DC2626"
    danger_hover: str = "#B91C1C"
    danger_pressed: str = "#991B1B"
    danger_container: str = "#FEE2E2"
    danger_border: str = "#FCA5A5"
    on_danger: str = "#FFFFFF"
    on_danger_container: str = "#7F1D1D"
    danger_soft: str = "#FEF2F2"

    # Semantic: information ------------------------------------------------
    info: str = "#0369A1"
    info_hover: str = "#075985"
    info_container: str = "#E0F2FE"
    info_border: str = "#7DD3FC"
    on_info: str = "#FFFFFF"
    on_info_container: str = "#075985"

    # Data table ------------------------------------------------------------
    table_header_bg: str = "#F1F5F9"
    table_row_alt: str = "#F8FAFC"
    table_row_hover: str = "#EFF6FF"

    # Charts / accents ------------------------------------------------------
    data_blue: str = "#2563EB"
    data_teal: str = "#0F766E"
    data_amber: str = "#B45309"
    data_violet: str = "#6D28D9"
    data_slate: str = "#64748B"

    # Navigation panel (shell) ---------------------------------------------
    # Navy rail from the Doku shell design; teal marks the active destination.
    # Every foreground listed here is contrast-checked against nav_surface
    # (white >= 4.5:1, muted >= 4.5:1, active >= 4.5:1).
    nav_surface: str = "#17263B"
    nav_surface_hover: str = "#1F3350"
    nav_surface_active: str = "#24405F"
    on_nav: str = "#FFFFFF"
    on_nav_muted: str = "#B9C6D6"
    nav_accent: str = "#2DD4BF"
    on_nav_accent: str = "#0B2A26"

    def as_dict(self) -> dict[str, str]:
        """Return the palette as a plain ``name -> value`` dictionary."""

        return {f.name: getattr(self, f.name) for f in fields(self)}

    def get(self, name: str, default: str | None = None) -> str | None:
        """Return a colour by token name (e.g. ``"surface_2"``)."""

        return getattr(self, name, default)


COLORS: Final[DokuColors] = DokuColors()
COLOR: Final[DokuColors] = COLORS  # convenient alias

# Frequently used colours are also exported as module constants for call sites
# that prefer a flatter API (e.g. ``tokens.PRIMARY``).
PRIMARY: Final[str] = COLORS.primary
ON_PRIMARY: Final[str] = COLORS.on_primary
SURFACE: Final[str] = COLORS.surface
BACKGROUND: Final[str] = COLORS.background
ON_SURFACE: Final[str] = COLORS.on_surface
ON_SURFACE_MUTED: Final[str] = COLORS.on_surface_muted
OUTLINE: Final[str] = COLORS.outline
SUCCESS: Final[str] = COLORS.success
WARNING: Final[str] = COLORS.warning
DANGER: Final[str] = COLORS.danger
INFO: Final[str] = COLORS.info


# ---------------------------------------------------------------------------
# Typography
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class TypeToken:
    """A single typographic step.

    :param name: Human-readable token name.
    :param size: Font size in dp/sp.
    :param line_height: Line-height multiplier (Kivy's ``line_height``).
    :param weight: Nominal font weight (400 regular, 500 medium, 600 semibold,
        700 bold).  Kivy can only switch between regular and bold faces, so
        components treat ``weight >= 600`` as bold.
    :param letter_spacing: Reserved for documentation; Kivy does not expose
        letter spacing directly.
    """

    name: str
    size: int
    line_height: float
    weight: int
    letter_spacing: float = 0.0

    @property
    def bold(self) -> bool:
        """``True`` when this step should use the bold face."""

        return self.weight >= 600

    @property
    def line_height_px(self) -> float:
        """Line box height in dp (rounded for layout use)."""

        return round(self.size * self.line_height, 1)


@dataclass(frozen=True, slots=True)
class TypographyScale:
    """The Doku type ramp.

    Sizes are intentionally conservative for desktop software: a 36 px display
    heading is large enough to anchor a dashboard without wasting workspace.
    """

    display: TypeToken = TypeToken("display", 36, 1.22, 700)
    title: TypeToken = TypeToken("title", 24, 1.33, 600)
    subtitle: TypeToken = TypeToken("subtitle", 20, 1.40, 600)
    heading: TypeToken = TypeToken("heading", 18, 1.44, 600)
    body_large: TypeToken = TypeToken("body_large", 16, 1.50, 400)
    body: TypeToken = TypeToken("body", 14, 1.57, 400)
    body_small: TypeToken = TypeToken("body_small", 13, 1.54, 400)
    label: TypeToken = TypeToken("label", 13, 1.54, 600)
    caption: TypeToken = TypeToken("caption", 12, 1.50, 400)
    overline: TypeToken = TypeToken("overline", 11, 1.45, 600, 0.8)
    mono: TypeToken = TypeToken("mono", 13, 1.58, 400)

    def as_dict(self) -> dict[str, TypeToken]:
        """Return ``name -> TypeToken`` for iteration and docs."""

        return {f.name: getattr(self, f.name) for f in fields(self)}

    def __getitem__(self, name: str) -> TypeToken:
        """Allow ``TYPE["body"]`` lookup."""

        return getattr(self, name)


TYPE: Final[TypographyScale] = TypographyScale()
TYPOGRAPHY: Final[Mapping[str, TypeToken]] = TYPE.as_dict()


# ---------------------------------------------------------------------------
# Spacing, radius, elevation
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class SpacingScale:
    """4 px spacing grid.

    ``xs`` through ``xxxl`` are the canonical steps (4, 8, 12, 16, 24, 32,
    48).  Screen margins use ``xl``/``xxl`` while component internals usually
    use ``xs``-``md``.
    """

    base: int = 4
    xs: int = 4
    sm: int = 8
    md: int = 12
    lg: int = 16
    xl: int = 24
    xxl: int = 32
    xxxl: int = 48

    def __getitem__(self, name: str) -> int:
        """Allow ``SPACING["lg"]`` lookup."""

        return getattr(self, name)

    def multiple(self, factor: int) -> int:
        """Return ``factor`` grid steps (e.g. ``multiple(3) == 12``)."""

        return self.base * factor


@dataclass(frozen=True, slots=True)
class RadiusScale:
    """Corner-radius scale.

    ``pill`` is a sentinel that is clamped to half the widget height by Kivy;
    999 dp is large enough for any desktop control.
    """

    none: int = 0
    xs: int = 2
    sm: int = 4
    md: int = 8
    lg: int = 12
    xl: int = 16
    pill: int = 999

    def __getitem__(self, name: str) -> int:
        """Allow ``RADIUS["lg"]`` lookup."""

        return getattr(self, name)


@dataclass(frozen=True, slots=True)
class ComponentSize:
    """Standard component dimensions (all values in dp).

    ``touch_target_min`` is the accessibility floor for anything interactive.
    Every interactive widget in :mod:`doku_ui.components` respects it.
    """

    touch_target_min: int = 44
    button_height: int = 44
    button_height_large: int = 48
    icon_button: int = 44
    field_height: int = 56
    field_label_height: int = 20
    table_row_height: int = 44
    table_header_height: int = 44
    screen_header_height: int = 64
    chip_height: int = 28
    card_padding: int = 16
    dialog_button_height: int = 44
    toast_min_height: int = 52


SPACING: Final[SpacingScale] = SpacingScale()
RADIUS: Final[RadiusScale] = RadiusScale()
SIZES: Final[ComponentSize] = ComponentSize()

#: Semantic elevation levels, mapped to KivyMD's 0-5 ``elevation_level``.
ELEVATION: Final[Mapping[str, int]] = {
    "flat": 0,
    "card": 1,
    "raised": 2,
    "dialog": 3,
    "overlay": 4,
}

#: Shadow softness in dp for each elevation level (documentation/QA aid).
ELEVATION_SHADOW_DP: Final[Mapping[int, int]] = {
    0: 0,
    1: 4,
    2: 8,
    3: 12,
    4: 16,
    5: 18,
}


# ---------------------------------------------------------------------------
# Status and priority
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class StatusStyle:
    """Visual treatment for a business status.

    A status is never communicated by colour alone: every style carries a
    human-readable ``label`` and a Material icon name, both of which are
    rendered by :class:`doku_ui.components.DokuStatusChip`.
    """

    key: str
    label: str
    icon: str
    background: str
    foreground: str
    border: str


#: Canonical status styles.  Keys are lower_snake_case.
STATUS_STYLES: Final[Mapping[str, StatusStyle]] = {
    "draft": StatusStyle(
        "draft", "Draft", "file-document-outline",
        COLORS.surface_2, COLORS.on_surface_muted, COLORS.outline,
    ),
    "pending": StatusStyle(
        "pending", "Pending", "clock-outline",
        COLORS.warning_container, COLORS.on_warning_container, COLORS.warning_border,
    ),
    "on_hold": StatusStyle(
        "on_hold", "On hold", "pause-circle-outline",
        COLORS.warning_container, COLORS.on_warning_container, COLORS.warning_border,
    ),
    "processing": StatusStyle(
        "processing", "Processing", "progress-clock",
        COLORS.info_container, COLORS.on_info_container, COLORS.info_border,
    ),
    "sent": StatusStyle(
        "sent", "Sent", "send",
        COLORS.info_container, COLORS.on_info_container, COLORS.info_border,
    ),
    "viewed": StatusStyle(
        "viewed", "Viewed", "eye-outline",
        COLORS.info_container, COLORS.on_info_container, COLORS.info_border,
    ),
    "approved": StatusStyle(
        "approved", "Approved", "check-decagram",
        COLORS.success_container, COLORS.on_success_container, COLORS.success_border,
    ),
    "paid": StatusStyle(
        "paid", "Paid", "check-circle",
        COLORS.success_container, COLORS.on_success_container, COLORS.success_border,
    ),
    "partially_paid": StatusStyle(
        "partially_paid", "Part paid", "cash-multiple",
        COLORS.primary_container, COLORS.on_primary_container, "#93C5FD",
    ),
    "completed": StatusStyle(
        "completed", "Completed", "check-circle",
        COLORS.success_container, COLORS.on_success_container, COLORS.success_border,
    ),
    "active": StatusStyle(
        "active", "Active", "check-circle",
        COLORS.success_container, COLORS.on_success_container, COLORS.success_border,
    ),
    "overdue": StatusStyle(
        "overdue", "Overdue", "alert-circle",
        COLORS.danger_container, COLORS.on_danger_container, COLORS.danger_border,
    ),
    "rejected": StatusStyle(
        "rejected", "Rejected", "close-circle",
        COLORS.danger_container, COLORS.on_danger_container, COLORS.danger_border,
    ),
    "failed": StatusStyle(
        "failed", "Failed", "alert-octagon",
        COLORS.danger_container, COLORS.on_danger_container, COLORS.danger_border,
    ),
    "cancelled": StatusStyle(
        "cancelled", "Cancelled", "cancel",
        COLORS.surface_2, COLORS.on_surface_subtle, COLORS.outline,
    ),
    "void": StatusStyle(
        "void", "Void", "cancel",
        COLORS.surface_2, COLORS.on_surface_subtle, COLORS.outline,
    ),
    "inactive": StatusStyle(
        "inactive", "Inactive", "minus-circle-outline",
        COLORS.surface_2, COLORS.on_surface_muted, COLORS.outline,
    ),
    "archived": StatusStyle(
        "archived", "Archived", "archive",
        COLORS.surface_2, COLORS.on_surface_muted, COLORS.outline,
    ),
    "unknown": StatusStyle(
        "unknown", "Unknown", "help-circle-outline",
        COLORS.surface_2, COLORS.on_surface_muted, COLORS.outline,
    ),
}

#: Human spellings that should resolve to canonical status keys.
STATUS_ALIASES: Final[Mapping[str, str]] = {
    "part paid": "partially_paid",
    "part-paid": "partially_paid",
    "partially paid": "partially_paid",
    "partial": "partially_paid",
    "in progress": "processing",
    "in_progress": "processing",
    "in review": "pending",
    "on hold": "on_hold",
    "on-hold": "on_hold",
    "awaiting approval": "pending",
    "awaiting_approval": "pending",
    "declined": "rejected",
    "voided": "void",
    "failed payment": "failed",
    "unpaid": "pending",
    "open": "pending",
}

#: Simple colour map for call sites that only need chip colours.
STATUS_CHIP_COLORS: Final[Mapping[str, Mapping[str, str]]] = {
    key: {
        "background": style.background,
        "foreground": style.foreground,
        "border": style.border,
    }
    for key, style in STATUS_STYLES.items()
}

#: Priority colours used by task/approval lists.
PRIORITY_COLORS: Final[Mapping[str, str]] = {
    "low": COLORS.on_surface_subtle,
    "normal": COLORS.primary,
    "medium": COLORS.primary,
    "high": COLORS.warning,
    "urgent": COLORS.danger,
    "critical": COLORS.on_danger_container,
}

PRIORITY_LABELS: Final[Mapping[str, str]] = {
    "low": "Low",
    "normal": "Normal",
    "medium": "Medium",
    "high": "High",
    "urgent": "Urgent",
    "critical": "Critical",
}


def _normalise_key(value: object) -> str:
    text = str(value).strip().lower().replace("-", "_")
    while "  " in text:
        text = text.replace("  ", " ")
    return text.replace(" ", "_")


def normalise_status(status_name: object) -> str:
    """Return the canonical status key for a user- or API-supplied string.

    Unknown values resolve to ``"unknown"`` rather than raising, because status
    text often comes from imported data.  Examples::

        >>> normalise_status("Part-paid")
        'partially_paid'
        >>> normalise_status("SENT")
        'sent'
    """

    key = _normalise_key(status_name)
    if key in STATUS_STYLES:
        return key
    alias = STATUS_ALIASES.get(str(status_name).strip().lower())
    if alias:
        return alias
    alias = STATUS_ALIASES.get(key)
    return alias if alias else "unknown"


def status_style(status_name: object) -> StatusStyle:
    """Return the :class:`StatusStyle` for ``status_name``.

    Unknown statuses receive a neutral style and a title-cased label, so new
    backend states degrade gracefully instead of crashing the UI.
    """

    key = normalise_status(status_name)
    if key != "unknown":
        return STATUS_STYLES[key]
    raw = str(status_name).strip()
    if not raw:
        return STATUS_STYLES["unknown"]
    return StatusStyle(
        "unknown",
        raw.replace("_", " ").replace("-", " ").title(),
        STATUS_STYLES["unknown"].icon,
        STATUS_STYLES["unknown"].background,
        STATUS_STYLES["unknown"].foreground,
        STATUS_STYLES["unknown"].border,
    )


def priority_color(priority: object = "normal") -> str:
    """Return the semantic colour for a priority name.

    ``low``/``normal`` map to neutral/primary, ``high`` to warning,
    ``urgent`` and ``critical`` to danger.  Unknown priorities fall back to the
    normal colour.
    """

    return PRIORITY_COLORS.get(_normalise_key(priority), PRIORITY_COLORS["normal"])


# ---------------------------------------------------------------------------
# Money and date display
# ---------------------------------------------------------------------------

#: Papua New Guinea Kina, formatted as ``PGK 1,234.56``.
CURRENCY_CODE: Final[str] = "PGK"
CURRENCY_PREFIX: Final[str] = "PGK"
MONEY_FORMAT: Final[str] = "PGK 1,234.56"
MONEY_DECIMALS: Final[int] = 2
MONEY_THOUSANDS_SEPARATOR: Final[str] = ","
MONEY_DECIMAL_SEPARATOR: Final[str] = "."
MONEY_PLACEHOLDER: Final[str] = "—"

#: Dates are displayed day-first: ``DD/MM/YYYY`` (Papua New Guinea convention).
DATE_FORMAT: Final[str] = "DD/MM/YYYY"
DATE_FORMAT_PY: Final[str] = "%d/%m/%Y"
DATETIME_FORMAT: Final[str] = "DD/MM/YYYY HH:MM"
DATETIME_FORMAT_PY: Final[str] = "%d/%m/%Y %H:%M"
DATE_PLACEHOLDER: Final[str] = "—"

#: Theme is light-only for V1; dark tokens can be introduced behind this flag.
THEME_MODE: Final[str] = "Light"


def format_money(
    amount: object,
    *,
    show_code: bool = True,
    decimals: int = MONEY_DECIMALS,
    placeholder: str = MONEY_PLACEHOLDER,
) -> str:
    """Format a numeric amount as ``PGK 1,234.56``.

    Accepts ``int``, ``float``, ``Decimal`` or numeric strings.  ``None``,
    empty strings and non-numeric values return ``placeholder`` (an em dash) so
    tables never show ``None``.  Negative amounts use a leading minus:
    ``-PGK 1,234.56``.

    Rounding is half-up and performed with :class:`~decimal.Decimal` to avoid
    binary floating-point surprises in financial displays.
    """

    if amount is None or amount == "":
        return placeholder
    try:
        quant = Decimal(1).scaleb(-decimals)  # 0.01 for decimals=2
        value = Decimal(str(amount)).quantize(quant, rounding=ROUND_HALF_UP)
    except (InvalidOperation, ValueError, TypeError):
        return placeholder

    sign = "-" if value < 0 else ""
    fixed = f"{abs(value):.{decimals}f}"
    whole, _, fraction = fixed.partition(".")
    grouped = f"{int(whole):,}".replace(",", MONEY_THOUSANDS_SEPARATOR)
    body = grouped
    if decimals:
        body += MONEY_DECIMAL_SEPARATOR + fraction
    return f"{sign}{CURRENCY_PREFIX} {body}" if show_code else f"{sign}{body}"


def _coerce_date(value: object) -> date | datetime | None:
    if isinstance(value, datetime):
        return value
    if isinstance(value, date):
        return value
    if isinstance(value, str) and value.strip():
        text = value.strip()
        for fmt in (DATE_FORMAT_PY, "%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%d-%m-%Y"):
            try:
                return datetime.strptime(text[:19] if "T" in text else text, fmt)
            except ValueError:
                continue
    return None


def format_date(value: object, *, placeholder: str = DATE_PLACEHOLDER) -> str:
    """Format a date as ``DD/MM/YYYY``.

    Accepts :class:`datetime.date`, :class:`datetime.datetime`, ISO-8601
    strings (``YYYY-MM-DD``/``YYYY-MM-DDTHH:MM:SS``) and existing
    ``DD/MM/YYYY`` strings.  Returns an em dash for empty/invalid input.
    """

    parsed = _coerce_date(value)
    if parsed is None:
        return placeholder
    return parsed.strftime(DATE_FORMAT_PY)


def format_datetime(value: object, *, placeholder: str = DATE_PLACEHOLDER) -> str:
    """Format a datetime as ``DD/MM/YYYY HH:MM`` (24-hour clock)."""

    parsed = _coerce_date(value)
    if parsed is None:
        return placeholder
    if isinstance(parsed, date) and not isinstance(parsed, datetime):
        parsed = datetime.combine(parsed, datetime.min.time())
    return parsed.strftime(DATETIME_FORMAT_PY)


def format_percent(
    value: object,
    *,
    decimals: int = 1,
    signed: bool = False,
    placeholder: str = MONEY_PLACEHOLDER,
) -> str:
    """Format a percentage for metric deltas (``12.4%`` or ``+12.4%``)."""

    if value is None or value == "":
        return placeholder
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return placeholder
    sign = "+" if signed and number > 0 else ""
    return f"{sign}{number:.{decimals}f}%"
