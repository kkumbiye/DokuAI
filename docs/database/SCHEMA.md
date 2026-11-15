# Database Reference

Doku V1 uses SQLite at `.data/doku.sqlite3` (single-node; never on a network share). PostgreSQL is the planned V1.2 engine — all models are written to be engine-neutral.

- **Primary keys:** UUID (`uuid4` defaults) on every table.
- **Money:** `DecimalField(max_digits=18, decimal_places=2)`; quantities 3 dp. No floats anywhere.
- **Timestamps:** UTC (`USE_TZ = True`).
- **No soft-delete columns:** records are lifecycle-managed via `status` fields and archival only. Financial and audit records are immutable (reversed/adjusted, never edited or deleted).
- **Reference numbers:** `PREFIX-YYYY-NNNNNN`, allocated by `doku_platform.database.sequences.next_reference` inside an atomic block (`select_for_update` on a per-business sequence row) — concurrency-safe.
- **Business isolation:** every business record carries `business_id`; transactional records also carry `branch_id`. All queries filter on business scope from the request's business context.
- **Explicit table names:** every model sets `Meta.db_table` (plural snake_case).
- **No business logic in signals.** All rules live in domain services.

## Tables by module

| Module | Tables |
|---|---|
| organisation | businesses, legal_entities, branches, departments |
| identity | users, business_memberships, roles, permissions, role_permissions, user_role_assignments, approval_rules, approval_records |
| customers | customers, customer_contacts, customer_accounts, customer_account_transactions |
| products | product_categories, products, product_barcodes |
| services_catalogue | services |
| suppliers | suppliers, supplier_contacts |
| inventory | stock_locations, stock_balances, stock_movements, stock_adjustments, stock_adjustment_items, stocktakes, stocktake_items |
| sales | sales, sale_items, receipts, refunds |
| payments | payments, cash_sessions |
| orders | orders, order_items, order_status_history, fulfilment_records |
| printing | printing_jobs, printing_specifications, printing_quotations, printing_production_records, printing_quality_checks, printing_job_files |
| procurement | purchase_requests, purchase_orders, purchase_order_items, goods_receipts, goods_receipt_items |
| finance | accounts, financial_periods, journals, journal_lines, expenses, receivables, payables |
| administration | tasks, checklists, checklist_items |
| notifications | notifications |
| documents | file_references, documents |
| reporting | *(read-only aggregates; no tables)* |
| audit | audit_events (immutable) |
| configuration | business_settings, user_preferences, integration_configurations |
| platform (doku_platform) | sequences, event_outbox, idempotency_records, background_tasks |

## Integrity rules

- **Double-entry:** `journal_lines` enforce `debit_amount >= 0` and `credit_amount >= 0` via CHECK constraints; the Finance service refuses to post unbalanced journals (`UNBALANCED_JOURNAL`). Posted journals are immutable — corrections are reversals.
- **Inventory:** `stock_balances` always reconcile to the append-only `stock_movements` ledger. Clients never set stock balances or authoritative totals; only domain services write them.
- **Financial writes** (journals, expenses, sale/expensive posting) go only through `modules.finance.services`.
- **Refunds/receipts** scope via their `sale` (no direct business FK).

## Migrations

Migrations are committed, never deleted. All applied in order: platform apps (platform_core, platform_events, platform_security) → identity, organisation → catalogue/customer/supplier modules → inventory, finance, administration-suite modules → sales, payments, orders, printing, procurement.
