# Doku Event Integration Architecture

**Document ID:** DPIA-003  
**Version:** 0.7  
**Status:** Approved

---

## 1. Introduction

Doku uses event-driven architecture to allow services to respond to business and platform activities.

An event represents something that has happened.

Examples:

- A sale has been completed.
- A payment has been received.
- Stock has fallen below a threshold.
- A purchase order has been approved.
- A printing job has been completed.
- A device has disconnected.
- A component has been deployed.

Events allow interested services to respond without requiring the originating service to know every dependent service.

## 2. Event Integration Engine

The Event Integration Engine manages:

- Event registration.
- Event publication.
- Event subscriptions.
- Event routing.
- Delivery.
- Retry.
- Deduplication.
- Failure handling.
- Event monitoring.

## 3. Event Producers

A producer is a service that publishes an event.

Examples:

| Producer | Example event |
|---|---|
| POS | SaleCompleted |
| Inventory | StockBelowReorderLevel |
| Finance | PaymentReceived |
| Procurement | PurchaseOrderApproved |
| Business Services | PrintJobCompleted |
| Workforce | EmployeeTaskCompleted |
| Device Manager | DeviceDisconnected |
| Deployment Service | ComponentDeployed |

## 4. Event Consumers

A consumer subscribes to events relevant to its responsibilities.

For example, when POS publishes `SaleCompleted`, the following services may subscribe:

- Inventory.
- Finance.
- CRM.
- Business Intelligence.
- DAIS.

Each consumer processes the event according to its own permissions and responsibilities.

## 5. Standard Event Structure

Doku events should use a standard envelope.

Example:

{
  "event_id": "unique-event-id",
  "event_type": "SaleCompleted",
  "event_version": "1.0",
  "business_id": "business-id",
  "source_service": "doku.pos",
  "occurred_at": "2026-11-13T10:00:00Z",
  "correlation_id": "workflow-id",
  "entity_type": "sale",
  "entity_id": "sale-id",
  "payload": {},
  "classification": "business-confidential"
}

The example is illustrative. Final schemas will be defined during technical implementation.

## 6. Event Categories

### 6.1 Business Events

Represent business operations.

Examples:

- SaleCompleted.
- PaymentReceived.
- CustomerCreated.
- StockAdjusted.
- PurchaseOrderCreated.

### 6.2 Workforce Events

Represent workforce activity.

Examples:

- EmployeeTaskAssigned.
- EmployeeTaskCompleted.
- AgentTaskCompleted.
- ApprovalRequested.
- ApprovalGranted.

### 6.3 Platform Events

Represent platform activity.

Examples:

- DeviceRegistered.
- DeviceDisconnected.
- ComponentInstalled.
- ComponentUpdated.
- ServiceUnavailable.

### 6.4 Security Events

Represent security-related activity.

Examples:

- AuthenticationFailed.
- PermissionDenied.
- SuspiciousFileDetected.
- DeviceRevoked.
- UnauthorisedTransferAttempt.

## 7. Event Delivery

Important events must be delivered reliably.

Doku will use durable event storage and controlled delivery.

The initial implementation may use a database-backed event mechanism.

A dedicated message broker may be introduced later.

### Delivery considerations

- Events must not be silently discarded.
- Consumers must handle duplicate delivery.
- Failed deliveries must be recorded.
- Retry must be controlled.
- Invalid events may be quarantined.
- Event processing must be auditable where appropriate.

## 8. Transactional Outbox

Doku should use a transactional outbox pattern for important business events.

This means a business operation and its corresponding event record are committed together.

Example:

A sale is recorded.

Within the same database transaction:

1. The sale record is saved.
2. An event record is placed in the outbox.

A separate event dispatcher later delivers the event.

This prevents a situation where the sale is saved but its event is lost because the application crashes immediately afterward.

The exact implementation must respect the relevant service's data ownership boundary.

## 9. Idempotent Event Processing

A consumer must be able to recognise whether it has already processed an event.

Every event has a unique ID.

Consumers maintain processing records or equivalent safeguards.

If the same event arrives again, the consumer must avoid repeating the same business effect.

Example:

An inventory consumer receives the same `SaleCompleted` event twice.

It must not subtract the sold quantity twice.

## 10. Event Ordering

Not all events require strict global ordering.

Where ordering matters, Doku should preserve the required sequence within the relevant business entity or partition.

Example:

Inventory movements for one product at one branch may require a defined order.

Doku should avoid imposing expensive global ordering where it is unnecessary.

## 11. Event Subscription Management

Authorised services and components may subscribe to approved event types.

Subscriptions must declare:

- Consumer identity.
- Event types.
- Business scope.
- Branch scope.
- Required permissions.
- Data requirements.
- Delivery preferences.
- Retry policy.

Third-party components must only receive events they are authorised to access.

## 12. Integration with DAIS

DAIS uses events to initiate proactive intelligence.

Example:

1. POS records a sale.
2. `SaleCompleted` is published.
3. Inventory evaluates the updated stock position.
4. Stock falls below the reorder threshold.
5. `StockBelowReorderLevel` is published.
6. Inventory Agent receives the event.
7. The agent prepares a recommendation.
8. Procurement receives an approved request to prepare a purchase order.

Agents do not bypass the Authority Service.

## 13. Offline Event Generation

Local Doku installations may generate events while disconnected.

These events remain stored locally.

When connectivity returns:

1. The installation reconnects.
2. Identity and authorisation are verified.
3. Events are synchronised.
4. Duplicate IDs are detected.
5. Consumers process valid events.
6. Conflicts are reconciled according to domain rules.

## 14. Event Monitoring

Doku monitors:

- Published event counts.
- Delivery success.
- Delivery failures.
- Processing delays.
- Retry counts.
- Duplicate detection.
- Quarantined events.
- Consumer availability.

## 15. Architectural Principle

**Business events are durable records of things that happened, not temporary notifications that may disappear without trace.**

---

**End of Document**