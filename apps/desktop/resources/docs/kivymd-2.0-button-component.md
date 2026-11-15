# KivyMD 2.0 — Button component (saved reference)

Source: <https://kivymd.readthedocs.io/en/latest/components/button/>

See also: [Material Design spec, Buttons](https://m3.material.io/components/all-buttons)

Buttons allow users to take actions, and make choices, with a single tap. When choosing the right button for a given action, consider the level of emphasis each button type provides.

KivyMD 2.0 provides the following button classes:

1. Elevated button — `MDButton(style="elevated")`
2. Filled button — `MDButton(style="filled")`
3. Filled tonal button — `MDButton(style="tonal")`
4. Outlined button — `MDButton(style="outlined")`
5. Text button — `MDButton(style="text")`
6. Icon button — `MDIconButton` (styles: `standard`, `filled`, `tonal`, `outlined`)
7. Segmented button
8. Floating action button (FAB) — `MDFabButton` (styles: `standard`, `small`, `large`; `color_map`: `surface`, `secondary`, `tertiary`)
9. Extended FAB — `MDExtendedFabButton` + `MDExtendedFabButtonIcon` + `MDExtendedFabButtonText`
10. iOS button style — `IOSButton` (2.0.1+)

## Common buttons

```
MDButton:
    style: "elevated"

    MDButtonIcon:
        icon: "plus"

    MDButtonText:
        text: "Elevated"
```

Common buttons can contain an icon or be without an icon:

```
MDButton:
    style: "elevated"
    text: "Elevated"
```

Styles one-liners: `"elevated"`, `"filled"`, `"tonal"`, `"outlined"`, `"text"`.

## Customization of buttons

### Text positioning and button size

```
MDButton:
    style: "tonal"
    theme_width: "Custom"
    height: "56dp"
    size_hint_x: .5

    MDButtonIcon:
        x: text.x - (self.width + dp(10))
        icon: "plus"

    MDButtonText:
        id: text
        text: "Tonal"
        pos_hint: {"center_x": .5, "center_y": .5}
```

### Font of the button text

```
MDButton:
    style: "filled"

    MDButtonText:
        text: "Filled"
        font_style: "Title"
```

### Custom button color

```
MDButton:
    style: "elevated"
    theme_shadow_color: "Custom"
    shadow_color: "red"

    MDButtonIcon:
        theme_icon_color: "Custom"
        icon_color: "green"

    MDButtonText:
        text: "Elevated"
        theme_text_color: "Custom"
        text_color: "red"
```

## Icon buttons

Use icon buttons when a compact button is required, such as in a toolbar or image list.

```
MDIconButton:
    icon: "heart-outline"
    style: "standard"   # or filled / tonal / outlined
```

Custom icon size / color:

```
MDIconButton:
    icon: "heart-outline"
    style: "tonal"
    theme_font_size: "Custom"
    font_size: "48sp"
    radius: [self.height / 2,]
    size_hint: None, None
    size: "84dp", "84dp"
```

## FAB buttons

The FAB represents the most important action on a screen.

```
MDFabButton:
    icon: "pencil-outline"
    style: "standard"   # standard / small / large
    color_map: "secondary"   # surface / secondary / tertiary
```

## Extended FAB

```
MDExtendedFabButton:
    MDExtendedFabButtonIcon:
        icon: "pencil-outline"
    MDExtendedFabButtonText:
        text: "Compose"
```

## API notes (kivymd.uix.button.button)

- `MDButton.style` — OptionProperty: 'filled', 'elevated', 'outlined', 'tonal', 'text' (default 'elevated').
- `MDButton.radius` — VariableListProperty, default [dp(20), ...].
- `MDButton` fires `on_press` / `on_release` (ButtonBehavior).
- `md_bg_color` — ColorProperty (color or hex string) — used by Doku's NavItem highlight.
- `MDButtonText` — the text child; supports `font_style`, `theme_text_color`, `text_color`.
- `MDButtonIcon` — the icon child (`icon` is an MDIcon codepoint name).
- `MDIconButton.style` — 'standard', 'filled', 'tonal', 'outlined' (default 'standard').

## API break (1.2.0 → 2.0.0)

```
# 1.2.0                              # 2.0.0
MDFloatingActionButton:              MDFabButton:
    icon: "plus"                         icon: "plus"
MDRoundFlatButton:                   MDButton:
    text: "Outlined"                     style: "outlined"
                                         MDButtonText:
                                             text: "Outlined"
```

*`MDFloatingActionButtonSpeedDial` type buttons were removed in version 2.0.0.*

*Condensed from the official documentation for offline reference.*
