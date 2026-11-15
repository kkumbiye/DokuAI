# Doku Desktop — Best Practices (binding for this codebase)

Distilled from the official Kivy/KivyMD documentation (see `docs/`) plus
standard software-engineering practice.  Follow these when adding or changing
desktop code.

## 1. Separate concerns: logic in `.py`, layout in `.kv`

- The KV language exists to "facilitate separating the logic of your
  application and its User Interface" (Kv guide). We enforce it:
  one `.py` + one `.kv` per screen package under `screens/`.
- KV may contain simple declarative bindings (`text: root.title`,
  `on_press: root.sign_in()`), `ids`, and re-usable dynamic classes. It must
  not build data, call the backend, or compute anything beyond expressions.
- Python must not construct static layout trees in code. If you find
  `MDBoxLayout(...)` chains building chrome in a screen module, move it to KV.

## 2. Prefer ObjectProperty/ids the documented way

- Access KV widgets through `self.ids` for one-off hooks, but prefer declaring
  `ObjectProperty`/typed properties on the class when the widget is part of
  the class's contract (Kv guide: "it is generally regarded as 'best
  practice' to use the ObjectProperty").
- Never keep raw `id:` strings around outside KV; `id` is a weakref (Kv
  guide warning) — hold real widget references instead.

## 3. One screen, one package; route by registry

- New destination = new package `screens/<name>/` with `<name>_screen.py`
  (class extending `DokuView`) + `<name>_screen.kv` (root rule named after
  the class) + registration in `screens/__init__.py` (`VIEWS`, `VIEW_META`).
- `app.show(destination)` is the single navigation entry point. Navigation
  widgets call `app.show(...)`; they never build or import view classes.

## 4. Reusable widgets are templates

- Anything used by more than one screen belongs in `ui/`: a small `.py` with
  the class + properties, and a `.kv` rule file. Dynamic classes
  (`<MyWidget@BaseClass>:`) are encouraged for styling-only reuse (Kv guide).
- Keep widgets stateless about screens: communicate through properties and
  callbacks (`app.show(root.destination)`), never by importing screens.

## 5. Theme via tokens, never hard-coded colours

- All colours/spacing/type come from `packages/doku_ui/tokens.py`.
  In KV: `#:import doku_tokens doku_ui.tokens` then
  `text_color: doku_tokens.COLORS.primary`. In Python: `tokens.COLORS.*`.
- Stock KivyMD widgets are themed once in `doku_ui.theme.apply_theme`; screens
  must not set `theme_cls` attributes directly.

## 6. Errors and empty states are UI states, not crashes

- Every data screen must handle `DokuAPIError` and render `DokuEmptyState`
  with an actionable message ("check that the local backend is running…").
  Use `screens/base.py::error_state` for the standard message.
- Never show HTTP codes or tracebacks in the UI (see `docs/security/` and the
  UI spec in the master docs).

## 7. Backend is authoritative; the desktop never computes business values

- The desktop client only reads via the versioned REST API (`api.py`) and
  never touches the database, never duplicates rules (totals, statuses),
  per the architecture decisions (`docs/architecture/OVERVIEW.md`).
- Money is formatted through `tokens.format_money` (PGK, decimal-safe) —
  never via float arithmetic in the UI.

## 8. Performance and startup hygiene

- Load all KV files once at import (as `app.py` does with `Builder.load_file`);
  do not re-load KV at runtime. KivyMD hot-reload is not used on Windows
  (officially unreliable there).
- Keep screen constructors light: fetch data once, attach widgets, return.
  Long lists belong in `DokuDataTable` (which paginates client-side already);
  avoid unbounded widget growth.
- Do not run blocking work on the UI thread beyond simple HTTP GETs; if a
  screen ever needs heavy work, move it to a background thread + Clock
  callback — never `time.sleep` in a constructor.

## 9. Naming and file hygiene

- Widget class names UpperCamelCase; properties snake_case (PEP 8, Kv guide).
- KV ids are snake_case and unique within a rule.
- No dead files: remove a `.kv` if its screen is removed; keep `ruff check`
  clean.

## 10. Known platform constraints (documented, not accidental)

- KivyMD has no OS accessibility bridge — screen-reader support is a
  documented V1 limitation (see `docs/security/SECURITY.md`).
- Window sizing/minimums are set once in `DokuApp.build`.
- Packaging (PyInstaller/buildozer) is out of scope for V1; keep imports
  top-level and data-free so packaging stays feasible.

## 11. Design skills are binding (see `skills/`)

- The vendored community skills in `skills/` (index: `skills/README.md`) are
  part of this codebase's contract, not optional reading:
  `frontend-design` before designing, `better-layout`/`better-ui` while
  implementing, `better-interface` + the `ui-ux-pro-max` checklist before
  delivery.
- Concrete KivyMD translations of web-only rules: feedback ≤150 ms, entrance
  transitions ~300 ms with staggered children, exits ~150 ms, press feedback
  on primary controls, motion respects a future reduced-motion preference.
- Web/CSS-specific rules (hover media queries, container queries, RTL logical
  properties, `100dvh`) bind to the future Doku webapp (Tailwind), not to
  KivyMD — their *values* (spacing, timing, hierarchy) still apply here.

## 12. The design-system file is the single source of UI truth

- `packages/doku_ui/DESIGN_SYSTEM.md` follows the DESIGN.md convention
  (see `skills/design-system-file.md`): product context, tokens, motion and
  component patterns, implementable without the codebase.
- `@designer` (and any UI change) must keep it current in the same pass —
  screens, tokens or components change ⇒ the file changes too.
- A future web client is built from the same file; the backend stays
  framework-agnostic, so this file is the bridge between desktop and web.
