# Doku Identity, Authority & Access Control

## 1. Purpose

This document defines how Doku identifies users and system actors and controls access to business resources.

## 2. Identity Types

Distinct authenticated identities are required for:

- Human users.
- Devices and nodes.
- AI agents.
- Components.
- Internal services.
- External integrations.

## 3. Authentication

Doku must use established authentication and cryptographic mechanisms.

Requirements include:

- Secure credential storage.
- Session controls.
- Account recovery.
- Device identity.
- Credential revocation.
- Protection against unauthorised access.

Exact authentication mechanisms are selected during implementation according to deployment and risk.

## 4. Authorisation

Doku combines:

- Role-Based Access Control (RBAC).
- Attribute-Based Access Control (ABAC).
- Organisational context.
- Doku Authority Service.
- Approval policies.

Access decisions may consider:

- Organisation.
- Legal entity.
- Branch.
- Department.
- User role.
- Resource.
- Requested action.
- Current context.
- Approval requirements.

## 5. Separate Permission Types

Doku distinguishes:

### View Permission
Permission to see information.

### Initiate Permission
Permission to begin an action or workflow.

### Approval Authority
Permission to approve a requested action.

### Execution Permission
Permission to carry out an approved action.

A user may have one permission without having the others.

## 6. Approval Management

Approval limits and escalation rules are configurable.

Examples:

- A branch manager may approve routine expenses.
- A regional manager may approve purchases up to a defined threshold.
- Larger purchases may require owner approval.

AI agents and components cannot approve their own restricted actions.

## 7. Audit

Significant actions must record:

- Actor identity.
- Action.
- Target resource.
- Time.
- Outcome.
- Relevant approval reference.

Audit records must be protected against unauthorised modification.