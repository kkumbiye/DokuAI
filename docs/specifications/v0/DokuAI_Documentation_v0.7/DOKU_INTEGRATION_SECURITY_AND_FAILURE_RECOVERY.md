# Doku Integration Security and Failure Recovery

**Document ID:** DPIA-005  
**Version:** 0.7  
**Status:** Approved

---

## 1. Purpose

This document defines the security and recovery requirements governing communication between Doku platform services.

Integration must not become a route around Doku's identity, authority, privacy or trust architecture.

## 2. Security Integration

Every cross-service operation must be authenticated and authorised.

Doku uses the foundational security services established in v0.6.

These include:

- Doku Identity Service.
- Doku Authority Service.
- Doku Trust Service.
- Doku API Gateway.
- Doku Data Service.

## 3. Service Authentication

Services must have identifiable service identities.

A service must not be trusted merely because it runs inside the same installation or network.

Authentication must establish:

- Calling service identity.
- Receiving service identity.
- Business identity.
- Relevant device or node identity.
- Credential validity.
- Credential scope.

## 4. Authorisation

Authentication does not automatically grant permission.

The Authority Service evaluates whether the operation is permitted.

Checks may include:

- User permissions.
- Agent permissions.
- Service permissions.
- Business membership.
- Branch restrictions.
- Approval limits.
- Data classification.
- Deployment environment.
- Current policy.

## 5. Least Privilege

Services must receive only the access required for their responsibilities.

Examples:

- Inventory may read relevant sales information.
- Finance may access approved financial records.
- Marketing may use approved product information.
- An Inventory Agent may prepare a purchase order but not approve it.
- A third-party component may access only explicitly granted APIs.

## 6. Data Protection

Integration payloads must follow Doku's data classification and privacy rules.

Controls include:

- Encryption in transit.
- Approved storage.
- Access restrictions.
- Data minimisation.
- Retention rules.
- Audit records.
- Secure credential handling.

Sensitive business information must not be sent to unapproved services or AI providers.

## 7. Doku Prime Separation

Doku Prime remains separated from private customer business data.

Integration architecture must preserve the control-plane and business-data-plane separation.

Prime may receive approved technical and operational telemetry.

It must not gain unrestricted access to:

- Financial records.
- Customer records.
- Employee records.
- Business documents.
- Inventory records.
- Private communications.
- Creative projects.
- Authentication secrets.

AI processing of private information must follow the approved Doku Privacy and Trust Architecture.

## 8. Failure Categories

Doku recognises several integration failure categories.

### 8.1 Service Unavailable

A required service cannot be reached.

Response:

- Retry according to policy.
- Queue eligible work.
- Notify monitoring systems.
- Preserve workflow state.

### 8.2 Network Disconnection

A node loses connectivity.

Response:

- Continue supported local operations.
- Store pending events.
- Retain local transaction records.
- Synchronise when connectivity returns.

### 8.3 Authentication Failure

Credentials are invalid, expired or revoked.

Response:

- Reject the operation.
- Record the security event.
- Do not bypass authentication.
- Require authorised recovery.

### 8.4 Permission Failure

The operation is not authorised.

Response:

- Reject the operation.
- Record the denial where appropriate.
- Notify the user or workflow.
- Request approval only when policy allows.

### 8.5 Invalid Event

An event does not match its declared schema or security requirements.

Response:

- Reject or quarantine the event.
- Record the reason.
- Alert authorised administrators.
- Do not silently process invalid data.

### 8.6 Version Incompatibility

A service cannot safely communicate with another service version.

Response:

- Reject incompatible operations.
- Use an approved compatible version if available.
- Request migration or update.
- Preserve existing records.

### 8.7 Duplicate Delivery

The same event or request arrives more than once.

Response:

- Detect duplicate identity.
- Avoid repeating business effects.
- Return or record the existing result.

## 9. Retry Policy

Retries must be controlled.

A retry policy should consider:

- Failure category.
- Retry count.
- Delay between attempts.
- Maximum retry period.
- Operation type.
- Idempotency support.
- External side effects.

Not every operation should be retried automatically.

For example, before resubmitting a purchase order, Doku must establish whether the supplier already received the original submission.

## 10. Recovery Strategy

Recovery may involve:

- Restarting a service.
- Resuming a workflow.
- Replaying an event.
- Reconstructing state from checkpoints.
- Reassigning an execution task.
- Reconciling business records.
- Requesting human intervention.

## 11. Quarantine

Invalid or repeatedly failing messages may be placed in a quarantine area.

Quarantined items must retain:

- Original identity.
- Source.
- Failure reason.
- Attempt history.
- Timestamp.
- Relevant diagnostic information.

Only authorised processes or administrators may release or discard quarantined items.

## 12. Monitoring and Alerting

Doku must monitor:

- Service failures.
- Authentication failures.
- Permission denials.
- Event delays.
- Workflow failures.
- Queue growth.
- Retry exhaustion.
- Compatibility errors.
- Recovery activity.
- Security incidents.

Alerts must be prioritised according to severity.

## 13. Human Intervention

Some failures require human decisions.

Examples:

- Conflicting financial records.
- Uncertain supplier submission status.
- Disputed inventory movements.
- Failed external payment operations.
- Suspicious data transfers.

Doku must clearly explain the issue and provide available recovery actions.

## 14. Auditability

Significant integration operations must be recorded in Doku Trust Ledger.

Records may include:

- Initiating identity.
- Calling service.
- Receiving service.
- Business and branch context.
- Operation.
- Permission decision.
- Result.
- Approval reference.
- Recovery actions.
- Timestamp.

## 15. Architectural Principle

**A failure must never become an excuse to bypass security, lose business records or silently create duplicate transactions.**

---

**End of Document**