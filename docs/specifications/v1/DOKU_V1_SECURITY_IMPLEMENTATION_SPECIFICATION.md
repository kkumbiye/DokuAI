
# DOKU V1
# SECURITY IMPLEMENTATION SPECIFICATION

Version: 1.0
Company: DokuAI
Product: Doku
Document Type: Security Engineering Specification
Status: Foundational Implementation Design
Target Release: Doku Version 1.0

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. Security Objectives
3. Security Architecture
4. Threat Model
5. Identity and Authentication
6. Password Security
7. Session Management
8. Authorisation and Permissions
9. Business Data Isolation
10. API Security
11. Database Security
12. Encryption
13. Financial Transaction Security
14. Inventory Integrity
15. File and Document Security
16. Desktop Application Security
17. Local Backend Security
18. Network Security
19. Audit and Activity Logging
20. Backup and Recovery Security
21. Dependency and Package Security
22. Application Updates
23. AI and Automation Security
24. Administrative Security
25. Privacy and Data Protection
26. Security Monitoring
27. Incident Response
28. Security Testing
29. Security Implementation Sequence
30. Acceptance Criteria
31. Future Security Expansion
32. Final Security Architecture

---

# 1. INTRODUCTION

## 1.1 Purpose

This document defines the security controls required for Doku Version 1.

It translates Doku's security architecture into implementable engineering requirements.

## 1.2 Scope

This specification covers:

- User authentication.
- Password security.
- Session management.
- Permissions.
- Business isolation.
- API protection.
- Database security.
- Encryption.
- Financial integrity.
- File security.
- Local services.
- Audit trails.
- Backup security.
- Dependency security.
- Application updates.
- AI access controls.
- Incident response.

## 1.3 Security Philosophy

Doku must be secure by design rather than relying on security features added after development.

Security controls must be incorporated into every important application layer.

---

# 2. SECURITY OBJECTIVES

SEC-001: Protect business information.

SEC-002: Prevent unauthorised access.

SEC-003: Protect customer information.

SEC-004: Preserve financial integrity.

SEC-005: Protect inventory records.

SEC-006: Prevent cross-business data exposure.

SEC-007: Protect user credentials.

SEC-008: Protect uploaded documents.

SEC-009: Maintain traceable activity records.

SEC-010: Support secure backup and recovery.

SEC-011: Prevent unauthorised AI actions.

SEC-012: Support secure application updates.

SEC-013: Protect local installations.

SEC-014: Make security incidents detectable and recoverable.

---

# 3. SECURITY ARCHITECTURE

## 3.1 Defence in Depth

Doku must use multiple security layers.

Desktop Application
       |
       v
Authentication
       |
       v
API Security
       |
       v
Authorisation
       |
       v
Business Context Validation
       |
       v
Business Services
       |
       v
Database Protection
       |
       v
Audit and Monitoring

No single security layer should be treated as sufficient.

## 3.2 Security Boundaries

The architecture identifies these boundaries:

1. User boundary.
2. Desktop application boundary.
3. Local operating system boundary.
4. Local backend boundary.
5. Database boundary.
6. Network boundary.
7. External integration boundary.
8. Future AI service boundary.

## 3.3 Security Ownership

The backend is authoritative for business permissions and transaction security.

The desktop application provides user-facing security controls but cannot independently authorise protected business operations.

---

# 4. THREAT MODEL

## 4.1 Threat Categories

Doku must consider:

- Unauthorised users.
- Stolen credentials.
- Malicious employees.
- Compromised computers.
- Malware.
- Malicious uploaded files.
- Unauthorised network access.
- Data theft.
- Accidental deletion.
- Financial manipulation.
- Software supply-chain compromise.
- Insecure backups.
- Incorrect permissions.
- AI misuse.

## 4.2 Threat Assessment

### Credential Theft

Risk:
An attacker obtains a user's password or session token.

Controls:
- Strong password hashing.
- Secure credential storage.
- Session expiry.
- Logout and revocation.
- Login throttling.

### Unauthorised Business Access

Risk:
A user accesses another business's records.

Controls:
- Business-scoped queries.
- Server-side membership checks.
- Context validation.
- Automated isolation tests.

