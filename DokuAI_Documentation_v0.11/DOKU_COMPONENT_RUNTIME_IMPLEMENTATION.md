# Doku Component Runtime Implementation

## 1. Purpose

The Doku Component Runtime (DCR) manages the lifecycle and execution of Doku components.

It provides a controlled environment for native and third-party extensions.

## 2. Execution Classes

### Class 1 — Native Trusted Components

Components developed and maintained by DokuAI.

### Class 2 — Isolated Extension Components

Third-party or independently developed components operating under restricted permissions.

### Class 3 — External Service Components

Components that communicate with independently hosted services through authenticated APIs.

## 3. Runtime Separation

Component execution must not run unrestricted inside ordinary Django request processing.

Components should execute through separate processes or services and communicate through authenticated component APIs.

## 4. Package Contract

Every component package declares:

- Component identity.
- Publisher.
- Version.
- Compatibility.
- Dependencies.
- Permissions.
- Data access.
- Network requirements.
- Entry points.
- Resource requirements.

Packages must be signed and integrity-checked.

## 5. Isolation

The runtime should use:

- Least-privilege operating-system identities.
- Filesystem restrictions.
- Network restrictions.
- Process isolation.
- Resource limits.
- Container or platform-specific sandboxing where appropriate.

A Python virtual environment isolates dependencies but does not provide a security boundary.

## 6. Component Lifecycle

Discover
→ Verify
→ Approve
→ Install
→ Configure
→ Activate
→ Monitor
→ Update or Rollback
→ Disable or Remove.

## 7. Reliability

The runtime must support:

- Persistent task state.
- Leases.
- Idempotency.
- Checkpoints.
- Retries.
- Cancellation.
- Crash recovery.

## 8. Business Data Protection

Suspending a component or allowing its licence to expire must not remove a business's access to its own records.

## 9. Future Development

The following capabilities are staged beyond the initial local runtime:

- Full component marketplace.
- Distributed component execution.
- Advanced developer tooling.
- Multi-node runtime management.
- Automated marketplace governance.