"""Reusable KivyMD 2.0 widgets for the Doku desktop application.

The components in this module are deliberately **declarative-friendly**:
they can be constructed in pure Python, subclassed in KV, or instantiated from
a ``.kv`` file after importing this module (the public classes are registered
with Kivy's :class:`~kivy.factory.Factory` at import time).

Design rules applied here
-------------------------
* All spacing uses the 4 px token grid.
* Interactive controls are at least 44 dp tall (data-table rows, buttons,
  dialog actions, toast actions).
* Error and status states are never signalled by colour alone: error fields
  display an alert icon *and* text; status chips display a label *and* an icon;
  metric trends display an arrow *and* a signed value.
* Typography and colours come from :mod:`doku_ui.tokens`; call
  :func:`doku_ui.theme.apply_theme` before building a screen so stock KivyMD
  widgets share the same palette.

Importing this module does **not** create an application or a screen.  KivyMD
widgets still need a running ``MDApp`` before they are *instantiated*, because
KivyMD 2.0 resolves theme colours during widget construction.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any, ClassVar

from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Line
from kivy.metrics import dp
from kivy.properties import (
    BooleanProperty,
    ListProperty,
    NumericProperty,
    ObjectProperty,
    StringProperty,
)
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.widget import Widget
from kivy.utils import get_color_from_hex
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import (
    MDButton,
    MDButtonIcon,
    MDButtonText,
    MDIconButton,
)
from kivymd.uix.card import MDCard
from kivymd.uix.dialog import (
    MDDialog,
    MDDialogButtonContainer,
    MDDialogHeadlineText,
    MDDialogIcon,
    MDDialogSupportingText,
)
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.label import MDIcon, MDLabel
from kivymd.uix.progressindicator import MDCircularProgressIndicator
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText, MDTextFieldLeadingIcon

from . import tokens

__all__ = [
    "DokuScreenHeader",
    "DokuCard",
    "DokuStatusChip",
    "DokuEmptyState",
    "DokuFormField",
    "DokuDataTable",
    "DokuMetricTile",
    "DokuToast",
    "DokuConfirmDialog",
    "DokuLoadingOverlay",
    "TableColumn",
]

_C = tokens.COLORS
_T = tokens.TYPE
_SP = tokens.SPACING
_R = tokens.RADIUS
_SZ = tokens.SIZES

_TOAST_STYLES: Mapping[str, tuple[str, str]] = {
    "info": (_C.surface_inverse, _C.on_surface_inverse),
    "success": ("#14532D", "#F0FDF4"),
    "warning": ("#78350F", "#FFFBEB"),
    "error": (_C.on_danger_container, "#FEF2F2"),
}


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _rgba(value: Any) -> list[float]:
    """Convert a hex string (or pass through an RGBA sequence)."""

    if isinstance(value, str):
        return list(get_color_from_hex(value))
    return list(value)


def _label(
    text: str = "",
    *,
    size: int | float = _T.body.size,
    bold: bool = False,
    color: str = _C.on_surface,
    halign: str = "left",
    valign: str = "middle",
    adaptive_height: bool = True,
    height: int | float | None = None,
    size_hint_x: Any = 1,
    **kwargs: Any,
) -> MDLabel:
    """Create an MDLabel with explicit, token-driven typography.

    KivyMD 2.0 gates ``font_size`` behind ``theme_font_size="Custom"``; passing
    a size without that flag silently falls back to the theme ramp.
    """

    label = MDLabel(
        text=text,
        bold=bold,
        halign=halign,
        valign=valign,
        theme_text_color="Custom",
        text_color=color,
        theme_font_size="Custom",
        font_size=dp(size),
        size_hint_x=size_hint_x,
        **kwargs,
    )
    label.adaptive_height = adaptive_height
    if height is not None:
        label.size_hint_y = None
        label.height = dp(height)
        label.adaptive_height = False
    return label


def _icon(
    name: str,
    *,
    size: int | float = 20,
    color: str = _C.on_surface_muted,
    **kwargs: Any,
) -> MDIcon:
    """Create a themeable Material Design icon."""

    return MDIcon(
        icon=name,
        theme_icon_color="Custom",
        icon_color=color,
        theme_font_size="Custom",
        font_size=dp(size),
        **kwargs,
    )


def _button(
    text: str,
    *,
    style: str = "filled",
    background: str | None = None,
    foreground: str | None = None,
    icon: str | None = None,
    on_release: Callable[..., Any] | None = None,
    width: int | float | None = None,
    height: int | float = _SZ.button_height,
    **kwargs: Any,
) -> MDButton:
    """Create a Doku button that meets the 44 dp touch-target floor."""

    if foreground is None:
        if style in {"filled", "tonal"}:
            foreground = _C.on_primary if style == "filled" else _C.on_secondary_container
        else:
            foreground = _C.primary

    if background is None and style == "filled":
        background = _C.primary
    if background is None:
        background = "#00000000"

    if width is None:
        estimated = (len(text) * 7.6) + 48
        if icon:
            estimated += 26
        width = max(dp(96), dp(estimated))

    children: list[Widget] = []
    if icon:
        children.append(
            MDButtonIcon(
                icon=icon,
                theme_icon_color="Custom",
                icon_color=foreground,
            )
        )
    children.append(
        MDButtonText(
            text=text,
            theme_text_color="Custom",
            text_color=foreground,
            theme_font_size="Custom",
            font_size=dp(14),
            bold=True,
        )
    )

    button = MDButton(
        *children,
        style=style,
        theme_bg_color="Custom",
        md_bg_color=background,
        theme_line_color="Custom",
        line_color=_C.outline if style == "outlined" else "#00000000",
        radius=[dp(_R.md)] * 4,
        size_hint=(None, None),
        width=width,
        height=dp(height),
        **kwargs,
    )
    if on_release is not None:
        button.bind(on_release=on_release)
    return button


def _center(widget: Widget, *, height: int | float | None = None) -> AnchorLayout:
    """Wrap a widget in a horizontally centred anchor layout."""

    anchor = AnchorLayout(anchor_x="center", anchor_y="center")
    if height is not None:
        anchor.size_hint_y = None
        anchor.height = dp(height)
    anchor.add_widget(widget)
    return anchor


# ---------------------------------------------------------------------------
# Screen header
# ---------------------------------------------------------------------------


class DokuScreenHeader(MDBoxLayout):
    """Page heading with an optional subtitle and right-aligned actions.

    Constructor
    -----------
    ``DokuScreenHeader(title="", subtitle="", actions=None, **kwargs)``

    :param title: Screen title (24 dp semibold).
    :param subtitle: Optional supporting line (14 dp, muted).
    :param actions: Optional iterable of widgets placed on the right.  Buttons
        should be 44 dp tall; the header itself is 64 dp tall.

    Methods
    -------
    ``add_action(widget)``
        Append an action widget and refresh the layout.
    ``clear_actions()``
        Remove all action widgets.

    Example
    -------
    ::

        DokuScreenHeader(
            title="Invoices",
            subtitle="38 documents Â· 4 overdue",
            actions=[MDButton(MDButtonText(text="New invoice"))],
        )
    """

    title = StringProperty("")
    subtitle = StringProperty("")
    actions = ListProperty([])

    def __init__(
        self,
        title: str = "",
        subtitle: str = "",
        actions: Iterable[Widget] | None = None,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "horizontal")
        kwargs.setdefault("size_hint_y", None)
        kwargs.setdefault("height", dp(_SZ.screen_header_height))
        kwargs.setdefault("spacing", dp(_SP.lg))
        kwargs.setdefault("padding", [0, dp(_SP.xs), 0, dp(_SP.sm)])
        super().__init__(**kwargs)

        self._title_label = _label(
            title,
            size=_T.title.size,
            bold=True,
            color=_C.on_surface,
            height=_T.title.line_height_px,
            size_hint_x=1,
            shorten=True,
            shorten_from="right",
            max_lines=1,
        )
        self._subtitle_label = _label(
            subtitle,
            size=_T.body.size,
            color=_C.on_surface_muted,
            height=dp(20),
            size_hint_x=1,
            shorten=True,
            shorten_from="right",
            max_lines=1,
        )

        left = MDBoxLayout(
            orientation="vertical",
            spacing=dp(2),
            size_hint_x=1,
            pos_hint={"center_y": 0.5},
        )
        left.add_widget(self._title_label)
        left.add_widget(self._subtitle_label)

        self._actions_box = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.sm),
            size_hint_x=None,
            width=0,
            pos_hint={"center_y": 0.5},
        )
        self.actions = list(actions or [])
        self.add_widget(left)
        self.add_widget(self._actions_box)

        self._sync_subtitle()
        self._sync_actions()

    # -- properties ---------------------------------------------------------
    def on_title(self, _instance: Any, value: str) -> None:
        """Fired when the title changes."""

        if hasattr(self, "_title_label"):
            self._title_label.text = value

    def on_subtitle(self, _instance: Any, value: str) -> None:
        """Fired when the subtitle changes."""

        if hasattr(self, "_subtitle_label"):
            self._subtitle_label.text = value
            self._sync_subtitle()

    def _sync_subtitle(self) -> None:
        visible = bool(self.subtitle)
        self._subtitle_label.opacity = 1 if visible else 0
        self._subtitle_label.height = dp(20) if visible else 0
        self._subtitle_label.size_hint_y = None

    def _sync_actions(self) -> None:
        box = self._actions_box
        while box.children:
            box.remove_widget(box.children[0])
        for action in self.actions:
            box.add_widget(action)
        box.width = box.minimum_width if self.actions else 0
        if self.actions:
            box.bind(minimum_width=lambda inst, width: setattr(inst, "width", width))

    def add_action(self, widget: Widget) -> None:
        """Append an action widget to the right side of the header."""

        self.actions.append(widget)
        self._actions_box.add_widget(widget)
        self._actions_box.width = self._actions_box.minimum_width

    def clear_actions(self) -> None:
        """Remove every action widget from the header."""

        self.actions = []
        self._sync_actions()


# ---------------------------------------------------------------------------
# Card
# ---------------------------------------------------------------------------


class DokuCard(MDCard):
    """A surface card with a title row and a body/content slot.

    Constructor
    -----------
    ``DokuCard(title="", body=None, actions=None, **kwargs)``

    :param title: Card heading (18 dp semibold).  Hidden when empty.
    :param body: A widget, a string (rendered as body text), or ``None``.
    :param actions: Widgets shown at the right of the title row.
    :param kwargs: Forwarded to :class:`~kivymd.uix.card.MDCard`.  ``padding``
        defaults to 16 dp, ``radius`` to 12 dp and ``style`` to ``"elevated"``.

    The card adapts its height to its content by default.  Pass
    ``adaptive_height=False`` and a ``height`` when it must fill a panel.

    Methods
    -------
    ``add_content(widget)``
        Append a widget to the body slot.
    ``add_action(widget)``
        Append an action to the title row.
    """

    title = StringProperty("")
    body = ObjectProperty(None, allownone=True)
    actions = ListProperty([])

    def __init__(
        self,
        title: str = "",
        body: Widget | str | None = None,
        actions: Iterable[Widget] | None = None,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "vertical")
        kwargs.setdefault("style", "elevated")
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("md_bg_color", _C.surface_0)
        kwargs.setdefault("radius", [dp(_R.lg)] * 4)
        kwargs.setdefault("padding", [dp(_SZ.card_padding)] * 4)
        kwargs.setdefault("spacing", dp(_SP.md))
        # KivyMD builds the ripple FBO during ``__init__`` from ``self.size``.
        # Adaptive sizing must therefore be enabled *after* the children exist,
        # otherwise the card is 0 dp tall at FBO creation time and Kivy raises
        # ``FBO Initialization failed``.
        adaptive_height = bool(kwargs.pop("adaptive_height", True))
        kwargs.pop("adaptive_size", None)
        if adaptive_height:
            kwargs.setdefault("size_hint", (1, None))
            kwargs.setdefault("height", dp(120))
        super().__init__(**kwargs)
        self._adaptive_height = adaptive_height

        self._root = MDBoxLayout(
            orientation="vertical",
            spacing=dp(_SP.md),
            adaptive_height=True,
            size_hint_y=None,
        )
        super().add_widget(self._root)

        self._title_label = _label(
            title,
            size=_T.heading.size,
            bold=True,
            color=_C.on_surface,
            height=_T.heading.line_height_px,
            size_hint_x=1,
            shorten=True,
            shorten_from="right",
            max_lines=1,
        )
        self._actions_box = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.sm),
            size_hint_x=None,
            width=0,
        )
        self._header = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.md),
            size_hint_y=None,
            height=dp(_T.heading.line_height_px),
        )
        self._header.add_widget(self._title_label)
        self._header.add_widget(self._actions_box)
        self._body_box = MDBoxLayout(
            orientation="vertical",
            spacing=dp(_SP.sm),
            adaptive_height=True,
            size_hint_y=None,
        )

        self._root.add_widget(self._header)
        self._root.add_widget(self._body_box)

        self.title = title
        self.actions = list(actions or [])
        self.body = body
        self._sync_title()
        self._sync_actions()

        if self._adaptive_height:
            self.size_hint_y = None
            self.adaptive_height = True

    def on_title(self, _instance: Any, value: str) -> None:
        """Fired when the card title changes."""

        if hasattr(self, "_title_label"):
            self._title_label.text = value
            self._sync_title()

    def _sync_title(self) -> None:
        visible = bool(self.title)
        self._title_label.opacity = 1 if visible else 0
        self._header.height = dp(_T.heading.line_height_px) if visible else 0
        if not visible and not self.actions:
            self._header.height = 0

    def on_body(self, _instance: Any, value: Any) -> None:
        """Fired when the body slot changes."""

        if not hasattr(self, "_body_box"):
            return
        while self._body_box.children:
            self._body_box.remove_widget(self._body_box.children[0])
        if value is None:
            return
        if isinstance(value, str):
            self._body_box.add_widget(
                _label(
                    value,
                    size=_T.body.size,
                    color=_C.on_surface_muted,
                    adaptive_height=True,
                    size_hint_x=1,
                )
            )
        elif isinstance(value, Widget):
            self._body_box.add_widget(value)
        else:
            self._body_box.add_widget(
                _label(str(value), size=_T.body.size, adaptive_height=True)
            )

    def add_content(self, widget: Widget) -> None:
        """Append a widget to the card body."""

        self._body_box.add_widget(widget)

    def add_action(self, widget: Widget) -> None:
        """Append a widget to the card title row."""

        self.actions.append(widget)
        self._actions_box.add_widget(widget)
        self._actions_box.width = self._actions_box.minimum_width
        self._header.height = dp(_T.heading.line_height_px)

    def _sync_actions(self) -> None:
        box = self._actions_box
        while box.children:
            box.remove_widget(box.children[0])
        for action in self.actions:
            box.add_widget(action)
        box.width = box.minimum_width if self.actions else 0
        if self.actions:
            box.bind(minimum_width=lambda inst, width: setattr(inst, "width", width))


# ---------------------------------------------------------------------------
# Status chip
# ---------------------------------------------------------------------------


class DokuStatusChip(MDCard):
    """Compact status pill driven by a status string.

    Constructor
    -----------
    ``DokuStatusChip(status="unknown", text=None, icon=None, show_icon=True, **kwargs)``

    :param status: Any status string (``"paid"``, ``"Part-paid"``,
        ``"overdue"``...).  Normalisation and colour/icon selection come from
        :data:`doku_ui.tokens.STATUS_STYLES`.
    :param text: Optional label override; defaults to the canonical status
        label (e.g. ``"Paid"``).
    :param icon: Optional Material icon override.
    :param show_icon: Set to ``False`` for a text-only chip.  The label remains
        present, so status is still not signalled by colour alone.

    The chip is a display component, not a control, so it is 28 dp tall.  Use a
    button if the chip must be interactive.
    """

    status = StringProperty("unknown")
    text = StringProperty("")
    icon = StringProperty("")
    show_icon = BooleanProperty(True)

    def __init__(
        self,
        status: str = "unknown",
        text: str | None = None,
        icon: str | None = None,
        show_icon: bool = True,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "horizontal")
        kwargs.setdefault("style", "filled")
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("theme_line_color", "Custom")
        kwargs.setdefault("radius", [dp(_R.pill)] * 4)
        kwargs.setdefault("padding", [dp(10), dp(5), dp(10), dp(5)])
        kwargs.setdefault("spacing", dp(_SP.xs))
        kwargs.setdefault("line_width", 1)
        kwargs.setdefault("ripple_behavior", False)
        # Adaptive sizing is applied after the label is measured; passing it to
        # ``__init__`` zeroes the size before KivyMD creates the ripple FBO.
        kwargs.pop("adaptive_size", None)
        kwargs.pop("adaptive_height", None)
        kwargs.setdefault("size_hint", (None, None))
        kwargs.setdefault("height", dp(_SZ.chip_height))
        kwargs.setdefault("width", dp(88))
        super().__init__(**kwargs)

        self._icon = _icon("help-circle-outline", size=13, color=_C.on_surface_muted)
        self._icon.size_hint_x = None
        self._icon.width = dp(13)
        self._label = _label(
            "",
            size=_T.caption.size,
            bold=True,
            color=_C.on_surface_muted,
            adaptive_height=False,
            height=dp(_SZ.chip_height - 10),
            size_hint_x=None,
        )
        self._label.width = dp(48)
        super().add_widget(self._icon)
        super().add_widget(self._label)
        self._label.bind(texture_size=self._sync_size)

        self.status = status
        self.text = text or ""
        self.icon = icon or ""
        self.show_icon = show_icon
        self._apply_style()
        self._sync_size()

    def on_status(self, _instance: Any, _value: str) -> None:
        """Fired when the status changes."""

        if hasattr(self, "_label"):
            self._apply_style()

    def on_text(self, _instance: Any, _value: str) -> None:
        """Fired when the label override changes."""

        if hasattr(self, "_label"):
            self._apply_style()

    def on_icon(self, _instance: Any, _value: str) -> None:
        """Fired when the icon override changes."""

        if hasattr(self, "_label"):
            self._apply_style()

    def on_show_icon(self, _instance: Any, _value: bool) -> None:
        """Fired when icon visibility changes."""

        if hasattr(self, "_label"):
            self._apply_style()

    def _apply_style(self) -> None:
        style = tokens.status_style(self.status)
        self.md_bg_color = _rgba(style.background)
        self.line_color = _rgba(style.border)
        self._icon.icon = self.icon or style.icon
        self._icon.icon_color = _rgba(style.foreground)
        self._icon.opacity = 1 if self.show_icon else 0
        self._icon.width = dp(13) if self.show_icon else 0
        self._label.text = self.text or style.label
        self._label.text_color = _rgba(style.foreground)
        self._label.bold = True
        self._sync_size()

    def _sync_size(self, *_args: Any) -> None:
        """Size the pill to its measured label (no adaptive-size FBO crash)."""

        measured = max(dp(24), self._label.texture_size[0] or dp(48))
        horizontal = self.padding[0] + self.padding[2]
        icon_space = (dp(13) + self.spacing) if self.show_icon else 0
        target = max(dp(56), horizontal + icon_space + measured)
        if abs(self.width - target) > 0.5:
            self.width = target
        if abs(self._label.width - measured) > 0.5:
            self._label.width = measured

    def set_status(self, status: str, text: str | None = None) -> None:
        """Update the chip in place (useful for live tables)."""

        self.status = status
        if text is not None:
            self.text = text


# ---------------------------------------------------------------------------
# Empty state
# ---------------------------------------------------------------------------


class DokuEmptyState(MDBoxLayout):
    """Centred empty-state block with icon, title, message and optional action.

    Constructor
    -----------
    ``DokuEmptyState(icon="inbox-outline", title="Nothing here yet",
      message="", action_text="", on_action=None, compact=False, **kwargs)``

    :param icon: Material icon name shown above the title.
    :param title: Short, plain-language heading.
    :param message: One or two sentences explaining what to do next.
    :param action_text: Label for the optional call-to-action button.  The
        button is only created when this and ``on_action`` are provided.
    :param on_action: Callback invoked when the action button is released.
    :param compact: Use tighter padding and a smaller icon (for table bodies).

    The block is 200-280 dp tall depending on content and is safe to place in a
    data table when there are no rows.
    """

    icon = StringProperty("inbox-outline")
    title = StringProperty("Nothing here yet")
    message = StringProperty("")
    action_text = StringProperty("")
    on_action = ObjectProperty(None, allownone=True)

    __events__ = ("on_action_pressed",)

    def __init__(
        self,
        icon: str = "inbox-outline",
        title: str = "Nothing here yet",
        message: str = "",
        action_text: str = "",
        on_action: Callable[..., Any] | None = None,
        compact: bool = False,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "vertical")
        kwargs.setdefault("spacing", dp(_SP.sm) if compact else dp(_SP.md))
        padding = dp(_SP.lg) if compact else dp(_SP.xl)
        kwargs.setdefault("padding", [padding, padding, padding, padding])
        kwargs.setdefault("adaptive_height", True)
        kwargs.setdefault("size_hint_y", None)
        super().__init__(**kwargs)

        self.icon_size = 32 if compact else 44
        self._icon = _icon(icon, size=self.icon_size, color=_C.outline_strong)
        self._icon_wrap = _center(self._icon, height=self.icon_size + 8)
        self._title = _label(
            title,
            size=_T.heading.size if not compact else _T.body_large.size,
            bold=True,
            color=_C.on_surface,
            halign="center",
        )
        self._message = _label(
            message,
            size=_T.body.size,
            color=_C.on_surface_muted,
            halign="center",
        )
        self._action_box = AnchorLayout(anchor_x="center", anchor_y="center")
        self._action_box.size_hint_y = None
        self._action_box.height = 0

        self.add_widget(self._icon_wrap)
        self.add_widget(self._title)
        self.add_widget(self._message)
        self.add_widget(self._action_box)

        self.icon = icon
        self.title = title
        self.message = message
        self.action_text = action_text
        self.on_action = on_action
        self._sync_message()
        self._sync_action()

    def on_icon(self, _instance: Any, value: str) -> None:
        """Fired when the icon changes."""

        if hasattr(self, "_icon"):
            self._icon.icon = value

    def on_title(self, _instance: Any, value: str) -> None:
        """Fired when the title changes."""

        if hasattr(self, "_title"):
            self._title.text = value

    def on_message(self, _instance: Any, value: str) -> None:
        """Fired when the message changes."""

        if hasattr(self, "_message"):
            self._message.text = value
            self._sync_message()

    def on_action_text(self, _instance: Any, _value: str) -> None:
        """Fired when the action label changes."""

        if hasattr(self, "_action_box"):
            self._sync_action()

    def _sync_message(self) -> None:
        self._message.opacity = 1 if self.message else 0
        self._message.height = (
            0 if not self.message else self._message.texture_size[1] or dp(20)
        )
        self._message.size_hint_y = None

    def _sync_action(self) -> None:
        box = self._action_box
        while box.children:
            box.remove_widget(box.children[0])
        if not self.action_text:
            box.height = 0
            return
        button = _button(self.action_text, icon="plus", on_release=self._pressed)
        box.add_widget(button)
        box.height = dp(_SZ.button_height) + dp(_SP.sm)

    def _pressed(self, *_args: Any) -> None:
        self.dispatch("on_action_pressed")
        if callable(self.on_action):
            self.on_action()

    def on_action_pressed(self, *_args: Any) -> None:
        """Event fired when the call-to-action is pressed."""


# ---------------------------------------------------------------------------
# Form field
# ---------------------------------------------------------------------------


class DokuFormField(MDBoxLayout):
    """Labelled text input with an always-visible error/helper line.

    Constructor
    -----------
    ``DokuFormField(label="", text="", hint_text="", helper_text="",
      error_text="", required=False, leading_icon=None, validator=None,
      input_filter=None, multiline=False, **kwargs)``

    :param label: Persistent label above the field (never a placeholder only).
    :param text: Initial value; the ``text`` property stays in sync with the
        inner :class:`~kivymd.uix.textfield.MDTextField`.
    :param hint_text: Floating hint inside the field (an example value).
    :param helper_text: Normal-state supporting text.
    :param error_text: When non-empty, the field enters error state, shows an
        alert icon and this message in danger colour.
    :param required: Adds a visible red asterisk and KivyMD's required check.
    :param leading_icon: Optional Material icon inside the field.
    :param validator: Optional KivyMD validator (``"email"``, ``"number"``,
        ``"date"``, ``"time"`` or ``"phone"``).
    :param input_filter: Optional Kivy TextInput input filter.
    :param multiline: Render a 112 dp multiline field instead of 56 dp.

    Methods
    -------
    ``set_error(message)`` / ``clear_error()``
        Update the inline validation message.
    ``focus()``
        Move keyboard focus to the input.
    """

    label = StringProperty("")
    text = StringProperty("")
    hint_text = StringProperty("")
    helper_text = StringProperty("")
    error_text = StringProperty("")
    required = BooleanProperty(False)

    def __init__(
        self,
        label: str = "",
        text: str = "",
        hint_text: str = "",
        helper_text: str = "",
        error_text: str = "",
        required: bool = False,
        leading_icon: str | None = None,
        validator: str | None = None,
        input_filter: Any = None,
        multiline: bool = False,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "vertical")
        kwargs.setdefault("spacing", dp(_SP.xs))
        kwargs.setdefault("adaptive_height", True)
        kwargs.setdefault("size_hint_y", None)
        super().__init__(**kwargs)

        self._label_label = _label(
            label,
            size=_T.label.size,
            bold=True,
            color=_C.on_surface,
            height=_SZ.field_label_height,
            size_hint_x=1,
            shorten=True,
            shorten_from="right",
            max_lines=1,
        )
        self._required_label = _label(
            "*",
            size=_T.label.size,
            bold=True,
            color=_C.danger,
            height=_SZ.field_label_height,
            size_hint_x=None,
        )
        self._required_label.width = dp(12)
        self._label_row = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(2),
            size_hint_y=None,
            height=dp(_SZ.field_label_height),
        )
        self._label_row.add_widget(self._label_label)
        self._label_row.add_widget(self._required_label)

        field_kwargs: dict[str, Any] = {
            "mode": "outlined",
            "required": required,
            "error": bool(error_text),
            "radius": [dp(_R.md)] * 4,
            "size_hint_y": None,
            "height": dp(112 if multiline else _SZ.field_height),
            "multiline": multiline,
            "password": kwargs.pop("password", False),
            "readonly": kwargs.pop("readonly", False),
        }
        if validator:
            field_kwargs["validator"] = validator
        if input_filter is not None:
            field_kwargs["input_filter"] = input_filter

        children: list[Widget] = []
        if leading_icon:
            children.append(MDTextFieldLeadingIcon(icon=leading_icon))
        if hint_text:
            children.append(MDTextFieldHintText(text=hint_text))
        self._field = MDTextField(*children, **field_kwargs)
        self._field.text = text

        self._message_icon = _icon("alert-circle", size=14, color=_C.danger)
        self._message_icon.opacity = 0
        self._message_icon.width = dp(14) if error_text else 0
        self._message_label = _label(
            error_text or helper_text,
            size=_T.caption.size,
            color=_C.danger if error_text else _C.on_surface_muted,
            height=dp(20),
            size_hint_x=1,
            shorten=True,
            shorten_from="right",
            max_lines=2,
        )
        self._message_row = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.xs),
            size_hint_y=None,
            height=dp(20),
        )
        self._message_row.add_widget(self._message_icon)
        self._message_row.add_widget(self._message_label)

        self.add_widget(self._label_row)
        self.add_widget(self._field)
        self.add_widget(self._message_row)

        self.label = label
        self.helper_text = helper_text
        self.error_text = error_text
        self.required = required
        self.hint_text = hint_text
        self.text = text

        self._field.bind(text=self._on_field_text)
        self._sync_label()
        self._sync_message()

    # -- public API ---------------------------------------------------------
    @property
    def text_field(self) -> MDTextField:
        """The inner :class:`~kivymd.uix.textfield.MDTextField`."""

        return self._field

    def focus(self) -> None:
        """Move keyboard focus into the text field."""

        self._field.focus = True

    def set_error(self, message: str) -> None:
        """Show an inline validation error."""

        self.error_text = message

    def clear_error(self) -> None:
        """Clear the inline validation error."""

        self.error_text = ""

    # -- synchronisation ----------------------------------------------------
    def on_label(self, _instance: Any, value: str) -> None:
        """Fired when the label changes."""

        if hasattr(self, "_label_label"):
            self._label_label.text = value
            self._sync_label()

    def on_required(self, _instance: Any, value: bool) -> None:
        """Fired when the required flag changes."""

        if hasattr(self, "_required_label"):
            self._required_label.opacity = 1 if value else 0
            self._required_label.text = "*" if value else ""
            if hasattr(self, "_field"):
                self._field.required = value

    def on_text(self, _instance: Any, value: str) -> None:
        """Fired when the bound text changes."""

        if hasattr(self, "_field") and self._field.text != value:
            self._field.text = value

    def on_hint_text(self, _instance: Any, value: str) -> None:
        """Fired when the floating hint changes."""

        if hasattr(self, "_field"):
            for child in self._field.children:
                if isinstance(child, MDTextFieldHintText):
                    child.text = value
                    break

    def on_helper_text(self, _instance: Any, _value: str) -> None:
        """Fired when the helper text changes."""

        if hasattr(self, "_message_label"):
            self._sync_message()

    def on_error_text(self, _instance: Any, _value: str) -> None:
        """Fired when the error text changes."""

        if hasattr(self, "_field"):
            self._field.error = bool(self.error_text)
            self._sync_message()

    def _on_field_text(self, _instance: Any, value: str) -> None:
        if self.text != value:
            self.text = value

    def _sync_label(self) -> None:
        visible = bool(self.label)
        self._label_row.height = dp(_SZ.field_label_height) if visible else 0
        self._label_row.opacity = 1 if visible else 0

    def _sync_message(self) -> None:
        message = self.error_text or self.helper_text
        is_error = bool(self.error_text)
        self._message_label.text = message
        self._message_label.text_color = _rgba(_C.danger if is_error else _C.on_surface_muted)
        self._message_icon.opacity = 1 if is_error else 0
        self._message_icon.width = dp(14) if is_error else 0
        self._message_row.opacity = 1 if message else 0


# ---------------------------------------------------------------------------
# Data table
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class TableColumn:
    """Column definition for :class:`DokuDataTable`.

    :param key: Mapping key or object attribute to read from each row.
    :param title: Header label.
    :param width: Fixed width in dp.  ``None`` makes the column flexible.
    :param align: ``"left"``, ``"center"`` or ``"right"`` (right for money).
    :param formatter: Optional callable applied to the cell value, e.g.
        :func:`doku_ui.tokens.format_money` or ``tokens.format_date``.
    :param flex: Weight used by flexible columns (default 1.0).
    """

    key: str
    title: str
    width: int | None = None
    align: str = "left"
    formatter: Callable[[Any], str] | None = None
    flex: float = 1.0


class _DokuCell(MDLabel):
    """Single-line table cell with ellipsis and vertical centring."""

    def __init__(self, **kwargs: Any) -> None:
        kwargs.setdefault("theme_text_color", "Custom")
        kwargs.setdefault("theme_font_size", "Custom")
        kwargs.setdefault("valign", "middle")
        kwargs.setdefault("shorten", True)
        kwargs.setdefault("shorten_from", "right")
        kwargs.setdefault("max_lines", 1)
        kwargs.setdefault("padding", [dp(12), 0, dp(12), 0])
        super().__init__(**kwargs)
        self.bind(size=self._update_text_size, width=self._update_text_size)
        self._update_text_size()

    def _update_text_size(self, *_args: Any) -> None:
        self.text_size = (self.width, self.height)


class _DokuTableRow(MDBoxLayout, ButtonBehavior):
    """Clickable, striped table row with a hairline divider."""

    def __init__(
        self,
        *,
        row_height: int | float,
        background: str,
        hover_background: str,
        on_click: Callable[[], Any] | None = None,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "horizontal")
        kwargs.setdefault("size_hint_y", None)
        kwargs.setdefault("height", dp(row_height))
        kwargs.setdefault("padding", [dp(4), 0, dp(4), 0])
        kwargs.setdefault("spacing", 0)
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("md_bg_color", background)
        super().__init__(**kwargs)
        self._normal_bg = _rgba(background)
        self._hover_bg = _rgba(hover_background)
        self._on_click = on_click

        with self.canvas.after:
            self._divider_color = Color(rgba=_rgba("#E2E8F0B3"))
            self._divider = Line(width=1)
        self.bind(pos=self._update_divider, size=self._update_divider)
        self._update_divider()

    def _update_divider(self, *_args: Any) -> None:
        self._divider.points = [self.x, self.y, self.right, self.y]

    def on_press(self) -> None:
        """Highlight the row while pressed."""

        self.md_bg_color = self._hover_bg

    def on_release(self) -> None:
        """Restore the row colour and fire the row callback."""

        self.md_bg_color = self._normal_bg
        if callable(self._on_click):
            self._on_click()


class DokuDataTable(MDCard):
    """Scrollable data table with fixed/flexible columns and row selection.

    Constructor
    -----------
    ``DokuDataTable(columns=None, rows=None, row_height=44, striped=True,
      on_row_click=None, empty_icon="inbox-outline",
      empty_title="Nothing to show", empty_message="", **kwargs)``

    :param columns: List of :class:`TableColumn`, dictionaries or
        ``(key, title[, width])`` tuples.
    :param rows: List of mappings, sequences or objects.  Mapping rows are read
        by column key; objects by attribute; sequences by position.
    :param row_height: Row height in dp (clamped to the 44 dp touch target).
    :param striped: Alternate row backgrounds.
    :param on_row_click: ``callback(index, row)`` invoked when a row is
        released.  The widget also emits an ``on_row_select`` Kivy event with
        the same arguments.
    :param empty_icon: Icon for the built-in empty state.
    :param empty_title: Title for the empty state.
    :param empty_message: Message for the empty state.

    Sizing
    ------
    The table fills the height of its parent by default (``size_hint_y=1``).
    Give it an explicit ``height`` if it is placed inside a vertical box layout.
    The recommended parent is a screen body with generous padding.

    Column widths
    -------------
    Fixed ``width`` columns keep their size; columns without a width share the
    remaining space by ``flex``.  A trailing flexible column is usually the
    right choice for names/descriptions.

    Example
    -------
    ::

        DokuDataTable(
            columns=[
                TableColumn("number", "Invoice", width=150),
                TableColumn("customer", "Customer"),
                TableColumn("issued", "Issued", width=110,
                            formatter=tokens.format_date),
                TableColumn("total", "Total", width=130, align="right",
                            formatter=tokens.format_money),
                TableColumn("status", "Status", width=130),
            ],
            rows=invoices,
            on_row_click=lambda index, row: open_invoice(row["id"]),
        )
    """

    columns = ListProperty([])
    rows = ListProperty([])
    striped = BooleanProperty(True)
    row_height = NumericProperty(_SZ.table_row_height)
    on_row_click = ObjectProperty(None, allownone=True)
    empty_icon = StringProperty("inbox-outline")
    empty_title = StringProperty("Nothing to show")
    empty_message = StringProperty("")

    __events__ = ("on_row_select",)

    def __init__(
        self,
        columns: Sequence[Any] | None = None,
        rows: Sequence[Any] | None = None,
        *,
        row_height: int | float | None = None,
        striped: bool = True,
        on_row_click: Callable[[int, Any], Any] | None = None,
        empty_icon: str = "inbox-outline",
        empty_title: str = "Nothing to show",
        empty_message: str = "",
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "vertical")
        kwargs.setdefault("style", "elevated")
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("theme_line_color", "Custom")
        kwargs.setdefault("md_bg_color", _C.surface_0)
        kwargs.setdefault("line_color", _C.outline)
        kwargs.setdefault("line_width", 1)
        kwargs.setdefault("radius", [dp(_R.lg)] * 4)
        kwargs.setdefault("padding", [0, 0, 0, 0])
        kwargs.setdefault("spacing", 0)
        super().__init__(**kwargs)

        self._ready = False
        if columns is not None:
            self.columns = list(columns)
        if rows is not None:
            self.rows = list(rows)
        self.row_height = max(_SZ.touch_target_min, row_height or _SZ.table_row_height)
        self.striped = striped
        self.on_row_click = on_row_click
        self.empty_icon = empty_icon
        self.empty_title = empty_title
        self.empty_message = empty_message

        self._header = MDBoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(_SZ.table_header_height),
            padding=[dp(4), 0, dp(4), 0],
            spacing=0,
            theme_bg_color="Custom",
            md_bg_color=_C.table_header_bg,
            radius=[dp(_R.lg), dp(_R.lg), 0, 0],
        )
        self._scroll = MDScrollView(
            bar_width=dp(6),
            bar_margin=dp(2),
            bar_color=_rgba(_C.outline_strong),
            bar_inactive_color=_rgba(_C.surface_3),
            scroll_type=["bars", "content"],
            do_scroll_x=False,
        )
        self._content = MDBoxLayout(
            orientation="vertical",
            size_hint_y=None,
            size_hint_x=1,
            adaptive_height=True,
            spacing=0,
            padding=[0, 0, dp(6), 0],
        )
        self._scroll.add_widget(self._content)
        super().add_widget(self._header)
        super().add_widget(self._scroll)

        self._ready = True
        self._rebuild()

    # -- properties ---------------------------------------------------------
    def on_columns(self, _instance: Any, _value: Any) -> None:
        """Fired when column definitions change."""

        if getattr(self, "_ready", False):
            self._rebuild()

    def on_rows(self, _instance: Any, _value: Any) -> None:
        """Fired when row data changes."""

        if getattr(self, "_ready", False):
            self._rebuild()

    def on_striped(self, _instance: Any, _value: bool) -> None:
        """Fired when striping changes."""

        if getattr(self, "_ready", False):
            self._rebuild()

    # -- public API ---------------------------------------------------------
    def set_rows(self, rows: Iterable[Any]) -> None:
        """Replace all rows (reassigning the property triggers a rebuild)."""

        self.rows = list(rows)

    def set_columns(self, columns: Iterable[Any]) -> None:
        """Replace all column definitions."""

        self.columns = list(columns)

    def refresh(self) -> None:
        """Rebuild the header and body from the current properties."""

        self._rebuild()

    def on_row_select(self, *_args: Any) -> None:
        """Event emitted with ``(index, row)`` when a row is released."""

    # -- construction -------------------------------------------------------
    def _normalised_columns(self) -> list[TableColumn]:
        return [_normalise_column(column, index) for index, column in enumerate(self.columns)]

    def _rebuild(self) -> None:
        if not getattr(self, "_ready", False):
            return
        self._header.clear_widgets()
        self._content.clear_widgets()
        columns = self._normalised_columns()

        for column in columns:
            self._header.add_widget(self._make_cell(column, is_header=True))

        if not self.rows:
            self._content.add_widget(
                DokuEmptyState(
                    icon=self.empty_icon,
                    title=self.empty_title,
                    message=self.empty_message,
                    compact=True,
                    adaptive_height=False,
                    size_hint_y=None,
                    height=dp(240),
                )
            )
            return

        for index, row in enumerate(self.rows):
            normal_bg = _C.surface_0
            if self.striped and index % 2 == 1:
                normal_bg = _C.table_row_alt
            row_widget = _DokuTableRow(
                row_height=self.row_height,
                background=normal_bg,
                hover_background=_C.table_row_hover,
                on_click=lambda i=index, data=row: self._emit_row(i, data),
            )
            for column in columns:
                row_widget.add_widget(self._make_cell(column, row=row, index=index))
            self._content.add_widget(row_widget)

    def _make_cell(
        self,
        column: TableColumn,
        *,
        is_header: bool = False,
        row: Any = None,
        index: int = 0,
    ) -> MDLabel:
        if is_header:
            text = column.title
            bold = True
            color = _C.on_surface_muted
            size = _T.caption.size
        else:
            text = _display_value(row, column, index)
            bold = False
            color = _C.on_surface
            size = _T.body_small.size

        cell = _DokuCell(
            text=text,
            bold=bold,
            halign=column.align,
            text_color=_rgba(color),
            font_size=dp(size),
        )
        if column.width:
            cell.size_hint_x = None
            cell.width = dp(column.width)
        else:
            cell.size_hint_x = max(0.1, column.flex)
        return cell

    def _emit_row(self, index: int, row: Any) -> None:
        if callable(self.on_row_click):
            self.on_row_click(index, row)
        self.dispatch("on_row_select", index, row)


def _normalise_column(column: Any, index: int) -> TableColumn:
    if isinstance(column, TableColumn):
        return column
    if isinstance(column, str):
        return TableColumn(column, column.replace("_", " ").title())
    if isinstance(column, Mapping):
        key = str(column.get("key", f"column_{index}"))
        title = str(column.get("title") or key.replace("_", " ").title())
        align = str(column.get("align", "left")).lower()
        if align not in {"left", "center", "right"}:
            align = "left"
        formatter = column.get("formatter")
        return TableColumn(
            key=key,
            title=title,
            width=int(column["width"]) if column.get("width") else None,
            align=align,
            formatter=formatter if callable(formatter) else None,
            flex=float(column.get("flex", 1.0)),
        )
    if isinstance(column, (tuple, list)) and column:
        key = str(column[0])
        title = str(column[1]) if len(column) > 1 else key.replace("_", " ").title()
        width = int(column[2]) if len(column) > 2 and column[2] else None
        align = str(column[3]).lower() if len(column) > 3 else "left"
        formatter = column[4] if len(column) > 4 and callable(column[4]) else None
        return TableColumn(key, title, width, align, formatter)
    return TableColumn(str(column), str(column))


def _display_value(row: Any, column: TableColumn, index: int) -> str:
    value: Any = ""
    try:
        if isinstance(row, Mapping):
            value = row.get(column.key, "")
        elif isinstance(row, (list, tuple)):
            value = row[index] if index < len(row) else ""
        else:
            value = getattr(row, column.key, "")
    except Exception:  # pragma: no cover - defensive for exotic row objects
        value = ""

    if column.formatter is not None:
        try:
            return str(column.formatter(value))
        except Exception:
            return str(value) if value is not None else ""
    if value is None:
        return ""
    return str(value)


# ---------------------------------------------------------------------------
# Metric tile
# ---------------------------------------------------------------------------


class DokuMetricTile(MDCard):
    """Dashboard metric with a big value, optional icon and trend delta.

    Constructor
    -----------
    ``DokuMetricTile(label="", value="", delta=None, trend="auto",
      caption="", icon=None, positive_is_good=True, **kwargs)``

    :param label: Metric name (rendered uppercase as a small overline).
    :param value: Pre-formatted value, e.g. ``tokens.format_money(total)``.
    :param delta: Optional change text such as ``"+12.4%"``.  A leading ``+``
        or ``-`` is used to infer the trend when ``trend="auto"``.
    :param trend: ``"auto"``, ``"up"``, ``"down"`` or ``"flat"``.
    :param caption: Optional context, e.g. ``"vs last month"``.
    :param icon: Optional Material icon name shown top-right.
    :param positive_is_good: For metrics where an increase is undesirable
        (overdue invoices), set ``False`` to colour increases as danger.
    """

    label = StringProperty("")
    value = StringProperty("")
    delta = StringProperty("")
    trend = StringProperty("auto")
    caption = StringProperty("")
    icon = StringProperty("")

    def __init__(
        self,
        label: str = "",
        value: Any = "",
        delta: str | None = None,
        trend: str = "auto",
        caption: str = "",
        icon: str | None = None,
        positive_is_good: bool = True,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "vertical")
        kwargs.setdefault("style", "elevated")
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("md_bg_color", _C.surface_0)
        kwargs.setdefault("radius", [dp(_R.lg)] * 4)
        kwargs.setdefault("padding", [dp(_SZ.card_padding)] * 4)
        kwargs.setdefault("spacing", dp(_SP.xs))
        # Enable adaptive height after the children exist: KivyMD builds the
        # ripple FBO from ``self.size`` during ``__init__``.
        adaptive_height = bool(kwargs.pop("adaptive_height", True))
        kwargs.pop("adaptive_size", None)
        kwargs.setdefault("size_hint", (1, None))
        kwargs.setdefault("height", dp(132))
        super().__init__(**kwargs)
        self._adaptive_height = adaptive_height

        self.positive_is_good = positive_is_good
        self._root = MDBoxLayout(
            orientation="vertical",
            spacing=dp(_SP.xs),
            adaptive_height=True,
            size_hint_y=None,
        )
        super().add_widget(self._root)

        self._label = _label(
            label.upper(),
            size=_T.overline.size,
            bold=True,
            color=_C.on_surface_muted,
            height=dp(16),
            size_hint_x=1,
            shorten=True,
            shorten_from="right",
            max_lines=1,
        )
        self._icon = _icon(icon or "", size=20, color=_C.primary)
        self._icon.opacity = 1 if icon else 0
        self._icon.width = dp(20) if icon else 0

        self._header = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.sm),
            size_hint_y=None,
            height=dp(16),
        )
        self._header.add_widget(self._label)
        self._header.add_widget(self._icon)

        self._value = _label(
            str(value),
            size=32,
            bold=True,
            color=_C.on_surface,
            height=dp(40),
            size_hint_x=1,
            shorten=True,
            shorten_from="right",
            max_lines=1,
        )

        self._delta_icon = _icon("trending-neutral", size=16, color=_C.on_surface_subtle)
        self._delta_label = _label(
            delta or "",
            size=_T.caption.size,
            bold=True,
            color=_C.on_surface_muted,
            height=dp(18),
            size_hint_x=None,
            adaptive_height=False,
        )
        self._delta_label.width = dp(60)
        self._caption = _label(
            caption,
            size=_T.caption.size,
            color=_C.on_surface_subtle,
            height=dp(18),
            size_hint_x=1,
            shorten=True,
            shorten_from="right",
            max_lines=1,
        )
        self._delta_row = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.xs),
            size_hint_y=None,
            height=dp(18),
        )
        self._delta_row.add_widget(self._delta_icon)
        self._delta_row.add_widget(self._delta_label)
        self._delta_row.add_widget(self._caption)

        self._root.add_widget(self._header)
        self._root.add_widget(self._value)
        self._root.add_widget(self._delta_row)

        self.label = label
        self.value = str(value)
        self.delta = delta or ""
        self.trend = trend
        self.caption = caption
        self.icon = icon or ""
        self._sync_all()

        if self._adaptive_height:
            self.size_hint_y = None
            self.adaptive_height = True

    def on_label(self, _instance: Any, value: str) -> None:
        """Fired when the label changes."""

        if hasattr(self, "_label"):
            self._label.text = value.upper()

    def on_value(self, _instance: Any, value: str) -> None:
        """Fired when the value changes."""

        if hasattr(self, "_value"):
            self._value.text = value

    def on_delta(self, _instance: Any, _value: str) -> None:
        """Fired when the delta changes."""

        if hasattr(self, "_delta_label"):
            self._sync_delta()

    def on_trend(self, _instance: Any, _value: str) -> None:
        """Fired when the trend changes."""

        if hasattr(self, "_delta_label"):
            self._sync_delta()

    def on_caption(self, _instance: Any, value: str) -> None:
        """Fired when the caption changes."""

        if hasattr(self, "_caption"):
            self._caption.text = value

    def on_icon(self, _instance: Any, value: str) -> None:
        """Fired when the icon changes."""

        if hasattr(self, "_icon"):
            self._icon.icon = value
            self._icon.opacity = 1 if value else 0
            self._icon.width = dp(20) if value else 0

    def _resolve_trend(self) -> str:
        requested = (self.trend or "auto").strip().lower()
        if requested in {"up", "down", "flat"}:
            return requested
        delta = self.delta.strip()
        if delta.startswith("+"):
            return "up"
        if delta.startswith("-") or delta.startswith("âˆ’"):
            return "down"
        return "flat"

    def _sync_delta(self) -> None:
        delta = self.delta.strip()
        if not delta:
            self._delta_row.height = 0
            self._delta_row.opacity = 0
            return
        self._delta_row.height = dp(18)
        self._delta_row.opacity = 1
        trend = self._resolve_trend()
        self._delta_label.text = delta
        if trend == "up":
            self._delta_icon.icon = "trending-up"
            success = self.positive_is_good
            color = _C.success if success else _C.danger
        elif trend == "down":
            self._delta_icon.icon = "trending-down"
            success = not self.positive_is_good
            color = _C.success if success else _C.danger
        else:
            self._delta_icon.icon = "trending-neutral"
            color = _C.on_surface_subtle
        self._delta_icon.icon_color = _rgba(color)
        self._delta_label.text_color = _rgba(color)

    def _sync_all(self) -> None:
        self._label.text = self.label.upper()
        self._value.text = self.value
        self._caption.text = self.caption
        self._sync_delta()


# ---------------------------------------------------------------------------
# Toast
# ---------------------------------------------------------------------------


class DokuToast(MDCard):
    """Transient status message anchored to the bottom of the window.

    Constructor
    -----------
    ``DokuToast(message="", kind="info", action_text="", on_action=None,
      duration=4.0, closable=True, **kwargs)``

    :param message: Plain-language message (avoid raw exception text).
    :param kind: ``"info"``, ``"success"``, ``"warning"`` or ``"error"``.  Each
        kind has its own icon *and* text colour, so the tone is never conveyed
        by colour alone.
    :param action_text: Optional action label, e.g. ``"Undo"``.
    :param on_action: Callback invoked by the action button.
    :param duration: Seconds before auto-dismissal (default 4).  Set to ``0`` to
        keep the toast until it is dismissed.
    :param closable: Show a close button so the toast can be dismissed early.

    Prefer the classmethod :meth:`show`::

        DokuToast.show("Invoice saved", kind="success")
        DokuToast.show("Could not save invoice", kind="error",
                       action_text="Retry", on_action=retry)

    The toast slides up from the bottom edge and fades in over 220 ms.  Only one
    toast is kept on screen at a time; showing a new toast dismisses the previous
    one.  Action and close controls are 44 dp touch targets.
    """

    message = StringProperty("")
    kind = StringProperty("info")
    action_text = StringProperty("")
    on_action = ObjectProperty(None, allownone=True)

    _active: ClassVar[DokuToast | None] = None

    def __init__(
        self,
        message: str = "",
        kind: str = "info",
        action_text: str = "",
        on_action: Callable[..., Any] | None = None,
        duration: float = 4.0,
        closable: bool = True,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("orientation", "horizontal")
        kwargs.setdefault("style", "elevated")
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("theme_elevation_level", "Custom")
        kwargs.setdefault("elevation_level", tokens.ELEVATION["dialog"])
        kwargs.setdefault("radius", [dp(_R.md)] * 4)
        kwargs.setdefault("padding", [dp(_SP.lg), dp(_SP.sm), dp(_SP.sm), dp(_SP.sm)])
        kwargs.setdefault("spacing", dp(_SP.sm))
        kwargs.setdefault("size_hint", (None, None))
        kwargs.setdefault("width", self._target_width())
        kwargs.setdefault("height", dp(_SZ.toast_min_height + 8))
        kwargs.setdefault("pos_hint", {"center_x": 0.5})
        kwargs.setdefault("ripple_behavior", False)
        super().__init__(**kwargs)

        self.message = message
        self.kind = kind
        self.action_text = action_text
        self.on_action = on_action
        self.duration = duration
        self._closable = closable
        self._dismiss_event: Any = None
        self._closing = False

        background, foreground = _TOAST_STYLES.get(kind, _TOAST_STYLES["info"])
        self.md_bg_color = _rgba(background)
        self._foreground = foreground

        self._status_icon = _icon(
            self._icon_for(kind),
            size=20,
            color=foreground,
            size_hint=(None, None),
            pos_hint={"center_y": 0.5},
        )
        self._status_icon.size = (dp(20), dp(20))
        self._status_icon.bind(size=lambda inst, value: setattr(inst, "size", value))
        self._text = _label(
            message,
            size=_T.body_small.size,
            color=foreground,
            halign="left",
            valign="middle",
            height=dp(_SZ.toast_min_height - 12),
            size_hint_x=1,
            shorten=True,
            shorten_from="right",
            max_lines=2,
        )
        self._text.pos_hint = {"center_y": 0.5}
        self.add_widget(self._status_icon)
        self.add_widget(self._text)

        if action_text:
            self._action = _button(
                action_text,
                style="text",
                foreground=foreground,
                height=_SZ.touch_target_min,
                on_release=self._action_pressed,
            )
            self._action.pos_hint = {"center_y": 0.5}
            self.add_widget(self._action)
        else:
            self._action = None

        if closable:
            self._close = MDIconButton(
                icon="close",
                theme_icon_color="Custom",
                icon_color=_rgba(foreground),
                size_hint=(None, None),
                size=(dp(_SZ.touch_target_min), dp(_SZ.touch_target_min)),
                pos_hint={"center_y": 0.5},
            )
            self._close.bind(on_release=lambda *_: self.dismiss())
            self.add_widget(self._close)
        else:
            self._close = None

        self.bind(width=self._sync_width)

    # -- presentation -------------------------------------------------------
    @staticmethod
    def _icon_for(kind: str) -> str:
        return {
            "info": "information-outline",
            "success": "check-circle-outline",
            "warning": "alert-outline",
            "error": "alert-circle-outline",
        }.get(kind, "information-outline")

    def on_kind(self, _instance: Any, value: str) -> None:
        """Fired when the tone changes."""

        if not hasattr(self, "_status_icon"):
            return
        background, foreground = _TOAST_STYLES.get(value, _TOAST_STYLES["info"])
        self.md_bg_color = _rgba(background)
        self._foreground = foreground
        self._status_icon.icon = self._icon_for(value)
        self._status_icon.icon_color = _rgba(foreground)
        self._text.text_color = _rgba(foreground)
        if self._action is not None:
            for child in self._action.children:
                if isinstance(child, MDButtonText):
                    child.text_color = _rgba(foreground)
        if self._close is not None:
            self._close.icon_color = _rgba(foreground)

    def on_message(self, _instance: Any, value: str) -> None:
        """Fired when the message changes."""

        if hasattr(self, "_text"):
            self._text.text = value

    @classmethod
    def show(
        cls,
        message: str,
        kind: str = "info",
        *,
        action_text: str = "",
        on_action: Callable[..., Any] | None = None,
        duration: float = 4.0,
        closable: bool = True,
    ) -> DokuToast:
        """Create, open and return a toast."""

        toast = cls(
            message=message,
            kind=kind,
            action_text=action_text,
            on_action=on_action,
            duration=duration,
            closable=closable,
        )
        toast.open()
        return toast

    def open(self) -> DokuToast:  # type: ignore[override]
        """Show the toast, replacing any toast already on screen."""

        if DokuToast._active is not None and DokuToast._active is not self:
            try:
                DokuToast._active.dismiss()
            except Exception:
                pass
        DokuToast._active = self
        self._closing = False
        self.opacity = 0
        self.y = -self.height
        Window.add_widget(self)
        Animation(opacity=1, y=dp(_SP.xl), d=0.22, t="out_quad").start(self)
        if self.duration:
            self._dismiss_event = Clock.schedule_once(
                lambda *_: self.dismiss(), self.duration + 0.22
            )
        return self

    def dismiss(self, *args: Any) -> None:  # type: ignore[override]
        """Dismiss the toast and clear the active reference."""

        if self._dismiss_event is not None:
            self._dismiss_event.cancel()
            self._dismiss_event = None
        if self._closing:
            return
        self._closing = True
        if DokuToast._active is self:
            DokuToast._active = None
        animation = Animation(opacity=0, y=-self.height, d=0.16, t="in_quad")
        animation.bind(on_complete=lambda *_: self._detach())
        animation.start(self)

    def _detach(self) -> None:
        if self.parent is not None:
            self.parent.remove_widget(self)

    def _action_pressed(self, *_args: Any) -> None:
        if callable(self.on_action):
            self.on_action()
        self.dismiss()

    @staticmethod
    def _target_width() -> float:
        return min(Window.width - dp(48), dp(560))

    def _sync_width(self, *_args: Any) -> None:
        if not self._closing:
            self.width = self._target_width()


# ---------------------------------------------------------------------------
# Confirmation dialog
# ---------------------------------------------------------------------------


class DokuConfirmDialog(MDDialog):
    """Confirmation dialog with cancel/confirm actions and a destructive mode.

    Constructor
    -----------
    ``DokuConfirmDialog(title="", message="", confirm_text="Confirm",
      cancel_text="Cancel", destructive=False, on_confirm=None,
      on_cancel=None, **kwargs)``

    :param title: Short question, e.g. ``"Delete this draft?"``.
    :param message: Consequence in plain language.  Say what happens, not
        "Are you sure?".
    :param confirm_text: Verb-led label, e.g. ``"Delete draft"``.
    :param cancel_text: Defaults to ``"Cancel"``.
    :param destructive: Use danger styling and an alert icon.
    :param on_confirm: Called after the dialog closes when confirmed.
    :param on_cancel: Called after the dialog closes when cancelled.

    The dialog is capped at 560 dp wide by KivyMD and its buttons are 44 dp
    tall.  Use :meth:`open` to show it.
    """

    title = StringProperty("")
    message = StringProperty("")
    confirm_text = StringProperty("Confirm")
    cancel_text = StringProperty("Cancel")
    destructive = BooleanProperty(False)
    on_confirm = ObjectProperty(None, allownone=True)
    on_cancel = ObjectProperty(None, allownone=True)

    def __init__(
        self,
        title: str = "",
        message: str = "",
        confirm_text: str = "Confirm",
        cancel_text: str = "Cancel",
        destructive: bool = False,
        on_confirm: Callable[..., Any] | None = None,
        on_cancel: Callable[..., Any] | None = None,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("md_bg_color", _C.surface_0)
        kwargs.setdefault("radius", [dp(_R.lg)] * 4)
        kwargs.setdefault("scrim_color", _rgba(_C.scrim))
        super().__init__(**kwargs)

        self.title = title
        self.message = message
        self.confirm_text = confirm_text
        self.cancel_text = cancel_text
        self.destructive = destructive
        self.on_confirm = on_confirm
        self.on_cancel = on_cancel

        accent = _C.danger if destructive else _C.primary
        self._icon = MDDialogIcon(
            icon="alert-octagon" if destructive else "help-circle-outline",
            theme_icon_color="Custom",
            icon_color=_rgba(accent),
        )
        self._headline = MDDialogHeadlineText(
            text=title,
            theme_text_color="Custom",
            text_color=_rgba(_C.on_surface),
            theme_font_size="Custom",
            font_size=dp(_T.subtitle.size),
        )
        self._supporting = MDDialogSupportingText(
            text=message,
            theme_text_color="Custom",
            text_color=_rgba(_C.on_surface_muted),
            theme_font_size="Custom",
            font_size=dp(_T.body.size),
        )
        self._cancel = _button(
            cancel_text,
            style="text",
            foreground=_C.primary if not destructive else _C.danger,
            on_release=lambda *_: self._cancel_pressed(),
        )
        self._confirm = _button(
            confirm_text,
            style="filled",
            background=accent,
            foreground=_C.on_primary,
            icon="trash-can-outline" if destructive else "check",
            on_release=lambda *_: self._confirm_pressed(),
        )
        self._buttons = MDDialogButtonContainer(
            Widget(size_hint_x=1, size_hint_y=None, height=dp(1)),
            self._cancel,
            self._confirm,
            orientation="horizontal",
            spacing=dp(_SP.sm),
            padding=[dp(8), dp(4), dp(24), dp(24)],
            size_hint_y=None,
            height=dp(_SZ.button_height + _SP.xl + _SP.xs),
        )
        self.add_widget(self._icon)
        self.add_widget(self._headline)
        self.add_widget(self._supporting)
        self.add_widget(self._buttons)

    def _confirm_pressed(self) -> None:
        self.dismiss()
        if callable(self.on_confirm):
            self.on_confirm()

    def _cancel_pressed(self) -> None:
        self.dismiss()
        if callable(self.on_cancel):
            self.on_cancel()

    def show(self) -> None:
        """Alias for :meth:`open`."""

        self.open()


# ---------------------------------------------------------------------------
# Loading overlay
# ---------------------------------------------------------------------------


class DokuLoadingOverlay(MDFloatLayout):
    """Dimmed overlay with a centred spinner and optional status message.

    Constructor
    -----------
    ``DokuLoadingOverlay(text="Loadingâ€¦", active=True, **kwargs)``

    :param text: Short present-participle message, e.g. ``"Loading invoicesâ€¦"``.
    :param active: Whether the overlay starts visible.  Toggle via
        ``show()``/``hide()`` or the ``active`` property.

    Place the overlay as the last child of a ``FloatLayout``/``MDFloatLayout``
    that covers the region to block.  It consumes touches while active so the
    underlying screen cannot be edited during a save.
    """

    text = StringProperty("Loadingâ€¦")
    active = BooleanProperty(True)

    def __init__(
        self,
        text: str = "Loadingâ€¦",
        active: bool = True,
        **kwargs: Any,
    ) -> None:
        kwargs.setdefault("theme_bg_color", "Custom")
        kwargs.setdefault("md_bg_color", _rgba(_C.scrim))
        kwargs.setdefault("size_hint", (1, 1))
        super().__init__(**kwargs)

        self._panel = MDCard(
            orientation="vertical",
            style="filled",
            theme_bg_color="Custom",
            md_bg_color=_C.surface_0,
            radius=[dp(_R.lg)] * 4,
            padding=[dp(_SP.xl)] * 4,
            spacing=dp(_SP.md),
            size_hint=(None, None),
            width=dp(320),
            height=dp(168),
            pos_hint={"center_x": 0.5, "center_y": 0.5},
        )
        self._spinner = MDCircularProgressIndicator(
            size_hint=(None, None),
            size=(dp(40), dp(40)),
            line_width=dp(3),
            color=_rgba(_C.primary),
            pos_hint={"center_x": 0.5},
        )
        self._label = _label(
            text,
            size=_T.body.size,
            color=_C.on_surface_muted,
            halign="center",
            adaptive_height=True,
            size_hint_x=1,
        )
        self._panel.add_widget(self._spinner)
        self._panel.add_widget(self._label)
        self.add_widget(self._panel)

        self.text = text
        self.active = active
        self._apply_active(animate=False)

    def on_text(self, _instance: Any, value: str) -> None:
        """Fired when the loading message changes."""

        if hasattr(self, "_label"):
            self._label.text = value

    def on_active(self, _instance: Any, value: bool) -> None:
        """Fired when visibility changes."""

        if hasattr(self, "_panel"):
            self._apply_active(animate=True)

    def _apply_active(self, *, animate: bool) -> None:
        target = 1 if self.active else 0
        self.disabled = not self.active
        self._spinner.active = self.active
        if animate and self.opacity != target:
            Animation(opacity=target, d=0.15).start(self)
        else:
            self.opacity = target

    def show(self, text: str | None = None) -> None:
        """Show the overlay, optionally updating its message."""

        if text is not None:
            self.text = text
        self.active = True

    def hide(self) -> None:
        """Hide the overlay and stop the spinner."""

        self.active = False

    def on_touch_down(self, touch: Any) -> bool:
        """Block touches from reaching the screen underneath while active."""

        if self.active and self.collide_point(*touch.pos):
            return True
        return super().on_touch_down(touch)

    def on_touch_move(self, touch: Any) -> bool:
        """Block drag gestures while active."""

        if self.active and self.collide_point(*touch.pos):
            return True
        return super().on_touch_move(touch)


# ---------------------------------------------------------------------------
# KV registration
# ---------------------------------------------------------------------------

try:  # pragma: no cover - registration is a side effect, not test logic
    from kivy.factory import Factory

    for _name, _cls in {
        "DokuScreenHeader": DokuScreenHeader,
        "DokuCard": DokuCard,
        "DokuStatusChip": DokuStatusChip,
        "DokuEmptyState": DokuEmptyState,
        "DokuFormField": DokuFormField,
        "DokuDataTable": DokuDataTable,
        "DokuMetricTile": DokuMetricTile,
        "DokuToast": DokuToast,
        "DokuConfirmDialog": DokuConfirmDialog,
        "DokuLoadingOverlay": DokuLoadingOverlay,
    }.items():
        try:
            Factory.register(_name, cls=_cls)
        except Exception:
            pass
except Exception:  # pragma: no cover
    pass

