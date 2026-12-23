# DokuAI v0.5 — Architectural Decision Register

**Milestone:** Doku Component Architecture  
**Status:** Design milestone completed

This register distinguishes confirmed architectural decisions from proposals requiring future engineering validation.

---

## A. Component Runtime Decisions

| ID | Decision | Status |
|---|---|---|
| RT-001 | Support native, isolated extension and external service execution. | Confirmed |
| RT-002 | Third-party components execute in isolated environments. | Confirmed |
| RT-003 | Approved native components may receive controlled privileged access. | Confirmed |
| RT-004 | Central resource management and execution priorities. | Confirmed |
| RT-005 | Validate updates and support rollback where safe. | Confirmed |
| RT-006 | Support authorised continuous background execution. | Confirmed |
| RT-007 | Support local, central and cloud execution. | Confirmed |
| RT-008 | Unique execution identity for every installed component. | Confirmed |
| RT-009 | Dedicated Background Execution Engine. | Confirmed |
| RT-010 | Continuous, event-driven and scheduled execution. | Confirmed |
| RT-011 | Automatic component recovery. | Confirmed |
| RT-012 | Runtime Administration Centre. | Confirmed |
| RT-013 | Local-bound, centralised and distributed deployment. | Confirmed |
| RT-014 | Doku Execution Coordinator. | Confirmed |
| RT-015 | Distribute tasks rather than live processes. | Confirmed |
| RT-016 | Execution leases. | Confirmed |
| RT-017 | Fencing tokens. | Confirmed |
| RT-018 | Resumable, restartable and reconciliation-required tasks. | Confirmed |
| RT-019 | Persistent task state and checkpoints. | Confirmed |
| RT-020 | Domain-specific conflict resolution. | Confirmed |
| RT-021 | Authenticate and authorise execution nodes. | Confirmed |
| RT-022 | Doku Distributed Execution Layer. | Confirmed |

## B. Technical Architecture Decisions

| ID | Decision | Status |
|---|---|---|
| RT-023 | Multi-process runtime architecture. | Confirmed |
| RT-024 | Isolated Python execution environments for third-party components. | Confirmed |
| RT-025 | Official APIs instead of unrestricted database access. | Confirmed |
| RT-026 | Separate business data, component configuration and execution state. | Confirmed |
| RT-027 | Persistent background queues. | Confirmed |
| RT-028 | Publisher signatures and package integrity validation. | Confirmed |
| RT-029 | Platform abstraction layer. | Confirmed |
| RT-030 | Incremental runtime development. | Confirmed |
| RT-031 | KivyMD desktop interface. | Confirmed |
| RT-032 | Django backend framework. | Confirmed |
| RT-033 | Django REST Framework APIs. | Confirmed |
| RT-034 | Independent Django-supported web applications. | Confirmed |
| RT-035 | Shared desktop and web business services. | Confirmed |
| RT-036 | Local Django backend for Doku installations. | Confirmed |
| RT-037 | Component execution separated from Django request processing. | Confirmed |

## C. Developer Contract Decisions

| ID | Decision | Status |
|---|---|---|
| DC-001 | Formal component lifecycle API. | Confirmed |
| DC-002 | Standard component manifest. | Confirmed |
| DC-003 | KivyMD desktop and Django-compatible web UI adapters. | Confirmed |
| DC-004 | Standard Workspace API. | Confirmed |
| DC-005 | Approved Data Access APIs. | Confirmed |
| DC-006 | Standard communication and event APIs. | Confirmed |
| DC-007 | Permission declarations and runtime enforcement. | Confirmed |
| DC-008 | Official Doku Intelligence API. | Confirmed |
| DC-009 | Workflow API. | Confirmed |
| DC-010 | Unified Notification API. | Confirmed |
| DC-011 | Sandbox testing and validation. | Confirmed |
| DC-012 | Doku Component Developer Studio. | Confirmed |

## D. Marketplace Governance Decisions

| Decision | Status |
|---|---|
| Developers retain ownership of original component IP. | Confirmed |
| DokuAI receives necessary distribution rights. | Confirmed |
| DokuAI maintains final marketplace approval and security authority. | Confirmed |
| Transparent marketplace procedures and appeals. | Confirmed |
| Businesses retain access to business records after component suspension, discontinuation or licence expiry. | Confirmed |

## E. Technology Candidates Requiring Validation

The following are not final implementation commitments:

- Celery.
- Redis.
- Django Channels.
- gRPC.
- Containers.
- WebAssembly.
- Virtual machines.
- Specific package-signing libraries.
- Specific cross-platform isolation mechanisms.
- Specific desktop packaging technologies.

## F. Unresolved Commercial and Engineering Questions

1. Marketplace revenue-sharing percentages.
2. Supported payment providers.
3. Final component licensing terms.
4. Exact DCP binary/package specification.
5. Final manifest schema.
6. Final SDK API definitions.
7. Exact supported Python versions.
8. Production database topology.
9. Final message broker selection.
10. Final component isolation technology per operating system.
11. Detailed component migration and rollback specification.
12. Production deployment and scaling requirements.

---

## G. Milestone Completion

DokuAI v0.5 completes the design of the Doku Component Architecture milestone.

The architecture is ready to progress into subsequent detailed engineering design and prototype planning.

Design completion does not imply implementation completion.