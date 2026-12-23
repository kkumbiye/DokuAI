# Doku Platform Integration Architecture

**Document ID:** DPIA-001  
**Version:** 0.7  
**Status:** Approved

---

## 1. Introduction

Doku is designed as a universal business operating environment consisting of interconnected platform services, business modules, AI systems, components and distributed installations.

Each service has a specific responsibility.

However, business operations frequently require several services to work together.

For example, completing a sale may require:

1. Doku POS to record the transaction.
2. Doku Inventory Service to record stock movement.
3. Doku Finance Service to update financial records.
4. Doku Customer Service to update customer history.
5. Doku Analytics to update business reporting.
6. Doku Autonomous Intelligence System to evaluate relevant business events.

Without a defined integration architecture, these services could become tightly coupled, unreliable or difficult to maintain.

DPIA provides the formal architecture for coordinating these interactions.

## 2. Architectural Objective

The primary objective is:

**Enable Doku's services to operate independently while cooperating reliably as one integrated platform.**

DPIA must support:

- Independent service development.
- Standardised communication.
- Reliable information exchange.
- Cross-service business operations.
- Distributed execution.
- Local-first operation.
- Cloud integration.
- Failure recovery.
- Security enforcement.
- Future expansion.

## 3. Integration Architecture Model

Doku will use a distributed integration architecture with formal service contracts and controlled coordination.

The architecture will not require every operation to pass through one central integration service.

Instead, services communicate through approved interfaces and integration mechanisms.

### 3.1 Architectural layers

#### Layer 1: Platform Services

The ten foundational services established in v0.6.

Each service owns its responsibilities and authoritative records.

#### Layer 2: Integration Layer

Coordinates communication and operations between services.

Includes:

- Service Contract Registry.
- Integration Coordinator.
- Event Integration Engine.
- Workflow Integration Adapter.
- Transaction Coordination Engine.
- Integration State Manager.
- Failure and Recovery Manager.
- Integration Security Adapter.
- Integration Monitoring Engine.
- Integration Administration Centre.

#### Layer 3: Business Services

Examples:

- POS.
- Inventory.
- Finance.
- CRM.
- Procurement.
- Marketing.
- Business Administration.
- Business Intelligence.
- Printing Operations.

#### Layer 4: Intelligence Services

Includes:

- Doku Intelligence Platform.
- Doku AI Orchestrator.
- Doku Autonomous Intelligence System.
- Doku Agent Studio.
- Specialised AI agents.

#### Layer 5: User and Application Interfaces

Includes:

- KivyMD desktop application.
- Django-powered web applications.
- Doku Command Centre.
- Doku Workspace Manager.
- Doku mobile interfaces when introduced.

## 4. Ten DPIA Capabilities

### DPI-01: Service Contract Registry

Maintains the official contracts published by platform services.

A contract describes how another service may communicate with a service.

### DPI-02: Integration Coordinator

Coordinates operations requiring multiple services.

It manages dependencies, communication sequences and operation status.

### DPI-03: Event Integration Engine

Distributes approved business and platform events to subscribed services.

### DPI-04: Workflow Integration Adapter

Connects long-running workflows with the integration architecture.

It supports persistent execution, checkpoints, interruptions and recovery.

### DPI-05: Transaction Coordination Engine

Coordinates multi-service business transactions.

It supports Saga-based workflows and compensating actions where appropriate.

### DPI-06: Integration State Manager

Maintains the state of integration operations.

It records progress, dependencies, delivery status and recovery checkpoints.

### DPI-07: Failure and Recovery Manager

Coordinates retries, fallback procedures, recovery and reconciliation.

### DPI-08: Integration Security Adapter

Connects integration operations with Doku Identity, Authority and Trust services.

### DPI-09: Integration Monitoring Engine

Monitors service availability, event delivery, workflow progress, failures and performance.

### DPI-10: Integration Administration Centre

Provides authorised administrators with visibility and management capabilities.

## 5. Communication Methods

Doku supports three primary communication methods.

### 5.1 Synchronous API Communication

A service sends a request and receives a response.

Example:

Doku POS requests the current selling price of a product from Inventory or Pricing services.

