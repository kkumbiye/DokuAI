# Project Folder Structure Blueprint

**Repository:** Doku (`C:\Users\servi\Desktop\code26\doku`)
**Status:** Active blueprint (2026-12-22)
**Basis:** Approved web-first transition and repository cleanup (ADR-052)

This blueprint was produced using the `folder-structure-blueprint-generator` skill prompt from `github/awesome-copilot` (the `npx skills add` clone timed out, so the fetched prompt was applied directly). It documents the structure after the cleanup and the rules for keeping it consistent.

## 1. Structural Overview

Doku is a **monorepo-style Python project** with one authoritative Django backend, a local browser client, and a paused Kivy desktop port. It is not a microservices system.

Primary organisational principles:

- **By runtime role:** `apps/backend`, `apps/web`, `apps/desktop`.
- **By feature/domain in the backend:** one package per bounded business module under `apps/backend/modules/`.
- **Shared design contract:** `packages/doku_ui/` is the single source of UI tokens for every client.
- **Specification corpus separate from working docs:** `docs/specifications/` holds approved and historical specs; `docs/architecture`, `docs/engineering`, `docs/api`, `docs/database`, `docs/security`, `docs/decisions` hold working references.
- **Local-first runtime data ignored:** `.data/`, `storage/`, `media/`, databases and logs are not source structure.

The repository root is intentionally shallow. Root keeps entry documents and tool configuration; everything else is a named folder.

## 2. Directory Visualization

```text
doku/
├── AGENTS.md                         governance for AI agents
├── README.md                         product overview, setup, status
├── pyproject.toml                    Python dependencies and tooling
├── .env.example .editorconfig .gitignore
├── apps/
│   ├── backend/                      Django 5.2 + DRF service (authoritative)
│   │   ├── config/                   settings, root urls, wsgi/asgi
│   │   ├── doku_platform/            cross-cutting platform packages
│   │   └── modules/                  one package per business module
│   ├── web/                          local browser client (web-first)
│   │   ├── README.md
│   │   ├── templates/web/            server-rendered templates
│   │   └── static/web/               css, js, img
│   └── desktop/                      KivyMD desktop port (paused)
├── packages/
│   └── doku_ui/                      design system: tokens, theme, spec
├── docs/
│   ├── README.md                     documentation index
│   ├── specifications/
│   │   ├── v1/                       DOKU_V1_*.md + master plan
│   │   ├── v0/                       DokuAI_Documentation_v0.x history
│   │   └── design/                   original app design docs
│   ├── agents/                       AI protocol + Superpowers spec
│   ├── architecture/                 overview, web client, this blueprint
│   ├── engineering/                  contracts, UI plan, plans/
│   │   └── plans/                    dated implementation plans
│   ├── api/ database/ security/
│   ├── decisions/                    DECISIONS.md + ADR-052
│   ├── design/mockups/               Harbour / Ledger / Paper mock-ups
│   ├── archive/
│   │   ├── source-scaffold/          old proposed scaffold
│   │   └── notes/
│   ├── release_notes/ user_guides/
├── tests/
│   ├── integration/                  cross-module backend tests
│   ├── desktop/                      Kivy port tests (paused)
│   └── web/                          local browser client tests
├── scripts/                          developer automation
├── deployment/                       local packaging/installation assets
└── tools/                            repository-local developer tools
```

Ignored at runtime and not part of the structural contract: `.data/`, `storage/`, `media/`, `.venv/`, caches, `.env`, logs, SQLite files.

## 3. Key Directory Analysis

### `apps/backend/`

- **Purpose:** authoritative business logic, persistence, API and local service.
- **Contains:** `config/` (Django project), `doku_platform/` (platform services), `modules/` (bounded business modules following `docs/engineering/MODULE_CONTRACTS.md`).
- **Layers inside a module:** `models.py`, `services.py`, `selectors.py`, `serializers.py`, `views.py`, `urls.py`, `permissions.py`, plus tests. Rules from `docs/architecture/OVERVIEW.md`: views parse/return; serializers validate shape; services own transactions and rules; selectors read; models are schema and trivial properties.
- **Must not depend on** KivyMD, templates or the web client.

### `apps/web/`

