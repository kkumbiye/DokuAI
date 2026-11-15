# DokuAI — Version 0.7

## Doku Platform Integration Architecture (DPIA)

**Version:** 0.7  
**Status:** Approved  
**Parent milestone:** v0.6 — Doku Platform Core Architecture  
**Organisation:** DokuAI

---

## 1. Overview

Version 0.7 establishes the Doku Platform Integration Architecture (DPIA).

DPIA defines how Doku's foundational platform services communicate, coordinate operations, exchange information, execute workflows and recover from failures.

The purpose is to ensure that Doku operates as one integrated platform rather than a collection of disconnected services.

DPIA builds upon the ten foundational services established in v0.6.

## 2. Objectives

DPIA establishes:

- Standard communication between platform services.
- Formal service contracts and interfaces.
- Synchronous API communication.
- Asynchronous event-driven communication.
- Persistent cross-service workflows.
- Distributed transaction coordination.
- Reliable event delivery.
- Consistent security and permission enforcement.
- Local, central and cloud integration.
- Offline-first operation.
- Integration with Doku Intelligence Platform (DIP).
- Integration with Doku Autonomous Intelligence System (DAIS).
- Failure detection, recovery and monitoring.
- Central integration administration.

## 3. DPIA Components

DPIA establishes ten logical integration capabilities:

1. Service Contract Registry.
2. Integration Coordinator.
3. Event Integration Engine.
4. Workflow Integration Adapter.
5. Transaction Coordination Engine.
6. Integration State Manager.
7. Failure and Recovery Manager.
8. Integration Security Adapter.
9. Integration Monitoring Engine.
10. Integration Administration Centre.

These are logical architectural capabilities. They do not necessarily need to be implemented as ten independent applications or microservices.

## 4. Confirmed Architectural Decisions

All eighteen foundational decisions have been accepted.

| Decision | Description |
|---|---|
| DPI-001 | Establish Doku Platform Integration Architecture. |
| DPI-002 | Establish service-owned data boundaries. |
| DPI-003 | Require formal service contracts. |
| DPI-004 | Support synchronous API communication. |
| DPI-005 | Support asynchronous event-driven communication. |
| DPI-006 | Support persistent cross-service workflows. |
| DPI-007 | Establish standard event integration architecture. |
| DPI-008 | Use Saga-based coordination for appropriate distributed transactions. |
| DPI-009 | Support idempotency and durable event delivery. |
| DPI-010 | Integrate cross-service operations with Doku Authority Service. |
| DPI-011 | Enforce service authentication and Trust Service policies. |
| DPI-012 | Support local, central and cloud integration. |
| DPI-013 | Preserve local-first operation and offline workflows. |
| DPI-014 | Integrate DIP through approved APIs. |
| DPI-015 | Integrate DAIS through authorised events and workflows. |
| DPI-016 | Establish standard failure handling and recovery. |
| DPI-017 | Establish Integration Monitoring. |
| DPI-018 | Establish Doku Integration Administration Centre. |

## 5. Confirmed Implementation Recommendations

### 5.1 Modular Monolith First

Doku will initially use a modular Django backend.

Services will maintain clear internal boundaries, contracts and responsibilities.

The architecture must allow services to be separated into independent processes or deployments when necessary.

Doku will not begin with an unnecessarily complex collection of microservices.

### 5.2 Incremental Event Infrastructure

Doku will establish event-driven architecture from the beginning.

The initial implementation may use persistent database-backed event delivery.

A dedicated message broker can be introduced when operational requirements justify it.

### 5.3 Formal Integration Contracts

Services will use versioned contracts.

Automated integration and compatibility tests will protect the platform against breaking changes.

## 6. Relationship with Previous Architecture

DPIA builds upon:

- Doku Component Architecture.
- Doku Platform Core Architecture.
- Doku Identity Service.
- Doku Organisation Service.
- Doku Authority Service.
- Doku Data Service.
- Doku API Gateway.
- Doku Configuration Service.
- Doku Service Discovery.
- Doku Synchronisation Service.
- Doku Trust Service.
- Doku Deployment Service.

## 7. Relationship with Future Architecture

DPIA provides the integration foundation for:

- Doku Business Services.
- Doku Command Centre.
- Doku Workspace Manager.
- Doku Component Runtime.
- Doku Intelligence Platform.
- Doku Autonomous Intelligence System.
- Doku Agent Studio.
- Doku Human-AI Workforce System.
- Doku Network.
- Doku Creative Studio.
- Doku Business Administration.

## 8. Architecture Principles

1. Services own their responsibilities and authoritative records.
2. Communication must use approved contracts.
3. Business operations must not depend unnecessarily on central connectivity.
4. Important events must not be silently lost.
5. Retried operations must not create duplicate transactions.
6. Permissions must be checked throughout cross-service operations.
7. AI systems must use approved service interfaces.
8. Failure must be detectable and recoverable.
9. Integration activity must be observable and auditable.
10. Platform complexity must grow according to actual requirements.

---

**End of v0.7 README**