Suitable for:

- Immediate data retrieval.
- Validation.
- Permission checks.
- Short operations.
- User-facing requests requiring an immediate response.

Synchronous communication must not be used unnecessarily for long-running tasks.

### 5.2 Asynchronous Event Communication

A service publishes an event.

Other services subscribe to events relevant to their responsibilities.

Example:

A sale is completed.

The POS publishes:

`SaleCompleted`

Interested services receive the event.

Possible subscribers:

- Inventory.
- Finance.
- CRM.
- Analytics.
- DAIS.

The original POS operation does not need to wait for every subscriber to finish its work.

### 5.3 Persistent Workflow Communication

Some operations require several stages and may take minutes, hours or days.

Example:

Purchase approval:

1. Inventory identifies low stock.
2. Inventory Agent prepares a purchase recommendation.
3. Procurement creates a draft purchase order.
4. Manager reviews the order.
5. Owner approval is requested if the value exceeds delegated authority.
6. Procurement submits the approved order.
7. Finance records the expected liability.
8. Inventory updates expected deliveries.

The workflow must retain its state if a device disconnects or a service becomes temporarily unavailable.

## 6. Service-Owned Data Architecture

Each service remains responsible for its authoritative records.

Other services must use approved interfaces rather than directly modifying another service's database tables.

The Doku Data Service provides common data infrastructure and governance capabilities.

It does not remove service ownership boundaries.

### Important distinction

Shared infrastructure does not mean unrestricted shared database access.

Doku must preserve:

- Data ownership.
- Data isolation.
- Access permissions.
- Validation rules.
- Auditability.
- Versioning.
- Recovery procedures.

## 7. Integration with Doku Intelligence Platform

DIP integrates with business and platform services through approved APIs.

AI models do not receive unrestricted database access.

The AI Orchestrator determines the required capabilities and coordinates execution.

Example:

An owner asks:

"Show me which products are losing money."

The workflow may involve:

1. Authority Service verifies access.
2. Finance provides approved cost and financial information.
3. Sales provides sales records.
4. Inventory provides relevant stock information.
5. Business Intelligence calculates relevant metrics.
6. Doku AI explains the results.

Deterministic financial calculations remain the responsibility of trusted business services.

AI explains and assists; it does not invent financial figures.

## 8. Integration with DAIS

DAIS receives authorised events and initiates approved workflows.

Example:

`StockBelowReorderLevel`

The Inventory Agent may:

1. Receive the event.
2. Retrieve authorised stock information.
3. Examine stock movement.
4. Consider supplier lead times.
5. Prepare a recommendation.
6. Request approval where necessary.

DAIS does not bypass the Authority Service or business approval policies.

## 9. Local, Central and Cloud Integration

DPIA must support three deployment environments.

### Local

Services operate within a business's local installation or local network.

### Central

Business services operate in an authorised central business environment.

### Cloud

Approved services operate in cloud infrastructure.

These environments may cooperate through Doku Network and approved integration mechanisms.

## 10. Offline-First Integration

A temporary loss of connectivity must not unnecessarily stop essential business operations.

Where supported, local services continue working.

Important events are stored locally until delivery becomes possible.

Examples:

- Sales.
- Inventory movements.
- Printing jobs.
- Customer orders.
- Cashbook transactions.
- Employee tasks.
- Local reports.

The Synchronisation Service coordinates subsequent reconciliation.

## 11. Security

Every integration operation must respect:

- Business identity.
- User identity.
- Service identity.
- Device identity.
- Branch scope.
- Permission boundaries.
- Data-hosting policy.
- Trust policies.

An authenticated service is not automatically authorised to perform every operation.

## 12. Integration Monitoring

Doku must monitor:

- Service availability.
- API response status.
- Event delivery.
- Workflow completion.
- Integration failures.
- Queue delays.
- Authentication failures.
- Version compatibility.
- Recovery activity.

Monitoring should help administrators identify and resolve operational problems.

## 13. Architecture Rule

No business module, AI agent or third-party component may bypass the established integration and security contracts to perform unauthorised operations.

---

**End of Document**