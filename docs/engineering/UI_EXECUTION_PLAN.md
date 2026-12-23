# Doku V1 Desktop — UI Execution Plan

Source: digest of all 33 specs in `docs/specifications/design/DokuAI_App_DesignDocumentation/` (read 2026-11-15), mapped against the built backend (20 Django modules) and the current desktop screens (login, shell, basic dashboard, 4 tables, POS terminal + checkout).

> **Web-first note (22 Dec 2026):** Doku V1 is now web-first (see `docs/decisions/ADR-052-web-first-local-browser-client.md`). This plan was written for the KivyMD desktop client; treat its Kivy-specific items as the later port target and build the web client (`apps/web`) first from `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`.

Working rule: **one component per designer task**, verified (ruff + headless import + live contract test) before the next starts.

## Phase 1 — Shell foundations

### T1 — Global Navigation Panel v2
- Spec: `GLOBAL_NAVIGATION_COMMAND_BAR_AND_CONTEXT_SWITCHING` §4 + pilot structure §22.3.
- Scope: grouped nav (Command Centre / BUSINESS / FINANCE / ADMINISTRATION / SYSTEM), collapsible groups, active state, notification badges on destinations, role-aware visibility (reuse identity permissions). Command bar + global search are NOT in this task (separate later).
- Backend: all ready (organisation/branches, notifications counts, identity permissions).
- Package: `screens/shell/` upgrades only. Prerequisite for everything.

### T2 — Command Centre widget system
- Spec: `Command Centre UI Specification` §2–4 (7-zone layout, widget library, quick actions).
- Scope: widget primitives (KPI card, alert card, list card) in `ui/` + dashboard composed of: sales widget, stock alerts, print queue, pending approvals, tasks; workspace visibility/ordering (V1: toggles only). **AI briefing (CC-007) de-scoped — stub card saying "Doku Intelligence coming in a later release".**
- Backend: reporting aggregates, printing jobs, inventory summary, identity approvals, administration tasks — all live.

### T3 — Notification Panel + Notification Centre
- Spec: `NOTIFICATION_ACTIVITY_CENTRE_AND_TASK_INBOX` ACT-001..004.
- Scope: header bell with unread badge + panel; full centre screen (list, filters, mark read); detail.
- Backend: notifications module live (list, read, read-all).

### T4 — Approval Inbox
- Spec: same doc ACT-017/018.
- Scope: approval list + decision (approve/reject with comments) using identity approvals + authority endpoints; wired from stock/purchase/printing approval flows.
- Closes the daily loop for reorder/purchase/job approvals.

## Phase 2 — Daily operations

### T5 — Printing Centre: production queue + job details
- Spec: `PRINTING_CENTRE` §4, §11, §18. Printing is the domain authority for production (consolidation rule P-3).
- Scope: queue board by status, job details workspace (spec, quotations, production records, QC, files).
- Backend: printing module complete.

### T6 — Print Job Intake wizard → quotation → customer approval
- Spec: same doc §6, §9, §10.
- Scope: intake wizard (customer, spec, expected date) → quotation creation → approval transition.
- Backend: jobs/specifications/quotations + customers + documents.

### T7 — Inventory: Product Details workspace + Stock Movements
- Spec: `INVENTORY_CENTRE` §5, §6.
- Scope: upgrade the bare product table into the spec's details workspace (tabs: info/stock/movements); movements view; add/edit product forms.
- Backend: inventory + products complete.

### T8 — Customer Profile workspace
- Spec: `CUSTOMER_CENTRE` §4–§6, §9.
- Scope: directory → profile (info, account, balances, transactions, sales history); add/edit customer forms.
- Backend: customers + accounts + transactions + documents. Groups/loyalty/complaints de-scoped (no backend).

## Phase 3 — Money & polish

### T9 — Finance Overview + Expenses + Receivables
- Spec: `FINANCE_CENTRE` §4, §8, §9, §13.
- Scope: overview (cash, AR/AP summaries), expense list + add-expense flow, receivables list.
- Backend: finance module complete. Reconciliation/budgets de-scoped (no backend).

### T10 — User menu + personal settings
- Spec: `USER_ACCOUNT_PROFILE_AND_PERSONAL_SETTINGS` ACC-001..008.
- Scope: header user menu, account overview, appearance/accessibility preferences (persisted via configuration preferences endpoints).
- Backend: identity users + configuration preferences.

## Deferred (spec exists, backend or KivyMD blocks it)
Orders/Fulfilment boards, Procurement centre, Onboarding wizard, Import/Export, Creative Studio, Doku Intelligence/AI, Workspace Manager, Security/Guardian/Updates/Backup/Integrations centres, Help/Knowledge centre, Business Growth, Marketing, BI (beyond overview), System Settings centre. Revisit after Phase 3.

## Consolidation decisions (must be recorded before the affected task)
- **P-1 Task inbox:** Notification spec (23) is the shell authority; Operations/Administration centres consume it.
- **P-2 Help:** merge the Feedback spec's unique sections into the Knowledge spec; build one centre.
- **P-3 Org structure:** Business Profile spec (12) owns structure (branches/departments); Administration (6) owns workforce (employees/attendance/leave — backend missing anyway).
- **P-4 Production:** Printing Centre owns production queue/QA; Order Management integrates commercially; Operations only shows a cross-department board.

## Standing de-scopes (all tasks)
- No AI features (stub cards only) until AI backend exists.
- Offline = "read cached, flag stale" only — no sync engine in V1.
- No video/CCTV, no freeform window docking, no local-FS operations (System Guardian needs an OS host service).
- KivyMD limitations documented in `packages/doku_ui/DESIGN_SYSTEM.md` §8 (no OS accessibility bridge, no tab focus on buttons, no reduced-motion API).
