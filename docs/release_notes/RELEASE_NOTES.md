# Release Notes — Doku V1.0.0

**Date:** 2026-11 · **Status:** First complete internal build (pre-pilot)

## What is in this release

The complete V1 backend: 20 business modules + platform layer, 60+ tables, ~150 REST endpoints under `/api/v1/`, JWT auth, business-context isolation, approval workflow, event outbox, background task queue, immutable audit trail, and read-only reporting.

### Modules

- **Platform** (`doku_platform`): UUID models, Decimal money helpers, Doku API envelope (renderer/pagination/error handler), business context middleware, permission enforcement, reference-number sequences, event outbox + dispatcher, idempotency records, background tasks, request logging with request IDs.
- **Identity & Organisation:** custom User, memberships, roles + permission catalogue (~95 codes), system role templates (Owner, Manager, Administrator, Cashier, Sales Assistant, Stock Controller, Printing Operator), approval rules/records, businesses/branches/departments.
- **Catalogue:** customers (+ accounts, contacts, transactions, credit limits), products (+ categories, barcodes, barcode lookup), services, suppliers (+ contacts).
- **Inventory:** locations, append-only movements, balances (reconciled), adjustments with approval, stocktakes, valuation.
- **Sales & Payments:** full sale lifecycle (Draft → Completed → Refund flows), server-computed totals, receipts, refunds with approval, journal posting, change-due handling, credit-charge path; payments (4 methods) with reversal; cash sessions with variance + reconciliation.
- **Orders & Printing:** order lifecycle with status history and fulfilments; printing job queue (10 states), specifications, quotations with approval, production records, quality checks, job files.
- **Procurement:** purchase requests, purchase orders (7-state), goods receipts driving stock movements and payables.
- **Finance:** chart of accounts (PNG stationery/printing COA, seeded idempotently), financial periods, journals (balanced double-entry, immutable once posted, reversible), expenses with submit/approve/pay, receivables, payables, P&L / balance sheet / cash summary.
- **Administration & Configuration:** tasks, checklists, notifications, document/file store (sha256, size-capped), business/user preferences, settings defaults.
- **Reporting:** daily sales (+ payment breakdown), inventory summary, printing jobs, cash summary, customer balances, sales summary — all read-only.
- **Audit:** append-only events for sensitive actions across all modules.

### Quality gates at release

- `manage.py check` — clean.
- **96 tests passing** (module suites + 10 integration tests covering the ten core workflows).
- Live smoke of login → business context → lists → reports against the seeded demo database.

### Known limitations (documented, deliberate for V1)

- Single computer only; SQLite; loopback-only API.
- KivyMD desktop has no OS accessibility bridge — screen-reader support pending.
- No tax-rate configuration UI (GST handled via account 2100 and server-side tax inputs).
- Desktop app is functional in structure (login, nav, tables, metrics) but has not yet had a full visual QA pass.

## Upgrade / install

Fresh install only (no prior version exists): see README — create venv, `pip install -e ".[dev,desktop]"`, copy `.env.example` → `.env`, `manage.py migrate`, optionally `manage.py seed_demo`, `manage.py runserver 127.0.0.1:8000`, `python -m desktop` from `apps/`.