- **Purpose:** primary V1 presentation layer served by Django.
- **Stack:** Django templates, HTMX, Tailwind CSS, small vanilla JS.
- **Boundaries:** uses sessions + CSRF; calls backend services/selectors; no business rules or direct business-table writes.
- **Assets:** templates in `templates/web/`, static files in `static/web/`.
- **Tests:** `tests/web/`.
- **Detail:** `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`.

### `apps/desktop/`

- **Purpose:** Kivy/KivyMD desktop (and later mobile) port.
- **Status:** paused. Do not delete; do not extend during the web-first phase unless explicitly tasked.
- **Boundary:** talks to `/api/v1/` only; no database access.

### `packages/doku_ui/`

- Single source of UI truth (`DESIGN_SYSTEM.md`) and current Kivy tokens/theme/components.
- Web tokens must match this file; do not introduce a second visual system.

### `docs/`

- `specifications/v1/`: active V1 baseline (37 files). Changes to approved direction are recorded as ADRs rather than silently rewriting history.
- `specifications/v0/`: 12 historical version folders; reference only.
- `specifications/design/`: original app design documentation.
- `agents/`: AI agent protocol and Superpowers workflow integration specification.
- `architecture/`, `engineering/`, `api/`, `database/`, `security/`: working engineering references.
- `decisions/`: `DECISIONS.md` (build-time choices) and ADRs (e.g. `ADR-052-web-first-local-browser-client.md`).
- `design/mockups/`: exploratory visuals and `source/` HTML; not production.
- `archive/`: old `source/` scaffold and notes; nothing here is active.
- `engineering/plans/`: dated implementation plans.

### `tests/`

- `integration/`: cross-module backend workflows.
- `desktop/`: Kivy port tests (paused).
- `web/`: web client tests (new).
- Module-local tests stay inside each backend module, per existing convention.

### `scripts/`, `deployment/`, `tools/`

- `scripts/`: automation run by developers (e.g. `scaffold_modules.py`).
- `deployment/`: packaging and installation assets.
- `tools/`: distinct repository-local utilities, not application code.

## 4. File Placement Patterns

| File type | Location | Convention |
| --- | --- | --- |
| Backend module code | `apps/backend/modules/<module>/` | Existing module layout; keep layers separate |
| Backend project config | `apps/backend/config/` | settings, URLs, wsgi/asgi |
| Platform services | `apps/backend/doku_platform/<concern>/` | cross-cutting only |
| Web views/URLs | `apps/web/views.py`, `apps/web/urls.py` | server-rendered; thin |
| Web templates | `apps/web/templates/web/` | `snake_case.html`; partials in `partials/` |
| Web static assets | `apps/web/static/web/{css,js,img}/` | kebab-case files |
| Design tokens/spec | `packages/doku_ui/` | Update `DESIGN_SYSTEM.md` with tokens |
| V1 specs | `docs/specifications/v1/` | Preserve `DOKU_V1_*` filenames |
| Historical versions | `docs/specifications/v0/<version>/` | Do not edit |
| Architecture decisions | `docs/decisions/ADR-NNN-<slug>.md` | Numbered; link from `DECISIONS.md` |
| Implementation plans | `docs/engineering/plans/YYYY-MM-DD-<feature>.md` | Dated |
| Mock-ups | `docs/design/mockups/` | PNG + `source/` HTML + README |
| Tests | `tests/<area>/` or module-local | `test_*.py` |
| Scripts | `scripts/` | Purpose-named |
| Reference docs | `docs/<category>/` | No second hierarchy |

## 5. Naming and Organisation Conventions

- **Directories:** lowercase; underscores in Python package names (`services_catalogue`, `doku_platform`), hyphens in doc filenames.
- **Python:** `snake_case` modules/functions, `PascalCase` classes; module packages map to domain names.
- **Django apps:** backend business modules keep their existing labels; the web app is mounted as the presentation app, not a business module.
- **ADRs:** `ADR-NNN-short-title.md`; status one of Accepted, Proposed, Conditional, Under Investigation, Deferred, Superseded, Rejected.
- **Specs:** keep the authoritative `DOKU_V1_*.md` names in `docs/specifications/v1/`.
- **Docs:** sentence case headings; `README.md` in each top-level area explains its role.

