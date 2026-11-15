# Doku Technical Architecture

## 1. Introduction

The Doku Technical Architecture translates the product vision into an implementable software system.

The architecture must support Doku's long-term ambitions without requiring the entire ecosystem to be built at once.

The initial engineering strategy is to establish a reliable local business application and progressively expand its capabilities.

## 2. Architecture Objectives

Doku must:

- Support local-first operation.
- Provide consistent business services.
- Support desktop and web clients.
- Maintain clear service boundaries.
- Protect private business data.
- Support future distributed deployment.
- Provide a secure component execution environment.
- Integrate AI without making essential operations dependent on it.
- Support future Doku Prime and DIP infrastructure.

## 3. Logical Architecture Layers

### Layer 1 — Client Layer

User-facing applications:

- KivyMD desktop application.
- Doku Web.
- Future mobile companion.

### Layer 2 — API Layer

Provides authenticated, versioned interfaces between clients and backend services.

### Layer 3 — Application Layer

Contains platform and business services.

Examples:

- Identity.
- Organisation.
- Authority.
- Customers.
- Inventory.
- POS.
- Finance.
- Orders.
- Procurement.
- Reporting.

### Layer 4 — Data Layer

Manages structured business records, files and application state.

### Layer 5 — Integration Layer

Manages:

- APIs.
- Events.
- Workflows.
- Synchronisation.
- External integrations.

### Layer 6 — Component Layer

Provides component discovery, installation, lifecycle management and isolated execution.

### Layer 7 — Intelligence Layer

Contains:

- Doku Local Intelligence.
- DokuAI Intelligence Platform.
- Doku Autonomous Intelligence System.

### Layer 8 — Infrastructure Layer

Provides:

- Deployment.
- Monitoring.
- Backup.
- Updates.
- Recovery.
- Resource management.

## 4. Initial Technology Direction

| Area | Recommended Technology |
|---|---|
| Primary language | Python |
| Desktop UI | KivyMD |
| Backend | Django |
| API | Django REST Framework |
| Initial API format | REST/JSON |
| API documentation | OpenAPI |
| Production relational database | PostgreSQL |
| Single-node prototype database | SQLite, where suitable |
| Source control | Git |
| Testing | Python testing framework and automated test suite |

Specific versions must be selected at implementation time using maintained, compatible releases.

## 5. Modular Monolith Strategy

Doku begins as a modular monolith.

The backend is one deployable application with clearly separated internal domains.

This avoids the complexity of operating many independent services before the product has sufficient users or workload.

Each domain must maintain:

- Defined responsibilities.
- Owned data.
- Service interfaces.
- Permission rules.
- Integration contracts.
- Tests.

## 6. Future Service Extraction

A module may become an independent service when justified by:

- Independent scaling requirements.
- Security isolation.
- Deployment independence.
- High availability requirements.
- Resource constraints.
- Operational complexity.

Microservices are not the starting point.

## 7. Reliability

Important workflows must use durable state, idempotency, audit and recovery.

POS, inventory, finance, order management and printing must not depend on AI availability.

## 8. Architecture Principle

Build the simplest reliable architecture that preserves the boundaries required by Doku's long-term design.