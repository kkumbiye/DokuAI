# Doku Version 1 Platform Requirements

## 1. Required Platform Foundations

Version 1 requires:

- Identity and authentication.
- One business organisation context.
- Role and permission enforcement.
- Basic authority and approval controls.
- Business data services.
- Database migrations.
- Versioned local APIs.
- Configuration.
- Audit trail.
- Local deployment foundation.
- Basic synchronisation interfaces for future use.
- Internal component lifecycle foundation.
- Essential workflow execution.
- Backup and restoration.

## 2. Application Architecture

The KivyMD desktop client communicates with a local Django backend through authenticated APIs.

The backend owns authoritative business logic and records.

## 3. Database Strategy

### Single-Computer Prototype

SQLite may be used if concurrency, durability and recovery requirements are satisfied.

### Multi-User Deployment

PostgreSQL is recommended for local server deployments with multiple concurrent users.

A SQLite database file must not be shared over a network as a multi-user database.

## 4. File Storage

Business files use managed storage.

The system maintains metadata and access controls for stored files.

## 5. Offline Operation

Essential local workflows must continue without internet.

Doku must clearly identify which external or cloud-dependent capabilities are unavailable offline.

## 6. Security

Version 1 requires:

- Secure authentication.
- Least privilege.
- Role-based permissions.
- Audit records.
- Protected secrets.
- Controlled data exports.
- Secure local communication.
- Tested backup procedures.

## 7. Accounting

Use double-entry accounting foundations and deterministic posting.

Local tax and statutory configurations require verification before compliance claims are made.

## 8. AI

AI is optional to essential business operations.

External AI processing requires:

- Approved provider routes.
- Privacy controls.
- Business permissions.
- User disclosure.

## 9. Extensibility

Version 1 should establish internal component boundaries and service contracts without attempting to build the complete public component marketplace.