### Financial Manipulation

Risk:
An employee changes or deletes financial records without authority.

Controls:
- Role-based permissions.
- Approval workflows.
- Immutable posted records.
- Reversal transactions.
- Audit records.

### Malicious File Upload

Risk:
A malicious document or executable enters the system.

Controls:
- File validation.
- File size limits.
- Malware scanning integration where available.
- Quarantine.
- Safe file handling.

### Data Loss

Risk:
Business records become unavailable or corrupted.

Controls:
- Automated backups.
- Backup verification.
- Restore testing.
- Transaction integrity.
- Recovery procedures.

---

# 5. IDENTITY AND AUTHENTICATION

## 5.1 User Identity

Each user must have a unique authenticated identity.

User accounts must not be shared between employees.

## 5.2 Authentication Requirements

Doku must support:

- Login.
- Logout.
- Session expiry.
- Password change.
- Account deactivation.
- Session revocation.
- Controlled password recovery.

## 5.3 Login

Authentication must occur through the backend.

The desktop application must not independently validate passwords against local records.

## 5.4 Account Status

Account states:

- Active.
- Suspended.
- Disabled.
- Pending Activation.

Only authorised account states may authenticate.

## 5.5 Failed Login Protection

Apply progressive rate limiting or temporary throttling.

Do not reveal whether a username exists through detailed login error messages.

## 5.6 Future Authentication

Future releases may support:

- Multi-factor authentication.
- Hardware-backed authentication.
- Single sign-on.
- Enterprise identity providers.

These should be introduced through the central identity architecture.

---

# 6. PASSWORD SECURITY

## 6.1 Password Storage

Never store plaintext passwords.

Use Django's established password hashing framework.

Use an appropriate supported password hasher, such as Argon2 where the deployment supports it.

## 6.2 Password Policy

Establish a minimum password length and reject commonly compromised passwords where practical.

Avoid arbitrary password composition rules that encourage predictable patterns.

## 6.3 Password Reset

Password recovery must use a verified recovery mechanism.

Recovery tokens must:

- Be unpredictable.
- Expire.
- Be single-use.
- Be invalidated after successful use.

## 6.4 Password Logging

Passwords must never appear in logs, error messages or diagnostic exports.

---

# 7. SESSION MANAGEMENT

## 7.1 Session Requirements

Sessions must have:

- Unique identifiers.
- Expiration.
- Revocation.
- User association.
- Business context validation.
- Secure storage.

## 7.2 Desktop Credentials

Use operating system credential storage where available.

Do not store long-lived tokens in plaintext configuration files.

## 7.3 Session Locking

Support configurable automatic application locking after inactivity.

## 7.4 Logout

Logout must clear local session credentials and invalidate the relevant server session or refresh credentials.

## 7.5 Shared Computers

The application must make it clear which user is currently authenticated.

Switching users must not expose the previous user's private session state.

---

# 8. AUTHORISATION AND PERMISSIONS

## 8.1 Permission Architecture

Use role-based access control supported by contextual checks.

Permissions should be assigned through roles and controlled overrides.

## 8.2 Example Permissions

customers.view
customers.create
customers.update

sales.view
sales.create
sales.discount
sales.refund

inventory.view
inventory.adjust
inventory.stocktake

finance.view
finance.record_expense
finance.post_journal

printing.view
printing.create
printing.complete

administration.manage_users
administration.manage_roles

## 8.3 Least Privilege

Users receive only the access required for their responsibilities.

## 8.4 Separation of Duties

Where appropriate, the person initiating a sensitive transaction should not approve their own transaction.

## 8.5 Approval Limits

Approval authority must be configurable.

Examples:

- Maximum discount.
- Maximum refund.
- Stock adjustment threshold.
- Purchase approval limit.
- Financial posting authority.

## 8.6 Backend Enforcement

All permissions must be checked by the backend.

Hiding interface controls is not an authorisation mechanism.

---

# 9. BUSINESS DATA ISOLATION

## 9.1 Business Ownership

Business records must belong to the correct business context.

## 9.2 Query Scoping

All business-scoped database queries must enforce the authenticated user's authorised business membership.

## 9.3 Identifier Protection

