# Doku documentation

Documentation index for the Doku repository. Governance and agent rules stay at the repository root in `AGENTS.md`.

## Where to start

1. `README.md` (repository root) — what Doku is, how to run it, and the current status.
2. `../AGENTS.md` — authority and precedence, agent roles, Git and security boundaries.
3. `specifications/v1/` — the V1 specification corpus; the active baseline.
4. `decisions/DECISIONS.md` and `decisions/ADR-052-web-first-local-browser-client.md` — build-time and architecture decisions.

## Directory map

| Path | Purpose |
| --- | --- |
| `specifications/v1/` | Approved V1 specifications (`DOKU_V1_*.md`) and the master plan. Active baseline; ADR-052 and later build-time decisions take precedence where they conflict. |
| `specifications/v0/` | Historical discovery versions (`DokuAI_Documentation_v0.1` … `v0.12`). Archive; not authoritative. |
| `specifications/design/` | Original app design documentation. |
| `agents/` | AI agent development protocol and Superpowers workflow integration specification. |
| `architecture/` | System overview, web client architecture, folder structure blueprint. |
| `engineering/` | Module contracts, UI execution plan, implementation plans (`engineering/plans/`). |
| `api/`, `database/`, `security/` | Working references for the backend. |
| `decisions/` | Build-time decision record and ADRs. |
| `design/mockups/` | Exploratory UI mock-ups and their source (Harbour selected for login). |
| `archive/` | Superseded scaffolds and notes, e.g. the old proposed `source/` scaffold. |
| `release_notes/`, `user_guides/` | User-facing release notes and workflow guides. |

## Web-first shift (2026-12-22)

Doku V1 is now **web-first and local-first**: the primary client is a local browser client served by the local Django backend, built with Django templates + HTMX + Tailwind CSS + small vanilla JS. Kivy/KivyMD is the later desktop and mobile port target; `apps/desktop` is paused.

- Decision: `decisions/ADR-052-web-first-local-browser-client.md`
- Design: `architecture/WEB_CLIENT_ARCHITECTURE.md`
- Structure: `architecture/FOLDER_STRUCTURE_BLUEPRINT.md`
- Execution plan: `engineering/plans/2026-12-22-web-first-transition.md`

Some older V1 specification text still describes KivyMD as the primary client. Where it does, read it as the desktop-port specification unless a document has been updated; ADR-052 wins on conflict.

## Documentation rules

- Do not create a second competing documentation hierarchy; extend the directories above.
- Approved specifications live in `specifications/v1/`; proposals are not approved decisions.
- Record new architecture decisions as ADRs in `decisions/` and link them from `decisions/DECISIONS.md`.
- Implementation plans follow `DOKU_V1_PROJECT_STRUCTURE_AND_CODEBASE_ARCHITECTURE.md` and `AGENTS.md` §5.
