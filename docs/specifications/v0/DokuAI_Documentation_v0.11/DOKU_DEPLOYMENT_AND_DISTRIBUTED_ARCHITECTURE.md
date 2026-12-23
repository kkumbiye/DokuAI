# Doku Deployment & Distributed Architecture

## 1. Purpose

Defines how Doku operates across individual computers, local business networks, multiple branches and cloud environments.

## 2. Deployment Profiles

### Profile A — Single Computer

Components:

- KivyMD desktop client.
- Local Django backend.
- Suitable local database.
- Managed file storage.
- Local workers.

Suitable for initial development and single-computer business operation.

### Profile B — Business LAN

Components:

- Local business server.
- Django backend.
- PostgreSQL.
- Multiple desktop clients.
- Background workers.
- Shared managed storage.

Suitable for businesses with multiple employees using Doku.

### Profile C — Multi-Branch

Components:

- Branch Doku Nodes.
- Central business services.
- Synchronisation services.
- Approved central reporting.
- Governed identity and authority.

Branch nodes support essential local operations during network interruptions.

### Profile D — Cloud

Business services and data are hosted in controlled cloud infrastructure.

Logical tenant isolation is mandatory.

### Profile E — Hybrid

Local branch nodes operate essential workflows while approved cloud services provide central functions, backup or AI inference.

## 3. Offline-First Architecture

Doku must define:

- Which operations work offline.
- Which operations are queued.
- Which operations require online authority.
- How records synchronise.
- How conflicts are resolved.

## 4. Distributed Execution

Doku distributes tasks rather than transferring live process memory.

Distributed execution uses:

- Durable task state.
- Leases.
- Fencing tokens.
- Checkpoints.
- Authenticated nodes.
- Idempotent execution.

## 5. Failure Handling

The architecture must account for:

- Network loss.
- Node failure.
- Stale credentials.
- Partial synchronisation.
- Duplicate messages.
- Conflicting updates.

Failures must be visible and recoverable.

Doku must not silently overwrite conflicting business records.

## 6. Scaling Strategy

Begin with a single-node modular deployment.

Introduce central services and distributed workers only when actual workload, reliability and availability requirements justify them.