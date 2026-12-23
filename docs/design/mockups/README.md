# Mock-up — Login concepts

Exploratory visual concepts for the Doku login screen (SCR-002). This folder is
a **design reference area**, not a specification and not production code.

## Chosen direction

**Harbour** — navy brand panel with a centered, animated **Doku** wordmark and
teal accent rule, alongside the white sign-in card. Selected on 2026-12-22 for
the login screen rebuild.

## Contents

| File | Concept | Status |
|---|---|---|
| `harbour.png` | Harbour — operational navy, shell continuity | **Selected** |
| `ledger.png` | Till Ledger — dark money-forward panel | Not selected |
| `paper.png` | Paper — light editorial split | Not selected |

`source/` holds the HTML used to render the PNGs at 1280×800. Edit the HTML and
re-capture with headless Chrome if a visual needs adjusting before build.

## Constraints these concepts follow

- `packages/doku_ui/DESIGN_SYSTEM.md` — tokens, spacing grid, type ramp,
  44 dp touch floor, component contracts.
- `DOKU_V1_USER_INTERFACE_AND_SCREEN_SPECIFICATION.md` §6.2 (SCR-002) —
  branding, username, password + visibility control, sign-in, error area.
- `DOKU_V1_DESKTOP_APPLICATION_ARCHITECTURE.md` §14.1 — login and session
  expectations.
- `DOKU_V1_ACCESSIBILITY_AND_INCLUSIVE_DESIGN_IMPLEMENTATION_SPECIFICATION.md`
  — login is an accessibility priority.

## Status

- Login copy is **not final**. Text changes will be agreed before the Kivy
  implementation begins.
- Harbour brand panel: the tagline, operational labels, and footer text have
  been removed. The panel now contains only the centered **Doku** wordmark and
  teal rule.
- The wordmark entrance is built in `source/harbour.html` with JavaScript
  (Web Animations API): each letter rises and fades in on a 55 ms stagger, then
  the teal rule scales in. `prefers-reduced-motion` falls back to an opacity-only
  fade. This is the reference motion for the Kivy port.
- No application files have been edited for this direction yet.
- These mockups are not approved product specifications; the approved specs
  and `DESIGN_SYSTEM.md` remain authoritative.
