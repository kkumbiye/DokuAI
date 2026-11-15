# Doku Desktop — Resources

Reference material used while building this app.  Everything here is either
official documentation (saved verbatim or condensed from the source) or a
distilled best-practice checklist.  Consult these files before adding new
screens, widgets or behaviours — the conventions below are binding for this
codebase.

## Contents

| File | Source | Why it matters here |
|---|---|---|
| `docs/kivy-kv-language-guide.md` | kivy.org — Kv language guide | Rules for our `.py` (logic) / `.kv` (layout) separation, `ids`, dynamic classes |
| `docs/kivymd-2.0-button-component.md` | kivymd.readthedocs.io — Button component | KivyMD 2.0 API reference (`MDButton` styles, `MDButtonIcon/Text`, FAB) |
| `docs/kivy-architecture-overview.md` | kivy.org — Architectural overview | How Kivy's widget tree / event dispatch works under the hood |
| `docs/kivymd-mvc-project-pattern.md` | kivymd.readthedocs.io — `create_project` (MVC) | The official KivyMD project-organisation pattern we mirror |
| `best-practices.md` | distilled | Binding conventions for this repo |
| `skills/README.md` + `skills/*.SKILL.md` | vendored from GitHub (MIT) | Community UI/UX skills now binding for `@designer` — see the skills index for sources and usage |
| `skills/design-system-file.md` | superdesign-skill convention | The DESIGN.md convention; Doku's copy lives at `packages/doku_ui/DESIGN_SYSTEM.md` |
| `packages/doku_ui/DESIGN_SYSTEM.md` | maintained in this repo | The Doku design system — tokens, motion, component inventory and screen patterns (incl. the POS pattern). Read before any UI work |

## External links (live docs)

- Kivy 2.3.2 documentation: <https://kivy.org/doc/stable/>
- KivyMD 2.0 documentation: <https://kivymd.readthedocs.io/en/latest/>
- Material Design 3 guidelines: <https://m3.material.io/>
- KivyMD KitchenSink (official design showcase):
  <https://github.com/kivymd/KitchenSink>
- KivyMD repository: <https://github.com/kivymd/KivyMD>
- Kivy repository: <https://github.com/kivy/kivy>

## Packages in use (desktop)

| Package | Version | Role |
|---|---|---|
| kivy | 2.3.2 | UI engine, KV language, window/input |
| kivymd | 2.0.0 | Material Design 3 widgets on Kivy |
| materialyoucolor / materialshapes | (transitive) | MD3 colour engine used by KivyMD 2.0 |
| requests | 2.34.2 | HTTP client for the local Doku backend |
| python-dotenv | (backend) | `.env` configuration shared by backend + desktop |

## How the app is organised

```
apps/desktop/
  app.py               lifecycle: KV loading, theme, login→workspace, routing, dialogs
  api.py               DokuClient + the shared `client` instance
  ui/                  reusable widget templates (NavItem)
    widgets.py         widget classes (properties only)
    nav_item.kv        layout rules
  screens/<name>/      one package per screen
    <name>_screen.py   behaviour (data, errors, callbacks)
    <name>_screen.kv   layout (static chrome, ids)
  resources/           this folder
```

Conventions:

1. `.kv` files never fetch data or contain logic beyond simple property
   expressions; behaviour lives in the screen's `.py`.
2. Dynamic content is attached into `id: content_slot` containers from
   Python; static chrome (paddings, headings, cards) is KV-only.
3. All screens go through `screens/__init__.py` (`VIEWS` / `VIEW_META`) —
   the app routes by destination string, never by hard-coded widget building.
4. Colours, spacing and typography come from `packages/doku_ui/tokens.py`
   (via `#:import doku_tokens doku_ui.tokens` in KV). Never hard-code hex
   values in screens.
5. **Framework-agnostic goal:** the backend serves any client. The KivyMD
   desktop app is one client; a Tailwind-flavored webapp will be another,
   built from the same design-system file (`packages/doku_ui/DESIGN_SYSTEM.md`)
   and the same REST API. Web/CSS rules in the vendored skills bind there.
