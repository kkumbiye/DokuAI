# Doku Data Privacy & Isolation

## 1. Purpose

This document defines how Doku protects business information and controls data sharing.

## 2. Data Categories

### Category A — Technical Telemetry

Examples:

- Software health.
- Application version.
- Resource usage.
- Diagnostic information.
- Service availability.

### Category B — Operational Intelligence

Examples:

- Approved aggregate statistics.
- Derived operational indicators.
- System performance information.

### Category C — Private Business Information

Examples:

- Customer records.
- Employee records.
- Financial information.
- Sales transactions.
- Supplier records.
- Business documents.
- Confidential communications.

## 3. Doku Prime Boundary

Doku Prime must never receive unrestricted access to private customer business data.

It may receive approved technical and operational telemetry under documented policy.

## 4. Privacy Gateway

All permitted transfers to cloud intelligence or external providers must pass through the Privacy Gateway.

The gateway enforces:

- Purpose restrictions.
- Data classification.
- Data minimisation.
- Business approval.
- Provider policy.
- Transfer logging.

## 5. Business Isolation

Shared infrastructure must enforce logical business isolation.

Dedicated infrastructure may be offered as a future deployment option.

Isolation must be tested rather than assumed from application conventions.

## 6. Ownership and Portability

Businesses retain ownership and practical access to their records.

Doku must support documented export and migration formats.

## 7. Retention and Deletion

Retention periods must be defined according to data type, business purpose and applicable legal requirements.

Deletion policies must account for:

- Active records.
- Backups.
- Archives.
- Connected services.
- Legal holds.

Deletion workflows must be transparent and auditable.