Knowing another record's UUID must not grant access.

## 9.4 Branch Access

Where branch restrictions apply, users must only access authorised branches.

## 9.5 Testing

Automated tests must attempt cross-business access through:

- List endpoints.
- Detail endpoints.
- Update endpoints.
- Delete endpoints.
- Nested resources.
- Search.
- Reports.
- File downloads.

## 9.6 Failure Behaviour

Unauthorised cross-business access must not reveal private record contents.

---

# 10. API SECURITY

## 10.1 Transport

Networked production deployments must use HTTPS.

## 10.2 Authentication

Protected endpoints require valid authentication.

## 10.3 Input Validation

All request data must be validated.

## 10.4 Output Filtering

Responses must contain only fields the requesting user is authorised to see.

## 10.5 Rate Limiting

Apply rate limits to sensitive and expensive endpoints.

## 10.6 CSRF Protection

Use appropriate CSRF protection when cookie-based browser sessions are used.

## 10.7 CORS

Cross-origin access must be restricted to explicitly authorised origins where browser clients are introduced.

## 10.8 API Error Messages

Never expose:

- Database credentials.
- Stack traces in production.
- Private filesystem paths unnecessarily.
- Internal secrets.
- Sensitive records.

## 10.9 Idempotency

Financial and payment operations must prevent accidental duplicate execution.

---

# 11. DATABASE SECURITY

## 11.1 Database Access

Only authorised backend processes should access the authoritative business database.

## 11.2 Client Restriction

No client interface (web views/templates or the KivyMD desktop port) may access the business database directly. Web views call backend services/selectors; the web client uses Django session auth and CSRF on same-origin requests and never stores plaintext passwords. See `docs/decisions/ADR-052-web-first-local-browser-client.md`.

## 11.3 SQLite

For single-computer deployments:

- Restrict database file permissions.
- Protect database backups.
- Keep the database in an appropriate application data directory.
- Avoid placing it in a publicly accessible folder.
- Avoid network-sharing SQLite database files.

## 11.4 PostgreSQL

For multi-user deployments:

- Use dedicated database accounts.
- Restrict network access.
- Apply least privilege.
- Use secure authentication.
- Protect backups.
- Separate development and production credentials.

## 11.5 Migrations

Database migrations must be reviewed and tested.

Destructive migrations require backup and recovery planning.

## 11.6 Database Integrity

Use database constraints where appropriate.

Business validation must also occur in the service layer.

---

# 12. ENCRYPTION

## 12.1 Data in Transit

Use HTTPS for network communication.

## 12.2 Data at Rest

Protect sensitive business information through appropriate storage encryption.

For devices exposed to theft or loss, full-disk encryption should be recommended and documented.

## 12.3 Application Secrets

Use operating system credential storage or an appropriate secrets-management mechanism.

## 12.4 Key Management

Encryption keys must be separate from the encrypted data.

Keys must not be stored in source code.

## 12.5 Backup Encryption

Backups containing sensitive business information should be encrypted.

## 12.6 Encryption Design

Use established cryptographic libraries and operating system capabilities.

Do not invent custom encryption algorithms.

---

# 13. FINANCIAL TRANSACTION SECURITY

## 13.1 Financial Integrity

Financial records require stronger controls than ordinary editable business information.

## 13.2 Posted Transactions

Posted transactions must not be silently edited or deleted.

Corrections must use controlled reversal or adjustment transactions.

## 13.3 Journal Integrity

Every posted journal must satisfy:

Total Debits = Total Credits

## 13.4 Financial Permissions

Separate permissions for:

- Viewing.
- Recording.
- Editing drafts.
- Approving.
- Posting.
- Reversing.
- Reporting.

## 13.5 Approval Controls

High-value transactions may require additional approval.

## 13.6 Audit Requirements

Record:

- User.
- Transaction.
- Timestamp.
- Action.
- Approval.
- Relevant source reference.

## 13.7 Deterministic Calculations

Financial calculations must use validated backend logic.

AI must never invent or silently alter financial figures.

---

# 14. INVENTORY INTEGRITY

## 14.1 Controlled Stock Changes

All stock changes must be recorded through authorised inventory operations.

