# Doku V1 — Architecture Overview

## Shape

Modular monolith. One Django process, one SQLite file, one primary web client, all
on the same machine. The backend is the authority; the client is a rendering and
input layer. Doku V1 is web-first (ADR-052); KivyMD is the later desktop and
mobile port target.

```
┌──────────────────────────────┐        ┌───────────────────────────────┐
│ Doku Web Client (V1)         │  HTTP  │ Doku Local Service (Django)   │
│ browser, Django templates,   │ ─────► │ / (sessions + CSRF)           │
│ HTMX, Tailwind; no DB access │ ◄───── │ /api/v1/…  JWT, envelope      │
└──────────────────────────────┘        │ modules + doku_platform       │
                                        └──────────────┬────────────────┘
┌──────────────────────────────┐                       │ SQLite (WAL)
│ Doku Desktop port (KivyMD,   │  HTTP  /api/v1/       ▼
│ paused)                      │ ─────►  .data/doku.sqlite3 + storage/
└──────────────────────────────┘
```

Nothing else talks to the database. There is no second writer, no cloud
dependency, and no AI dependency in any core workflow.

## Request pipeline

1. `RequestContextMiddleware` assigns `request.request_id` and the
   `X-Request-ID` response header.
2. `BusinessContextMiddleware` reads `X-Doku-Business-ID` / `X-Doku-Branch-ID`
   and resolves them through `modules.authority.selectors.resolve_business_context`.
   The result is a frozen `BusinessContext` (business, branch, membership,
   permission codes) on the request and in a context variable.
3. `IsAuthenticated` + `HasPermissionCode` enforce the view's
   `required_permission` against that context. Superusers bypass the code check;
   business membership never bypasses authentication.
4. The serializer validates shape only.
5. The view calls a domain service.
6. The service owns the transaction, the rules, the workflow transition, the
   audit record and the outbox event.
7. `DokuJSONRenderer` wraps the result in the API envelope.

Errors are raised as `DokuAPIError` (or DRF exceptions) and shaped by
`doku_exception_handler` into `{"success": false, "error": {...}, "meta": {...}}`.
HTTP status codes and stack traces never reach the user interface.

## Layering rules

| Layer | May do | Must not do |
| --- | --- | --- |
| `views.py` | parse request, call service, return serializer | compute totals, mutate models |
| `serializers.py` | validate input shape, serialize output | write, calculate money |
| `services.py` | transactions, rules, calculations, transitions, events | read-heavy reporting |
| `selectors.py` | query and aggregate | write |
| `models.py` | schema, constraints, trivial properties | business workflows, signals |

## Money and quantities

`Decimal` only. `DecimalField(max_digits=18, decimal_places=2)` for money,
`decimal_places=3` for quantities. Helpers in `doku_platform/core/money.py`.
No tax rate is hard-coded anywhere: tax amounts are recorded, rates come from
business configuration when a business chooses to use them.

## References

Human-readable numbers (`SALE-2026-000123`, `JOB-2026-000045`) are allocated by
`next_reference()` from the `sequences` table under a row lock. Never derived
from counts or maximum ids.

## Financial integrity

- Charts of accounts are seeded per business (`ensure_default_chart_of_accounts`).
- A journal is posted only when debits equal credits and the period is open.
- Posted journals are immutable; corrections are reversing journals.
- Sales, expenses and payments reach Finance through services, never by
  writing journal tables from another module.

## Events

`doku_platform.events` is a transactional outbox. A service writes the state
change and the outbox row in one transaction; `manage.py dispatch_events`
delivers them to registered handlers. No broker, no lost events on crash,
no event that describes a write that did not commit.

## Background work

`background_tasks` rows represent durable work. `POST /api/v1/tasks/` returns
`202` with a task id; the desktop polls it. V1 does not block a request on
long-running work such as report exports.

## Deliberate V1 limits

- Single business node, single writer. LAN multi-user and PostgreSQL are V1.2.
- No cloud sync, no payment provider integration, no payroll, no tax filing.
- KivyMD has no operating-system accessibility bridge; screen-reader support is
  a documented limitation of the desktop port toolkit. The web-first V1 client
  uses browser accessibility instead.
