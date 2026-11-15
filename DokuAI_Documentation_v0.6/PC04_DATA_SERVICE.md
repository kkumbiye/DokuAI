# PC-04: Doku Data Service

**Status:** Designed  
**Decision Range:** PC-052–PC-074

## 1. Purpose

Provide universal, secure and controlled business
data management across Doku.

## 2. Data Categories

- Structured data.
- Semi-structured data.
- Unstructured data.
- Files and objects.
- Analytical data.
- Operational state.
- Temporary cache.

## 3. Database Direction

SQLite is suitable for appropriate local installations.

PostgreSQL is the primary candidate for multi-user
and cloud environments.

Multiple Django instances must not share a SQLite
database over a network.

## 4. Hosting Models

- Doku Local.
- Doku Cloud.
- Doku Hybrid.

All use common data service architecture.

## 5. Business Isolation

Maintain strict business data isolation.

Use business-specific encryption keys.

Enterprise customers may receive dedicated
database or infrastructure arrangements.

## 6. Data Access

Provide standardised permission-controlled APIs.

Third-party components must not receive unrestricted
database access.

## 7. File and Object Storage

Provide an abstraction for:

- Documents.
- Images.
- Creative projects.
- Scanned files.
- Business attachments.
- Backups.

## 8. Versioning

Support historical records and versioning.

Financial transactions should preserve immutable
history and corrective entries.

Inventory movements should be reconstructable.

Documents and creative projects should support
revision histories.

## 9. Retention

Support configurable retention and archival policies.

Lifecycle states:

- Active.
- Inactive.
- Archived.
- Under review.
- Eligible for deletion.

Legal holds must be supported.

## 10. Backup and Recovery

Support configurable backup policies.

Destinations may include:

- Local storage.
- Business servers.
- Approved cloud storage.
- Approved external storage.

Establish Doku Recovery Centre.

## 11. Portability

Support complete business data export and migration.

Establish Doku Business Data Package (DBDP).

Packages should preserve relationships, schemas,
files and integrity information.

## 12. Search and Integrity

Provide data indexing, search and integrity validation.

## 13. Schema Registry

Maintain data schema definitions and versions.

## 14. Prime Separation

Doku Prime control-plane access must remain
separate from private business data access.

## 15. Configuration

Businesses configure backup destinations,
schedules and retention alongside managed services.