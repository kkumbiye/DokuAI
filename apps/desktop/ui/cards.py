"""Composite cards for workspace dashboards.

Both cards build on the approved design-system card (:class:`DokuCard`), so
radius, padding and colour stay defined in one place.  They contain no
fetching logic: a screen passes in already-fetched rows.

Row shape is a mapping with ``title`` and optional ``meta``::

    {"title": "A4 Copy Paper", "meta": "2 / 10"}

A card with no rows shows its ``empty_text`` instead.  An optional action
button lets the card hand the user to the workspace that owns the data.
Row buttons say "Mark read" by default; pass ``row_action_text`` to rename them.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping
from typing import Any

from kivy.metrics import dp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.label import MDIcon, MDLabel

from doku_ui import tokens
from doku_ui.components import DokuCard
from doku_ui.theme import MONO_FONT_NAME

__all__ = ["AlertCard", "ListCard"]

_C = tokens.COLORS
_T = tokens.TYPE
_SP = tokens.SPACING

_TONE_COLORS = {
    "info": _C.info,
    "success": _C.success,
    "warning": _C.warning,
    "danger": _C.danger,
}


def _text(
    text: str,
    *,
    size: int,
    color: str,
    bold: bool = False,
    mono: bool = False,
    shorten: bool = False,
    width: float | None = None,
) -> MDLabel:
    """A single-line label; KivyMD needs ``theme_font_size`` set explicitly."""
    label = MDLabel(
        text=text,
        bold=bold,
        theme_text_color="Custom",
        text_color=color,
        theme_font_size="Custom",
        font_size=dp(size),
        size_hint_y=None,
        height=dp(size * 1.6),
        shorten=shorten,
        shorten_from="right",
        max_lines=1,
    )
    if mono:
        label.font_name = MONO_FONT_NAME
    if width is None:
        label.size_hint_x = 1
        label.bind(width=lambda inst, value: setattr(inst, "text_size", (value, None)))
    else:
        label.size_hint_x = None
        label.width = dp(width)
        label.text_size = (label.width, None)
    return label


def _row(
    item: Mapping[str, Any],
    on_row_action: Callable[[Mapping[str, Any]], None] | None = None,
    action_text: str = "Mark read",
) -> MDBoxLayout:
    box = MDBoxLayout(
        orientation="horizontal",
        spacing=dp(_SP.sm),
        size_hint_y=None,
        height=dp(24),
    )
    box.add_widget(
        _text(
            str(item.get("title") or ""),
            size=_T.body.size,
            color=_C.on_surface,
            shorten=True,
        )
    )
    meta = str(item.get("meta") or "")
    if meta:
        box.add_widget(
            _text(
                meta,
                size=_T.mono.size,
                color=_C.on_surface_muted,
                mono=True,
                shorten=True,
                width=132,
            )
        )
    if on_row_action is not None:
        button = MDButton(
            style="text",
            size_hint_y=None,
            height=dp(22),
            on_release=lambda *_: on_row_action(item),
        )
        button.add_widget(MDButtonText(text=action_text))
        box.add_widget(button)
    return box


class _ItemCard(DokuCard):
    """Card body: optional header widget, then rows or an empty message."""

    def __init__(
        self,
        *,
        title: str,
        header: Any = None,
        items: Iterable[Mapping[str, Any]] | None = None,
        empty_text: str = "Nothing to show.",
        action_text: str = "",
        on_action: Callable[[], None] | None = None,
        on_row_action: Callable[[Mapping[str, Any]], None] | None = None,
        row_action_text: str = "Mark read",
        **kwargs: Any,
    ) -> None:
        super().__init__(title=title, **kwargs)
        if header is not None:
            self.add_content(header)
        self._rows = MDBoxLayout(
            orientation="vertical",
            spacing=dp(_SP.xs),
            adaptive_height=True,
            size_hint_y=None,
        )
        self.add_content(self._rows)
        if action_text and on_action is not None:
            button = MDButton(style="text", on_release=lambda *_: on_action())
            button.add_widget(MDButtonText(text=action_text))
            self.add_action(button)
        self._on_row_action = on_row_action
        self._row_action_text = row_action_text
        self.set_items(items or [], empty_text=empty_text)

    def set_items(
        self,
        items: Iterable[Mapping[str, Any]],
        *,
        empty_text: str = "Nothing to show.",
    ) -> None:
        rows = list(items)
        self._rows.clear_widgets()
        if not rows:
            self._rows.add_widget(
                _text(empty_text, size=_T.body.size, color=_C.on_surface_muted)
            )
            return
        for item in rows:
            self._rows.add_widget(_row(item, self._on_row_action, self._row_action_text))


class ListCard(_ItemCard):
    """A titled list of short rows (queue, tasks, approvals)."""


class AlertCard(_ItemCard):
    """A list card with a tone-coloured icon and one line of context."""

    def __init__(
        self,
        *,
        title: str,
        message: str = "",
        tone: str = "warning",
        **kwargs: Any,
    ) -> None:
        color = _TONE_COLORS.get(tone, _C.warning)
        header = MDBoxLayout(
            orientation="horizontal",
            spacing=dp(_SP.sm),
            size_hint_y=None,
            height=dp(22),
        )
        header.add_widget(
            MDIcon(
                icon="alert-outline" if tone in {"warning", "danger"} else "information-outline",
                theme_icon_color="Custom",
                icon_color=color,
                theme_font_size="Custom",
                font_size=dp(16),
                size_hint_x=None,
                width=dp(20),
            )
        )
        if message:
            header.add_widget(
                _text(
                    message,
                    size=_T.caption.size,
                    color=_C.on_surface_muted,
                    shorten=True,
                )
            )
        super().__init__(title=title, header=header if message else None, **kwargs)
