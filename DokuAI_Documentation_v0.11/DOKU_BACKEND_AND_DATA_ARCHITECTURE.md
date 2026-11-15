# Doku Backend & Data Architecture

## 1. Purpose

Defines the backend, database and data management architecture.

## 2. Backend Framework

Django is the primary backend framework.

Django REST Framework exposes authenticated APIs to desktop, web and future mobile clients.

The backend owns:

- Business rules.
- Validation.
- Authentication.
- Permissions.
- Authoritative transactions.
- Business workflows.
- Data integrity.

## 3. Platform Domains

Core platform domains include:

- Identity Service.
- Organisation Service.
- Authority Service.
- Data Service.
- API Gateway.
- Configuration Service.
- Service Discovery.
- Synchronisation Service.
- Trust Service.
- Deployment Service.

## 4. Business Domains

Business domains include:

- Customers.
- Products and services.
- Inventory.
- Sales.
- POS.
- Orders.
- Procurement.
- Finance.
- Production.
- Administration.
- Reporting.

Each domain must have defined ownership and interfaces.

## 5. Database Strategy

### SQLite

SQLite may be used for:

- Single-computer prototypes.
- Suitable embedded deployments.
- Local development and testing.

SQLite must not be used as a shared database file over a network for concurrent multi-user operation.

### PostgreSQL

PostgreSQL is the recommended production relational database for:

- Multi-user deployments.
- Local business servers.
- Central business services.
- Larger installations.

## 6. Data Ownership

Services own their domain records and expose approved interfaces.

Modules should not perform unrestricted writes to another module's data.

A modular monolith may initially use one physical database while preserving logical ownership boundaries.

## 7. File and Object Storage

Documents, images and other large assets should use managed filesystem or object storage.

Database records store:

- File metadata.
- Ownership.
- Permissions.
- Checksums.
- Storage references.
- Version information.

## 8. Events and Transactions

Use a transactional outbox to reliably publish events after database transactions.

Event consumers must be idempotent.

Cross-service workflows use durable state and compensating actions where a single database transaction cannot cover the entire workflow.

## 9. Database Migrations

Use versioned schema migrations.

Every release must consider:

- Upgrade compatibility.
- Data preservation.
- Migration testing.
- Backup requirements.
- Recovery procedures.

Business history and audit records must remain intact.