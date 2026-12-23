# Doku v0.7 Decision Register

## Doku Platform Integration Architecture

**Version:** 0.7  
**Status:** Approved  
**Decision authority:** DokuAI product architecture  
**Parent milestone:** v0.6 — Doku Platform Core Architecture

---

## 1. Purpose

This register records the architectural decisions approved for Doku Platform Integration Architecture.

All decisions listed below were accepted by the product owner.

## 2. Foundational Decisions

| ID | Decision | Status |
|---|---|---|
| DPI-001 | Establish Doku Platform Integration Architecture. | Confirmed |
| DPI-002 | Use service-owned data and clearly defined service boundaries. | Confirmed |
| DPI-003 | Require formal service contracts. | Confirmed |
| DPI-004 | Support synchronous API communication. | Confirmed |
| DPI-005 | Support asynchronous event-driven communication. | Confirmed |
| DPI-006 | Support persistent cross-service workflows. | Confirmed |
| DPI-007 | Establish a standard Doku Event Integration Architecture. | Confirmed |
| DPI-008 | Use Saga-based coordination for appropriate distributed transactions. | Confirmed |
| DPI-009 | Support idempotency and durable event delivery. | Confirmed |
| DPI-010 | Integrate cross-service operations with Doku Authority Service. | Confirmed |
| DPI-011 | Enforce service authentication and Trust Service policies. | Confirmed |
| DPI-012 | Support local, central and cloud integration. | Confirmed |
| DPI-013 | Preserve local-first operation and offline workflows. | Confirmed |
| DPI-014 | Integrate DIP through approved APIs. | Confirmed |
| DPI-015 | Integrate DAIS through authorised events and workflows. | Confirmed |
| DPI-016 | Establish standard failure handling and recovery. | Confirmed |
| DPI-017 | Establish Integration Monitoring. | Confirmed |
| DPI-018 | Establish Doku Integration Administration Centre. | Confirmed |

## 3. Implementation Architecture Decisions

### DPI-019 — Modular Monolith First

**Status:** Confirmed

Doku will initially use a modular Django backend with clear internal service boundaries.

The architecture must allow services to be extracted into independent processes or deployments when justified.

Doku will avoid premature microservice complexity.

### DPI-020 — Incremental Event Infrastructure

**Status:** Confirmed

Doku will establish event-driven architecture from the beginning.

The initial implementation may use a persistent database-backed event mechanism.

A dedicated message broker will be introduced when justified by operational requirements.

### DPI-021 — Formal Integration Contracts and Compatibility

**Status:** Confirmed

Doku services will use versioned contracts and automated compatibility tests.

Breaking changes require controlled versioning and migration planning.

## 4. Architectural Constraints

The following constraints apply to all DPIA implementations.

1. Services must respect their data ownership boundaries.
2. Services must communicate through approved interfaces.
3. Cross-service operations must respect permissions.
4. Important events must be durable.
5. Duplicate delivery must not create duplicate business effects.
6. Long-running workflows must preserve their state.
7. Financial and business history must not be silently erased.
8. AI systems must use approved service interfaces.
9. Offline operations must be reconciled safely.
10. Doku Prime must remain separated from private customer business data.
11. Third-party components must not bypass platform security.
12. Integration activity must be observable and auditable.

## 5. Decisions Reserved for Implementation

The following details are not yet final technology decisions:

- Exact message broker.
- Exact event transport protocol.
- Final event schema serialisation format.
- Final API documentation tooling.
- Final workflow persistence implementation.
- Final distributed transaction implementation.
- Final monitoring and tracing products.
- Exact retry and backoff parameters.
- Exact service extraction strategy.
- Production infrastructure sizing.

These will be assessed during v0.11 Technical Feasibility and Implementation Architecture.

## 6. Decision Change Policy

A confirmed decision may be changed when:

- New technical evidence emerges.
- Security requirements demand a change.
- Commercial feasibility requires adjustment.
- User requirements materially change.
- Testing identifies an architectural weakness.

Changes must be documented with:

- Original decision.
- Proposed change.
- Reason.
- Impact.
- Dependencies.
- Approval.
- Updated version.

## 7. Milestone Completion

Doku Platform Integration Architecture is approved.

The milestone establishes a common integration foundation for Doku's future business modules, intelligence systems, components and distributed installations.

---

**End of Decision Register**