# Decision Record

Key decisions made during V1 development, with rationale. Architecture Decision Records ADR-001…051 in the DOKU spec corpus are all "Accepted" (ADR-045 "Proposed") and remain the baseline; this file records build-time choices on top of them.

## Build-time decisions

| # | Decision | Rationale |
|---|---|---|
| 1 | Platform package named `doku_platform/` instead of `platform/` | `platform` shadows the Python stdlib module. |
| 2 | `Sequence` table added (spec had no sequence table) | Reference numbers (`PREFIX-YYYY-NNNNNN`) need a concurrency-safe per-business counter; `next_reference` uses `select_for_update` in an atomic block. |
| 3 | `BackgroundTask` implemented in `doku_platform` with a 202-accepted `tasks/` API | Spec demands persistent background task state; V1 has no broker, so rows are claimed/finished by workers. |
| 4 | Refunds and Receipts have no direct `business` FK (scope via `sale`) | Adding non-nullable business columns post-hoc would have needed one-off defaults; sale already carries the scope. |
| 5 | Cash sessions implemented (PRD marks them SHOULD) | The "reconcile daily cash" workflow requires opening/closing/variance state. |
| 6 | `user_preferences` unique on (user, key) | Spec left uniqueness unspecified. |
| 7 | Tax rates never hard-coded | VAT rate stays configurable (GST Payable account 2100); tax amounts are computed server-side from inputs. PNG GST is a runtime configuration concern, not code. |
| 8 | `printing.approve` permission code used for quotation approval | The permission catalogue defines `printing.approve`; audit action codes (free-form) still say `printing.approve_quotation`. |
| 9 | Reporting module is read-only selectors, no tables | Reports aggregate other modules' data; no duplication of financial state. |
| 10 | Event names dotted `<domain>.<past_tense>` (`sale.completed`, `payment.received`) | Resolves conflicting naming conventions between docs. |
| 11 | Date/money display defaults `DD/MM/YYYY` and `PGK 1,234.56` | Docs leave format strings undefined; these suit the PNG market and are overridable via regional settings. |
| 12 | Journal references stored in `sales.journal_reference` and `expenses.journal` | Traceability from business documents to their journal entries without FK coupling across module boundaries. |
| 13 | JWT resolved before permission checks in `DokuMixin.initial` | DRF authentication runs before `request.doku_context` can be resolved; context resolution is now eager in `initial()` so permission checks see a populated context. |
| 14 | Modular monolith with lazy cross-module service imports | V1 single-process; lazy imports avoid circular dependencies and keep module boundaries honest (see `docs/engineering/MODULE_CONTRACTS.md`). |

## Deliberate omissions (per master plan non-goals)

No cloud sync, payroll, tax filing, bank integrations, multi-currency accounting, LAN/PostgreSQL multi-user (V1.2), external payment providers, component marketplace, DAIS autonomy, CCTV/video, fleet tracking, e-commerce, video editing, or multi-branch consolidation.
