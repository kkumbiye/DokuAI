# Doku Component Communication System (DCCS)

**Version:** 0.5  
**Status:** Architectural specification

## 1. Purpose

DCCS coordinates communication between Doku components and approved platform services.

Communication is centralised by default.

Controlled direct communication may be permitted where technically justified.

## 2. Communication Mechanisms

### Request/Response

Immediate information requests.

### Event Communication

Broadcasts relevant events to authorised subscribers.

### Command Communication

Requests controlled operations from services or components.

### Data Subscription

Allows authorised components to receive approved data updates.

### Workflow Communication

Coordinates multi-stage tasks.

### Intelligence Communication

Connects components to approved Doku AI capabilities.

## 3. Event Structure

Events should contain:

- Event ID.
- Event type.
- Business ID.
- Branch ID where relevant.
- Timestamp.
- Source component.
- Schema version.
- Event data.

## 4. Event Reliability

The architecture supports:

- Persistent event records where required.
- Unique event identifiers.
- Controlled retries.
- Duplicate detection.
- Schema versioning.
- Authorised subscriptions.
- Event history.

## 5. Communication Security

All communication must respect:

- Business isolation.
- Component identity.
- User authority.
- Permission rules.
- Data privacy.
- Approved network routes.

## 6. Example

POS publishes `Sale.Completed`.

Inventory Service processes the sale and updates authoritative stock records.

Inventory Guardian receives the relevant event and evaluates whether stock alerts are required.

Finance processes the sale through its own authorised workflow.

Components do not directly manipulate each other's internal records.