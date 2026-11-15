# PC-08: Doku Synchronisation Service

**Status:** Designed  
**Decision Range:** PC-137–PC-159

## 1. Purpose

Synchronise and reconcile business information
across authorised Doku installations.

## 2. Architecture

Use distributed local-first synchronisation.

Support:

- Local-to-central.
- Central-to-local.
- Authorised branch-to-branch.
- Cloud and hybrid synchronisation.

Use hybrid topology with central coordination
and direct branch communication where appropriate.

## 3. Offline Operation

Essential business operations continue locally.

Pending changes remain in durable queues.

## 4. Data-Aware Synchronisation

Different data categories require different strategies.

Examples:

- Sales: immutable transaction records.
- Inventory: append-only movements.
- Finance: immutable history and reconciliation.
- Customer records: field-level reconciliation.
- Configuration: PC-06 controlled distribution.
- Documents: file versioning.
- Creative projects: asset and revision synchronisation.
- AI workflows: checkpoint synchronisation.

Universal last-write-wins is prohibited.

## 5. Change Identity

Each change has a unique identity including
business, origin node, record, actor, type,
schema version and correlation information.

## 6. Idempotency

Duplicate transmission must not create
duplicate business transactions.

## 7. Durable Queues

Maintain outgoing and incoming queues.

Records remain pending until durable acceptance
is confirmed by the receiving side.

## 8. Conflict Resolution

Support:

- Automatically Resolvable.
- Conditionally Resolvable.
- Requires Human Review.
- Rejected.
- Requires Reconciliation.

Businesses configure conflict policies within
mandatory integrity and security boundaries.

## 9. Financial Integrity

Preserve valid offline transactions.

Do not silently overwrite or discard sales,
financial or inventory movements.

## 10. Priority Management

Support Critical, High, Normal and Background
synchronisation priorities.

## 11. Bandwidth

Support compression, resumable transfers,
incremental transfer and bandwidth controls.

## 12. Files

Support file metadata, versions, integrity checks,
chunking and resumable transfers.

## 13. Security

Use authenticated and encrypted channels.

Respect business isolation and device revocation.

## 14. Prime Separation

Prime does not become an intermediary for
private business records.

## 15. Administration

Establish Doku Synchronisation Centre.

Maintain configurable synchronisation history,
acknowledgements and retention.

Significant events integrate with Trust Ledger.