## 14.2 Stock Movement Records

Maintain a traceable movement history.

## 14.3 Adjustments

Stock adjustments must include:

- Product.
- Location.
- Quantity.
- Reason.
- User.
- Timestamp.
- Approval where required.

## 14.4 Sales Integration

Sales must update stock through the appropriate transactional service.

## 14.5 Auditability

Stock balances must be traceable to the underlying movement records.

---

# 15. FILE AND DOCUMENT SECURITY

## 15.1 Upload Validation

Validate:

- File size.
- Extension.
- Actual content type where practical.
- File storage location.
- Ownership.
- Permissions.

## 15.2 File Names

Do not trust uploaded filenames as safe filesystem paths.

Generate safe internal storage names.

Preserve the original filename as metadata where appropriate.

## 15.3 File Storage

Do not expose private business files through unrestricted public directories.

## 15.4 Malware Scanning

Where an approved antivirus engine is available, scan uploaded or imported files.

A file that cannot be scanned must not automatically be declared safe.

## 15.5 Quarantine

Suspicious files should be isolated pending review.

## 15.6 Download

Downloads must verify user access to the associated business record.

## 15.7 File Deletion

Deletion must follow record retention and ownership rules.

---

# 16. DESKTOP APPLICATION SECURITY

## 16.1 Application Integrity

The desktop application should verify essential configuration and installation resources.

## 16.2 Local Storage

Sensitive application data must be stored in appropriate protected locations.

## 16.3 Clipboard

Avoid unintentionally copying passwords, private records or authentication credentials.

## 16.4 Temporary Files

Temporary files containing business data must be managed securely and removed when no longer needed.

## 16.5 User Interface

The interface must not expose protected information after logout or business context switching.

## 16.6 Application Process

The desktop application must not expose unnecessary local debugging interfaces in production.

---

# 17. LOCAL BACKEND SECURITY

## 17.1 Local Service

The local Django backend must operate with restricted access.

## 17.2 Network Binding

For a single-computer installation, bind the service to loopback rather than all network interfaces.

Example:

127.0.0.1

Do not expose a development server to the local network.

## 17.3 Multi-Computer Deployment

When a local business server is introduced:

- Configure explicit network interfaces.
- Require authenticated access.
- Use encrypted network communication.
- Restrict firewall access.
- Validate device and user identity.

## 17.4 Process Management

The backend should run under a controlled process manager.

## 17.5 Debug Mode

Django DEBUG mode must be disabled in production.

---

# 18. NETWORK SECURITY

## 18.1 External Connections

Only approved services should receive network access.

## 18.2 Local-First Behaviour

Core local operations must not depend on external connectivity.

## 18.3 Remote Access

Remote access must use authenticated and encrypted channels.

## 18.4 Doku Prime

Doku Prime must not receive unrestricted access to private business data.

Any permitted telemetry or intelligence communication must pass through approved privacy controls.

---

# 19. AUDIT AND ACTIVITY LOGGING

## 19.1 Purpose

The audit system provides accountability and supports investigations.

## 19.2 Audited Operations

Examples:

- Login attempts.
- User creation.
- Permission changes.
- Financial postings.
- Refunds.
- Stock adjustments.
- Approval decisions.
- Business configuration changes.
- Sensitive file access.

## 19.3 Audit Fields

A record should include:

- Event identifier.
- Actor identity.
- Action.
- Business context.
- Target record reference.
- Timestamp.
- Outcome.
- Correlation identifier.

## 19.4 Audit Protection

Ordinary users must not modify or delete audit records.

## 19.5 Privacy

Avoid collecting unnecessary employee activity or private content.

Doku must not become a covert employee surveillance system.

---

# 20. BACKUP AND RECOVERY SECURITY

## 20.1 Backup Requirements

Backups must protect business records against:

- Hardware failure.
- Accidental deletion.
- Corruption.
- Malware.
- Theft.
- Unsuccessful updates.

## 20.2 Backup Protection

- Restrict backup access.
- Encrypt sensitive backups.
- Protect backup credentials.
- Keep appropriate separate copies.
- Verify backup integrity.

## 20.3 Backup Frequency

Allow configurable backup schedules appropriate to business activity.

