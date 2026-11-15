# Doku

Doku is an intelligent business operating environment for small businesses,
built by DokuAI. Version 1 targets **stationery and printing businesses in Papua
New Guinea** and runs entirely on one computer: a local Django service plus a
KivyMD desktop client.

Core principles, taken from the product documents:

- One configurable product, not per-industry editions.
- Local-first. Cloud and AI are optional, never a dependency for daily work.
- The backend is the single authority for rules, calculations and permissions.
  The desktop never touches the database.
- Money is exact. No floating point arithmetic anywhere.
- Financial and audit records are corrected, never overwritten.
- The business owns its data and can export all of it.

## Repository layout

```
doku/
  apps/
    backend/            Django 5.2 + DRF service (authoritative)
      config/           settings, root urls, wsgi/asgi
      modules/          one package per bounded business module
      doku_platform/    cross-cutting platform concerns
    desktop/            KivyMD desktop client (HTTP only)
  packages/
    doku_ui/            design system: tokens, theme, widgets
  docs/
    architecture/       system design, module map
    engineering/        module contracts, conventions
  scripts/              developer automation
  tests/                cross-module and end-to-end tests
```

### Backend modules

| Module | Responsibility |
| --- | --- |
| `identity` | users, memberships, roles, permissions, approvals |
| `organisation` | business, legal entity, branches, departments |
| `authority` | business-context resolution, approval workflow |
| `customers` | customers, contacts, credit accounts, account ledger |
| `products` | product categories, products, barcodes |
| `services_catalogue` | services sold alongside products |
| `suppliers` | suppliers and contacts |
| `inventory` | stock locations, balances, movements, adjustments, stocktakes |
| `sales` | sales, sale items, receipts, refunds |
| `payments` | payments against sales and orders |
| `orders` | customer orders, fulfilment, status history |
| `printing` | printing jobs, specifications, quotations, production, quality |
| `procurement` | purchase requests, purchase orders, goods receipts |
| `finance` | chart of accounts, journals, periods, expenses, receivables, payables |
| `administration` | tasks and checklists |
| `notifications` | in-app notifications |
| `documents` | file references and documents |
| `reporting` | read-only operational reports |
| `audit` | immutable audit events |
| `configuration` | business, POS, printing and user preferences |

Cross-cutting platform packages live in `doku_platform/`: request envelope,
error codes, permissions, workflow guards, business context, outbox events,
idempotency, monitoring and durable background tasks.

## Getting started

Requires Python 3.11+ (developed on 3.12).

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev,desktop]"
Copy-Item .env.example .env      # then set DJANGO_SECRET_KEY
```

Create the database and an owner account:

```powershell
cd apps\backend
..\..\.venv\Scripts\python.exe manage.py migrate
..\..\.venv\Scripts\python.exe manage.py seed_demo    # realistic demo business
```

Run the local service:

```powershell
..\..\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

Run the desktop client (starts the service if it is not already running):

```powershell
cd apps
.\..\.venv\Scripts\python.exe -m desktop
```

API documentation is served at `/api/schema/swagger-ui/`, health at `/health/`.

## Demo data

`manage.py seed_demo` (idempotent) seeds **Kumul Stationery & Printing** — a PGK
stationery/printing business with two branches (MAIN, GORDONS), a chart of
accounts, 20 products, 5 services, 2 suppliers, 3 customers, opening stock,
completed sales, printing jobs and a posted expense.

| User | Role | Password |
| --- | --- | --- |
| `owner` | Business Owner | `doku-demo-2026` |
| `mary` | Cashier | `doku-demo-2026` |
| `john` | Stock Controller | `doku-demo-2026` |
| `tom` | Printing Operator | `doku-demo-2026` |

## Tests and linting

```powershell
# from apps\backend (module suites + integration tests)
..\..\.venv\Scripts\python.exe -m pytest modules ..\..\tests\integration -q
# from repo root
.\.venv\Scripts\python.exe -m ruff check .
```

## Conventions

- API envelopes, error codes and headers are fixed by the API specification.
  See `docs/engineering/MODULE_CONTRACTS.md` for the cross-module interfaces.
- Views are thin. Business rules, calculations and workflow transitions live in
  `services.py`. Reads live in `selectors.py`. No behaviour in model signals.
- Every business record carries `business_id`; every transaction carries
  `branch_id`. Scope is never taken from the request body.
- Human-readable references come from the `sequences` table via
  `next_reference()`, never from `max(id) + 1`.
- Domain events are written to the transactional outbox in the same transaction
  as the state change.

## Documentation

- `docs/architecture/OVERVIEW.md` — request pipeline, layering, integrity rules
- `docs/engineering/MODULE_CONTRACTS.md` — cross-module service interfaces
- `docs/database/SCHEMA.md` — tables, conventions, integrity rules
- `docs/api/REFERENCE.md` — endpoints, envelope, headers, permissions
- `docs/security/SECURITY.md` — auth, isolation, audit posture
- `docs/user_guides/GUIDES.md` — the ten core workflows
- `docs/decisions/DECISIONS.md` — build-time decision record
- `docs/release_notes/RELEASE_NOTES.md` — what shipped in V1

## Status

Version 1.0 is complete and verified: `manage.py check` clean, 96 tests
passing (module suites + ten core-workflow integration tests), `ruff check`
clean, live smoke of
login → business context → lists → reports against the seeded demo
database.
The KivyMD desktop client (`apps/desktop`) launches and runs against the
live API (login, navigation, tables and metrics verified via a process
smoke); a full interactive visual QA pass on real screens is still pending.

### Desktop app structure (`apps/desktop`)

```
app.py            lifecycle: KV loading, theme, login → workspace, routing, dialogs
api.py            DokuClient + the shared `client` instance
ui/               reusable widget templates (widgets.py class + nav_item.kv layout)
screens/<name>/   one package per screen: <name>_screen.py (behaviour) +
                  <name>_screen.kv (layout); registry in screens/__init__.py
resources/        reference docs (Kivy KV guide, KivyMD 2.0 components,
                  architecture, MVC pattern) + binding best-practices.md
```

Every screen separates logic (`.py`) from design (`.kv`); navigation routes
through the `VIEWS` registry. See `apps/desktop/resources/README.md` for the
full conventions.