## 6. Navigation and Development Workflow

Entry points:

- New contributor: `README.md` → `AGENTS.md` → `docs/README.md`.
- Backend change: `apps/backend/modules/<module>/` + `docs/engineering/MODULE_CONTRACTS.md`.
- Web change: `apps/web/` + `docs/architecture/WEB_CLIENT_ARCHITECTURE.md` + `packages/doku_ui/DESIGN_SYSTEM.md`.
- Decision change: add an ADR in `docs/decisions/` and link it from `DECISIONS.md`.
- Plan: `docs/engineering/plans/YYYY-MM-DD-<feature>.md`.

Common tasks:

- **Add a business feature:** backend module service/selector/API first (TDD where applicable), then web view/template; update contracts/spec references if behaviour changes.
- **Add a web screen:** create template under `apps/web/templates/web/`, view under `apps/web/views.py`, route in `apps/web/urls.py`; add tests in `tests/web/`.
- **Add a visual asset:** `docs/design/mockups/` for exploratory work; runtime static assets under `apps/web/static/web/` or desktop resources.
- **Change architecture:** ADR + update affected docs; do not silently edit approved baseline claims.

Dependencies flow: `apps/web` → backend services/API; `apps/desktop` → `/api/v1/`; `packages/doku_ui` ← presentation layers. Backend never imports clients.

## 7. Build and Output Organisation

- Python project configuration is in root `pyproject.toml`; environments use `.venv/`.
- Backend runs via `apps/backend/manage.py`; the local browser client is served by the same Django process (no separate front-end dev server required).
- Tailwind output is a static CSS file under `apps/web/static/web/css/`; the exact build command is settled in the implementation plan.
- Kivy packaging assets belong to the desktop port and `deployment/` when reactivated.
- Build outputs (`build/`, `dist/`, caches) are ignored.

## 8. Technology-Specific Organisation

- **Django backend:** project (`config/`) separate from domain modules; thin views; services own transactions and rules; DRF under `/api/v1/`; platform concerns in `doku_platform/`.
- **Django web app:** templates, static files and views; same-origin session + CSRF; HTMX partials in `templates/web/partials/`.
- **Kivy port:** `screens/<name>/` `.py` + `.kv` split; registry in `screens/__init__.py`; paused.
- **Design system:** tokens in `packages/doku_ui/` and `DESIGN_SYSTEM.md`; web client implements the same contracts.

## 9. Extension and Evolution

- New business domain → new package under `apps/backend/modules/` following module contracts; do not create a competing top-level app.
- New client → sibling under `apps/`; reuse backend services/API and design system; never bypass backend rules.
- New docs category → add under existing `docs/` family; if it changes the documented structure, update this blueprint and the project structure spec.
- Structural migrations happen in controlled passes with a plan and ADR when architecture changes.
- Old material moves to `docs/archive/` or `docs/specifications/v0/`; do not delete historical context unless explicitly approved.

## 10. Structure Templates

**New backend module**

```text
apps/backend/modules/<module>/
  __init__.py  apps.py  models.py  services.py  selectors.py
  serializers.py  views.py  urls.py  permissions.py
  tests/
```

**New web screen**

```text
apps/web/templates/web/<screen>.html
apps/web/views.py            (or views/<feature>.py)
apps/web/urls.py
tests/web/test_<screen>.py
```

**New ADR**

```text
docs/decisions/ADR-NNN-<short-title>.md
```

**New plan**

```text
docs/engineering/plans/YYYY-MM-DD-<feature>.md
```

## 11. Structure Enforcement

- `AGENTS.md` and `docs/README.md` define authority and documentation placement.
- `DOKU_V1_PROJECT_STRUCTURE_AND_CODEBASE_ARCHITECTURE.md` §21 documents the docs categories, including `specifications/` and `archive/`.
- ADRs record structural/architecture changes; implementation plans record controlled moves.
- `.gitignore` excludes local runtime data and tool caches.
- No automated structure linter exists yet; add one only if drift becomes a recurring problem.

## Maintenance

Last updated: 2026-12-22, after the web-first transition and repository cleanup (ADR-052). Update this file whenever top-level folders, app roles or documentation categories change.
