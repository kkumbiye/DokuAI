# ADR-052 — Web-first local browser client

- **Date:** 2026-12-22
- **Status:** Accepted
- **Supersedes in part:** ADR-004 (KivyMD for the V1 Desktop Interface)

## Context

Doku V1 was originally specified as a desktop-first product: a Python Kivy/KivyMD client talking to the local Django backend over HTTP. During the login-screen design work, the founder judged that starting with Kivy was the wrong first implementation choice. A browser client is faster to iterate on, easier to review visually, and gives a direct path to the later Kivy desktop and mobile ports without maintaining two primary clients at once.

The local-first constraint remains: the client must be served by this machine's Django process, with the database and all business rules local. The backend is already Django 5.2 + DRF with a modular service layer and an `/api/v1/` contract.

## Decision

Doku V1 is **web-first and local-first**:

1. The primary V1 client is a **local browser client** served by the local Django backend on the same machine.
2. The approved V1 web stack is **Django templates + HTMX + Tailwind CSS + small vanilla JavaScript**. Motion uses the Web Animations API where needed. There is no Node/SPA build in V1.
3. The web client uses Django's native **session authentication and CSRF protection** for same-origin requests. The existing DRF API remains in place for the future desktop/mobile clients and is not removed.
4. Kivy/KivyMD remains the planned **desktop and mobile port target**. The existing `apps/desktop` implementation is paused, not deleted. Translation is a separate implementation effort, not a mechanical port.
5. The repository is reorganised around `apps/{backend,web,desktop}` and `docs/specifications/`, as recorded in `docs/architecture/FOLDER_STRUCTURE_BLUEPRINT.md`.
6. Where active V1 specifications still describe KivyMD as the V1 primary client, this decision takes precedence. Those documents are being updated or annotated to distinguish the web-first baseline from the later desktop port.

## Rationale

- Faster visual and interaction iteration for the product team.
- Native browser accessibility support, compared with the documented KivyMD accessibility limitation.
- No new runtime or build pipeline; one Python/Django process remains the local authority.
- Same-origin serving avoids CORS and cross-origin session complexity during V1.
- The existing API and domain services are reused; business logic is not duplicated in the client.
- A later Kivy client can still consume the same API contract.

## Alternatives considered

| Alternative | Why not selected |
| --- | --- |
| Keep KivyMD as the V1 primary client | Slower UI iteration and accessibility limitations; the founder explicitly rejected this starting point. |
| React/Vite SPA against DRF | Adds a Node build, separate client state, and auth/CSRF overhead for this stage; not needed to prove the product. |
| Hosted web application | Conflicts with the local-first V1 constraint and introduces deployment, sync and privacy questions that are out of scope. |
| Django templates without HTMX/Tailwind | Viable but slower for richer interactions and would not use the design system's token direction as directly. |

## Consequences

- `apps/web/` becomes the primary presentation layer; login is the first screen to implement (Harbour direction in `docs/design/mockups/`).
- `apps/desktop/` is paused; its tests remain under `tests/desktop/`.
- Documentation, repository structure, and run instructions are updated in one controlled pass; historical v0.x documents remain archived and are not rewritten.
- The backend must expose local web routes alongside `/api/v1/`, without weakening the API's permission model.
- Browser accessibility, including keyboard order, visible focus and error announcement, becomes a first-class acceptance criterion.
- The existing ADR-004 selection of KivyMD remains valid for the desktop port, subject to the same validation requirements.

## Validation requirements

- The local server serves the web client at `/` on loopback by default.
- Login succeeds against the seeded demo database and rejects invalid credentials without revealing whether a username exists.
- CSRF and session cookies work on same-origin requests; no plaintext password is persisted.
- The login screen meets the design-system accessibility floor and the approved Harbour layout.
- `manage.py check` and the existing backend/integration test suites remain green.
- A documented path exists for the future Kivy client to use `/api/v1/`.

## Related documents

- `DOKU_V1_TECHNICAL_ARCHITECTURE_DECISION_REGISTER.md` (ADR-004, ADR-005, ADR-006)
- `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`
- `docs/architecture/FOLDER_STRUCTURE_BLUEPRINT.md`
- `docs/decisions/DECISIONS.md`
- `packages/doku_ui/DESIGN_SYSTEM.md`
- `docs/specifications/v1/DOKU_V1_USER_INTERFACE_AND_SCREEN_SPECIFICATION.md` (SCR-002 login)