## 20.4 Restore Testing

Backups must be tested through actual restoration.

A backup that has never been restored successfully must not be treated as proven recovery capability.

## 20.5 Recovery Procedure

Document:

1. Identify the failure.
2. Protect remaining data.
3. Select a verified backup.
4. Restore into a controlled environment.
5. Validate database integrity.
6. Validate important business records.
7. Resume operations.
8. Record the incident.

---

# 21. DEPENDENCY AND PACKAGE SECURITY

## 21.1 Dependency Management

Only approved dependencies should be included in release packages.

## 21.2 Dependency Review

Assess:

- Licence.
- Maintenance.
- Security history.
- Compatibility.
- Source authenticity.

## 21.3 Vulnerability Management

Monitor dependency security advisories.

## 21.4 Third-Party Components

Future components must have:

- Package identity.
- Version.
- Developer identity.
- Dependency information.
- Signature verification.
- Permission declarations.

## 21.5 Software Bill of Materials

Generate an SBOM for controlled releases when the build process supports it.

---

# 22. APPLICATION UPDATES

## 22.1 Update Integrity

Application updates must be authenticated and integrity-checked.

## 22.2 Update Process

1. Obtain update metadata.
2. Verify authenticity.
3. Validate compatibility.
4. Back up required records.
5. Apply update.
6. Run database migrations.
7. Verify application startup.
8. Record update outcome.

## 22.3 Rollback

Provide a documented recovery procedure for failed updates.

## 22.4 Update Security

Do not execute arbitrary update packages obtained from untrusted sources.

---

# 23. AI AND AUTOMATION SECURITY

## 23.1 AI Identity

AI agents and services must have identifiable execution identities.

## 23.2 Permission Boundaries

AI must not inherit unrestricted administrator authority.

## 23.3 Tool Access

AI actions must use approved APIs and services.

## 23.4 Human Approval

Require approval for configured high-impact operations.

Examples:

- Financial posting.
- Refunds above limits.
- Large purchases.
- Permission changes.
- Destructive file operations.

## 23.5 Private Business Data

AI access must follow business data permissions and approved privacy policies.

## 23.6 Doku Prime

Doku Prime must not have unrestricted access to private customer business records.

Approved technical telemetry must be separated from private business information.

## 23.7 AI Output Validation

AI-generated recommendations must not be treated as authoritative financial, legal or operational records without the required validation.

---

# 24. ADMINISTRATIVE SECURITY

## 24.1 Administrator Accounts

Administrative privileges must be limited to authorised users.

## 24.2 Administrative Operations

Record significant administrative changes.

## 24.3 Role Changes

Role and permission changes must be validated and audited.

## 24.4 Emergency Access

Future deployments may support controlled emergency access.

Emergency access must be time-limited, justified and audited.

## 24.5 Separation of Duties

Avoid giving one account unnecessary control over all business functions.

---

# 25. PRIVACY AND DATA PROTECTION

## 25.1 Business Ownership

Businesses retain ownership and control of their business records.

## 25.2 Data Minimisation

Collect only information needed for legitimate business functions.

## 25.3 Data Access

Users access information according to their responsibilities.

## 25.4 Retention

Define retention policies for:

- Business records.
- Financial records.
- Audit records.
- Documents.
- Backups.
- Technical logs.

Applicable retention periods require jurisdiction-specific legal verification.

## 25.5 Data Export

Provide authorised business data export.

## 25.6 Data Deletion

Deletion must respect legal retention obligations and business record integrity.

## 25.7 Privacy Notices

Users must understand what information is collected and why.

---

# 26. SECURITY MONITORING

## 26.1 Monitoring Objectives

Detect:

- Repeated login failures.
- Unusual permission changes.
- Unexpected service exposure.
- Suspicious file activity.
- Backup failures.
- Repeated API errors.
- Unusual administrative operations.

## 26.2 Alerts

Important security events should generate appropriate alerts.

## 26.3 Monitoring Privacy

Security monitoring must remain proportionate and transparent.

---

# 27. INCIDENT RESPONSE

## 27.1 Incident Categories

- Credential compromise.
- Suspected data exposure.
- Malware infection.
- Financial manipulation.
- Database corruption.
- Unauthorised access.
- Backup compromise.

