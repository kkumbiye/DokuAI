# Doku Web Client Architecture

**Status:** Approved design (2026-12-22)
**Decision:** `docs/decisions/ADR-052-web-first-local-browser-client.md`

## 1. Intent

Doku V1 is now web-first and local-first. A browser on the same machine opens the client served by the local Django process. The backend remains the single authority for rules, calculations, permissions and data. Kivy/KivyMD is the later desktop and mobile port target.

## 2. Goals

- Local browser client served from the local Django backend.
- Fast, accessible UI iteration using approved design-system tokens.
- No Node/SPA build or second runtime.
- Same-origin session authentication and CSRF protection.
- A clear first milestone: the Harbour login screen (SCR-002) with working sign-in.
- A repository layout that keeps backend, web, desktop port, design system and documentation separate.

## 3. Non-goals

- Hosted/cloud deployment, multi-tenant sync or remote access in V1.
- Building the Kivy desktop/mobile port now.
- Replacing `/api/v1/` or removing DRF.
- Password recovery, multi-business selection or extra authentication factors (optional future scope in the UI specification).
- A JavaScript application framework or client-side router.

## 4. Anti-goals

- Business logic in templates, views or JavaScript.
- Browser storage of plaintext passwords or long-lived secrets.
- A competing visual system or hard-coded colours/spacing outside the design system.
- Revealing whether a username exists through login errors.

## 5. Constraints

- Django 5.2 + DRF backend in `apps/backend`; SQLite local database.
- Local-first operation: no cloud dependency, no AI dependency in core workflows.
- Approved stack: Django templates, HTMX, Tailwind CSS, small vanilla JS; WAAPI for motion.
- Accessibility floor: keyboard operability, visible focus, contrast ≥ 4.5:1, errors that name recovery, controls ≥ 44 px.
- Security specification: login errors must not reveal username existence; no plaintext passwords or long-lived secrets in config.
- Existing `/api/v1/` contract remains the integration surface for the future Kivy client.

## 6. Approaches considered

| Approach | Trade-off | Outcome |
| --- | --- | --- |
| Django templates + HTMX + Tailwind + vanilla JS | Native sessions/CSRF, one process, no Node build; limited to server-driven interactions | **Selected** |
| React/Vite SPA + DRF | Rich client state and routing, but a Node build, separate auth handling, and more moving parts | Not selected for V1 |
| KivyMD desktop-first | Original V1 baseline; slower visual iteration and accessibility limited by toolkit | Rejected as starting point; retained as port target |

## 7. Architecture

```text
Browser (same machine)
  GET / .../  ──────────────►  Django local process
                               ├─ web routes (session + CSRF)
                               │    apps/web views/templates/HTMX
                               ├─ domain services & ORM (authoritative)
                               └─ /api/v1/ (DRF, existing)
                                        │
                                        ▼
                                  SQLite + storage/
```

- **Presentation:** `apps/web` provides Django views, templates, HTMX fragments and static assets. It is registered as a Django app and mounted at `/` in the root URLconf, alongside the existing `/api/v1/`, `/health/` and API-schema routes.
- **State and business rules:** views call existing backend services/selectors; no business rules live in the web layer. The web layer must not write business tables directly.
- **Authentication:** Django sessions for the browser client; login posts with CSRF token. The API remains JWT-authenticated for the future desktop/mobile port. Both share the identity service and permission model.
- **Assets:** Tailwind builds a single CSS file from design-system tokens; small vanilla JS files handle progressive enhancements (e.g. password visibility, submit state, wordmark motion). No front-end framework or bundler is required to run the app.
- **Error UX:** server-side validation and form errors render in the page and are announced to assistive technology; messages are plain language and do not leak HTTP status codes or tracebacks.

## 8. Directory layout

```text
apps/
  backend/                 Django project, settings, URLconf, business modules
  web/                     Django app for the local browser client
    apps.py
    urls.py
    views.py
    templates/web/
      base.html
      login.html
      partials/
    static/web/
      css/
      js/
      img/
  desktop/                 Kivy port (paused)
packages/
  doku_ui/                 Design system tokens and specification
tests/
  web/                     Web view, session/CSRF and browser tests
  integration/             Cross-module backend tests
  desktop/                 Kivy port tests (paused)
```

The implementation plan adds `apps/web` to the import path in `apps/backend/config/settings/base.py` and includes its URLs from `apps/backend/config/urls.py`.

## 9. First milestone: login (SCR-002)

- Harbour layout from `docs/design/mockups/harbour.png`: left brand panel with animated "Doku" wordmark; right sign-in card.
- Username and password fields; password masked; 44 px visibility toggle; full-width 48 px submit button.
- Inline error area; error messages avoid account enumeration.
- Keyboard: username autofocus, Enter submits, visible focus order.
- Loading state ("Signing in…") prevents double submit.
- Local backend status shown in plain language.
- Demo credentials hidden in production.
- Tokens and component contracts from `packages/doku_ui/DESIGN_SYSTEM.md`.

## 10. Security notes

- Serve on loopback by default; do not expose to a network during V1 development.
- Session cookies: `HttpOnly`, `SameSite=Lax`; `Secure` when served over HTTPS (not required on loopback HTTP).
- CSRF middleware is already enabled; every mutating form includes `{% csrf_token %}`.
- Login failures return one generic message; no distinction between unknown user and wrong password.
- Do not persist passwords in localStorage, cookies or logs.

## 11. Migration and port path

1. Implement the web login and shell; run backend checks and tests.
2. Build core screens in the web client using the same design system.
3. Later, build the Kivy desktop/mobile port against `/api/v1/`; do not duplicate business rules.
4. Keep shared design tokens in `packages/doku_ui/` as the contract for both clients.

## 12. Open decisions

- Exact Tailwind build command (standalone CLI vs local tooling) to be settled in the implementation plan.
- Whether the web shell uses a dedicated `web` Django app label or a package under `apps/web/`; resolve when wiring settings.
- Session timeout and session-lock behaviour per the desktop/security specification.
