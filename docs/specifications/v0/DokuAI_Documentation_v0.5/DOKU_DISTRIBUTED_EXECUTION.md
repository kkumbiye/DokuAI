# Doku Distributed Execution Layer (DDEL)

**Version:** 0.5  
**Status:** Technical architecture

## 1. Purpose

DDEL enables authorised Doku nodes to distribute and execute component tasks across local, central and cloud environments.

The architecture prioritises reliable task execution rather than transferring live software processes between computers.

## 2. Core Principle

Doku distributes tasks, not necessarily running processes.

A task contains sufficient persistent state and checkpoints to permit safe recovery or reassignment.

## 3. Doku Execution Coordinator

DEC coordinates distributed execution.

Responsibilities:

- Task assignment.
- Execution ownership.
- Node eligibility.
- Lease management.
- Failover.
- Recovery coordination.
- Execution history.

## 4. Node Eligibility

Before assignment, Doku evaluates:

- Node availability.
- Component availability.
- Component version.
- Business identity.
- Branch scope.
- Permissions.
- Hardware capability.
- Workload.
- Data availability.
- Deployment classification.

## 5. Execution Leases

A lease grants temporary task ownership to an authorised node.

Lease records include:

- Task ID.
- Node ID.
- Execution attempt.
- Lease start.
- Lease expiration.
- Ownership status.

## 6. Fencing Tokens

Each new execution owner receives a monotonically increasing fencing token.

Services accepting consequential results must validate the token.

Stale execution owners must not be allowed to commit outdated results.

## 7. Recovery Classifications

Tasks are classified as:

### Safely Resumable

Continue from a verified checkpoint.

### Restartable

Restart from the beginning when doing so cannot cause harmful side effects.

### Requires Reconciliation

Verify the previous operation's outcome before continuing.

## 8. Execution State Store

Maintains:

- Task identity.
- Business identity.
- Component identity.
- Component version.
- Execution owner.
- Execution attempt.
- Fencing token.
- Current status.
- Checkpoints.
- Input references.
- Output references.
- Permission context.
- Execution history.

Large files and business records remain in their appropriate storage systems.

## 9. Synchronisation

Doku synchronises task state and approved business operations.

Important transactions require unique identifiers and safe retry behaviour.

## 10. Conflict Resolution

Conflict handling must depend on data category.

Examples:

- Sales transactions: preserve unique transactions.
- Inventory movements: reconstruct from movements.
- Financial records: preserve transaction history and reconcile.
- Customer records: apply field-level rules.
- Employee records: apply authorised ownership rules.
- AI tasks: reconcile through execution ownership and checkpoints.

Doku must not silently discard valid business transactions.

## 11. Node Security

Every execution node must be authenticated and authorised.

Security controls include:

- Mutual authentication.
- Encrypted communication.
- Scoped credentials.
- Revocable identities.
- Business-specific encryption.
- Audited task transfers.
- Permission validation.

## 12. Distributed Execution Layer Services

Logical services:

1. Task Distribution Engine.
2. Execution Lease Manager.
3. Fencing Service.
4. Execution State Store.
5. Failover Manager.
6. Synchronisation Manager.
7. Conflict Resolver.
8. Node Authentication Service.

## 13. Reliability Principle

Business correctness takes priority over execution speed.

If Doku cannot establish whether an operation succeeded, it must reconcile the outcome before repeating the operation.