## 27.2 Response Procedure

1. Identify the incident.
2. Assess scope.
3. Contain the threat.
4. Protect remaining records.
5. Preserve relevant evidence.
6. Recover affected services.
7. Validate system integrity.
8. Notify affected parties where required.
9. Document lessons learned.

## 27.3 Business Continuity

Provide a practical process for maintaining essential business operations during recovery.

---

# 28. SECURITY TESTING

## 28.1 Authentication Tests

- Invalid passwords.
- Expired sessions.
- Revoked tokens.
- Disabled users.
- Repeated failed login attempts.

## 28.2 Authorisation Tests

- Unauthorised endpoint access.
- Privilege escalation.
- Cross-business access.
- Branch access restrictions.
- Approval bypass attempts.

## 28.3 Financial Tests

- Duplicate payment submission.
- Unbalanced journals.
- Invalid reversals.
- Unauthorised posting.
- Modification of posted records.

## 28.4 File Tests

- Oversized uploads.
- Invalid extensions.
- Path traversal attempts.
- Malicious file handling.
- Unauthorised downloads.

## 28.5 Operational Tests

- Database failure.
- Interrupted backups.
- Failed updates.
- Local service exposure.
- Application shutdown during operations.

## 28.6 Security Review

Critical security controls must be reviewed before pilot deployment.

---

# 29. SECURITY IMPLEMENTATION SEQUENCE

Phase 1: Identity and Authentication
- User accounts.
- Password hashing.
- Login.
- Logout.
- Session handling.

Phase 2: Authorisation
- Roles.
- Permissions.
- Business membership.
- Approval controls.

Phase 3: Data Isolation
- Business-scoped queries.
- Branch restrictions.
- Isolation tests.

Phase 4: Transaction Integrity
- Financial posting.
- Inventory movements.
- Idempotency.
- Audit records.

Phase 5: File and Application Security
- Upload validation.
- Protected storage.
- Desktop credential storage.
- Local service restrictions.

Phase 6: Backup and Recovery
- Automated backups.
- Encryption.
- Restore testing.

Phase 7: Deployment Security
- Production configuration.
- Dependency review.
- Secure installation.
- Update validation.

Phase 8: Security Verification
- Automated security tests.
- Manual review.
- Pilot security checklist.

---

# 30. ACCEPTANCE CRITERIA

Doku V1 security is acceptable for pilot release when:

1. Users have unique identities.
2. Passwords are securely hashed.
3. Sessions can expire and be revoked.
4. Permissions are enforced server-side.
5. Business data isolation is tested.
6. Financial records are protected.
7. Inventory movements are traceable.
8. File uploads are validated.
9. Local backend access is restricted.
10. Sensitive credentials are protected.
11. Audit records are generated.
12. Backups are protected.
13. Restore procedures have been tested.
14. Production debug mode is disabled.
15. Dependencies have been reviewed.
16. Application updates have an integrity-verification process.
17. AI access is permission-controlled.
18. Critical security tests pass.

---

# 31. FUTURE SECURITY EXPANSION

Future security capabilities may include:

- Multi-factor authentication.
- Enterprise identity federation.
- Hardware-backed device identity.
- Advanced endpoint protection integration.
- Centralised security monitoring.
- Doku Trust Ledger enhancements.
- Advanced threat detection.
- Component sandboxing.
- Enterprise key management.
- Security Centre.
- Managed device policies.

These capabilities should build on the Version 1 security foundation.

---

# 32. FINAL SECURITY ARCHITECTURE

Doku Version 1 will implement layered security across the desktop application, backend, database and deployment environment.

Authentication establishes user identity.

Authorisation controls access.

Business context validation enforces data isolation.

Business services protect financial and inventory integrity.

File controls protect imported and stored documents.

Audit services maintain accountability.

Backup and recovery procedures protect business continuity.

AI and automation remain subject to the same security and authority requirements as other parts of Doku.

**Doku security must protect the business without taking ownership or control away from the business.**

---

END OF DOCUMENT

DOKUAI
DOKU V1 SECURITY IMPLEMENTATION SPECIFICATION
