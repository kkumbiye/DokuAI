# PC-09: Doku Trust Service

**Status:** Designed  
**Decision Range:** PC-160–PC-179

## 1. Purpose

Establish accountability, security evidence,
privacy enforcement and trust management.

## 2. Trust Architecture

Support distributed enforcement and central
logical policy coordination.

Security enforcement remains at execution boundaries.

## 3. Trust Ledger

Establish Doku Trust Ledger as the central
business and platform audit-evidence mechanism.

Record significant events involving:

- Users.
- Businesses.
- Devices.
- Installations.
- Components.
- AI agents.
- Integrations.
- Data access.
- Approvals.
- Configuration.
- Synchronisation.
- Deployment.
- Security incidents.

## 4. Ledger Integrity

Use tamper-evident protections:

- Append-only recording.
- Cryptographic hashing.
- Hash chaining or equivalent.
- Signed checkpoints.
- Restricted administration.
- Independent backups.
- Integrity verification.

Do not claim that hash chaining alone makes
a ledger absolutely immutable.

## 5. Trust States

Support:

- Unverified.
- Pending Verification.
- Verified.
- Trusted.
- Restricted.
- Suspended.
- Revoked.

Identity verification and operational trust
remain distinct.

## 6. Privacy

Maintain separation between technical,
operational and private business information.

Doku Prime must not have unrestricted access
to private customer business records.

## 7. AI Accountability

Record significant AI activities, including:

- Agent identity.
- Initiator.
- Task.
- Relevant permissions.
- Tools used.
- Execution result.
- Human approval.
- Final outcome.

Do not store private model chain-of-thought
as a substitute for audit evidence.

## 8. Component Trust

Evaluate publisher identity, signatures,
package integrity, permissions, dependencies,
security and version history.

## 9. Device Trust

Manage Trusted, Restricted and Revoked devices.

Support remote revocation and bounded offline
credentials.

## 10. Incident Management

Support detection, assessment, classification,
containment, investigation, remediation,
recovery and closure.

## 11. Continuous Trust Evaluation

Trust conditions may change over time.

Support restrictions and suspension when
security conditions justify them.

## 12. Evidence

Support audit reports, evidence export,
retention and integrity verification.

## 13. Business Control

Business owners control access to their
business Trust Ledger, subject to applicable
legal requirements and platform protections.

## 14. Independent Backups

Maintain independently protected copies
or checkpoints of important Trust Ledger records.

## 15. Automated Security Response

Support predefined protective actions within
authorised policies.

Significant actions require notification
and audit records.

## 16. Administration

Establish Doku Trust Centre.