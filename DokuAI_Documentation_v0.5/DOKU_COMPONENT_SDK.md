# Doku Component SDK

**Version:** 0.5  
**Status:** Architectural specification

## 1. Purpose

The Doku Component SDK provides the official development interfaces and tools required to create components for Doku.

It abstracts internal platform complexity and provides standardised access to Doku capabilities.

Python is the first official SDK language.

Additional programming languages may be supported later.

## 2. SDK Architecture

The SDK consists of modular API packages.

### 2.1 Component Core API

Handles:

- Component identity.
- Registration.
- Initialisation.
- Activation.
- Suspension.
- Resumption.
- Shutdown.
- Lifecycle events.

### 2.2 Manifest API

Provides:

- Manifest structure.
- Manifest validation.
- Capability declarations.
- Dependency declarations.
- Compatibility declarations.
- Permission declarations.

### 2.3 Component UI API

Supports approved interface technologies.

Initial direction:

- KivyMD for desktop interfaces.
- Django-compatible web interfaces.
- Headless components without direct interfaces.

### 2.4 Workspace API

Provides integration with Doku Workspace Manager.

Capabilities:

- Docking.
- Floating.
- Detaching.
- Resizing.
- Minimising.
- Restoring.
- Workspace state management.

### 2.5 Data Access API

Provides authorised access to business services.

Examples:

- Inventory.
- Sales.
- Finance.
- Customers.
- Employees.
- Suppliers.
- Procurement.
- Documents.
- Devices.
- Organisation.

### 2.6 Communication API

Provides standardised component communication.

### 2.7 Event API

Supports:

- Event subscription.
- Event publishing.
- Event handling.
- Event versioning.
- Event filtering.

### 2.8 Permission API

Provides access to permission declarations and runtime authorisation checks.

### 2.9 Intelligence API

Provides approved access to:

- Language AI.
- Vision AI.
- Creative AI.
- Speech AI.
- Voice AI.
- Document AI.
- Business AI.
- Coding AI.

### 2.10 Workflow API

Supports:

- Task submission.
- Workflow registration.
- Progress reporting.
- Checkpoints.
- Approval requests.
- Cancellation.
- Workflow results.

### 2.11 Notification API

Provides standardised notifications to authorised users and roles.

### 2.12 Testing API

Supports:

- Manifest validation.
- API testing.
- Permission testing.
- Runtime testing.
- Security testing.
- Sandbox simulation.

---

## 3. SDK Versioning

The SDK must be versioned independently of Doku application releases.

Recommended approach:

Semantic versioning:

`MAJOR.MINOR.PATCH`

Example:

`1.2.3`

- MAJOR: Breaking changes.
- MINOR: Backward-compatible functionality.
- PATCH: Backward-compatible corrections.

Components must declare their supported SDK versions.

DokuAI should provide API deprecation notices and migration guidance.

---

## 4. SDK Development Principles

1. Stable interfaces.
2. Explicit permissions.
3. Minimal dependencies.
4. Consistent error handling.
5. Cross-platform support where feasible.
6. Documented APIs.
7. Testability.
8. Backward compatibility where practical.
9. Secure defaults.
10. No unrestricted database access.

---

## 5. Developer Access

The SDK supports:

- DokuAI internal developers.
- Business developers creating private components.
- Approved third-party developers.
- Commercial component publishers.

Each developer category receives access appropriate to its responsibilities.