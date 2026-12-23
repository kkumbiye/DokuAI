# **DOKU_V1_SECURITY_CENTRE_UI_SPECIFICATION.md**

This specification builds on the established Doku security architecture, UX framework, platform services and V1 technical decisions. It defines the business-facing Security Centre without redesigning the underlying security model.

**Document status:** V1 UI Specification\
**Product:** Doku\
**Organisation:** DokuAI\
**Version:** 1.0\
**Date:** 15 November 2026\
**Target application:** Doku V1 Desktop\
**Primary UI framework:** KivyMD\
**Backend:** Django REST Framework\
**Architecture alignment:** Doku Platform Core Architecture, Doku Platform Integration Architecture, Doku V1 Security Architecture, Doku V1 Desktop UI Design System

## **1. Purpose**

The Doku Security Centre is the central business-facing workspace for understanding, monitoring and administering the security of a Doku business installation.

It gives authorised business owners, security administrators and designated personnel a unified place to:

- Understand the current security condition of their Doku installation.
- Monitor important security events and alerts.
- Review user access, sign-in activity, devices and active sessions.
- Investigate security incidents.
- Review audit activity and important administrative changes.
- Manage authorised security policies and configurations.
- Monitor supported protection services and integrations.
- Establish foundations for CCTV and Network Video Recorder (NVR) integration.
- Coordinate authorised security responses.
- Receive explanations and recommendations from Doku Intelligence.

The Security Centre must make security understandable and manageable for businesses that may not employ a dedicated IT or security professional.

It must also support more advanced organisations with multiple branches, departments, security administrators and defined incident-response responsibilities.

### **1.1 Primary design objective**

The Security Centre should answer five important questions:

1. Is my Doku installation reporting a healthy security condition?
2. What security events or problems require attention?
3. Who and what devices currently have access?
4. What has happened, and who performed important actions?
5. What can I safely do to improve or respond to the current security situation?

### **1.2 What the Security Centre is not**

The Security Centre is not intended to replace:

- Operating system security facilities.
- Established antivirus and endpoint protection products.
- Network firewalls and network security infrastructure.
- Professional security monitoring systems.
- Dedicated CCTV/NVR management software.
- Physical access control systems.
- Professional cybersecurity incident-response services.

Doku should integrate with established protection technologies where technically and commercially appropriate.

It must not pretend that Doku itself can guarantee that a computer, network or business is completely secure.

## **2. Architectural foundations**

The Security Centre is a user-facing interface over the security capabilities established in the Doku architecture.

It does not independently become the authority for identity, permissions, cryptography, audit records or security policy enforcement.

### **2.1 Existing platform services**

| Platform service        | Security Centre responsibility                          |
| ----------------------- | ------------------------------------------------------- |
| Identity Service        | User identities, authentication and identity status     |
| Organisation Service    | Business, branch and departmental security context      |
| Authority Service       | Permissions, approval authority and restricted actions  |
| Data Service            | Controlled access to security-related business records  |
| API Gateway             | Authenticated access to security APIs                   |
| Configuration Service   | Security settings and approved configuration            |
| Service Discovery       | Discovery of registered security services               |
| Synchronisation Service | Synchronisation of authorised security information      |
| Trust Service           | Trust records, security evidence and audit integrity    |
| Deployment Service      | Deployment configuration and trusted installation state |

The Security Centre consumes these services through documented contracts.

It must not bypass them by directly accessing their databases.

### **2.2 Relationship with other Doku systems**

| System                            | Relationship                                                                                               |
| --------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Administration & Workforce Centre | Manages employee records, roles and workforce administration                                               |
| Security Centre                   | Monitors security, access and incidents                                                                    |
| Authority Service                 | Determines whether an action is permitted                                                                  |
| Identity Service                  | Authenticates users and manages identity status                                                            |
| System Guardian / Device Manager  | Manages devices, files, peripherals and device-related operations                                          |
| Trust Service                     | Provides authoritative trust and audit records                                                             |
| Doku Intelligence                 | Explains security information and assists with investigations                                              |
| Doku Agent Studio                 | Configures authorised agents that may participate in security workflows                                    |
| Doku Prime                        | Manages approved ecosystem-level technical operations without unrestricted access to private business data |
| Backup and Recovery               | Provides backup status, recovery readiness and restoration workflows                                       |
| Operations Centre                 | Coordinates operational tasks that may result from security incidents                                      |

The Security Centre is the primary business-facing security workspace, not the replacement for these underlying systems.

### **2.3 Security authority principle**

The interface may display, explain and prepare security actions.

However, actual authorisation must always be enforced by the relevant trusted backend service.

A button appearing in the interface does not establish permission to execute its action.

# **3. Security Centre information architecture**

The Security Centre uses a structured navigation system consistent with the existing Doku desktop shell.

\
Security Centre\
│\
├── Security Overview\
│\
├── System Protection\
│   ├── Protection Status\
│   ├── Endpoint Protection\
│   ├── File Scanning\
│   ├── Application Security\
│   ├── Updates & Vulnerabilities\
│   └── External Device Safety\
│\
├── Access & Identity\
│   ├── Active Sessions\
│   ├── Sign-in Activity\
│   ├── User Access\
│   ├── Device Access\
│   └── Access Reviews\
│\
├── Devices & Trust\
│   ├── Registered Devices\
│   ├── Device Trust\
│   ├── Device Activity\
│   └── Device Restrictions\
│\
├── Security Incidents\
│   ├── Incident Overview\
│   ├── Active Incidents\
│   ├── Investigation\
│   ├── Response & Containment\
│   └── Resolved Incidents\
│\
├── Audit & Activity\
│   ├── Security Activity\
│   ├── Administrative Changes\
│   ├── Access History\
│   └── Trust Records\
│\
├── CCTV & Physical Security\
│   ├── Camera Overview\
│   ├── Registered Systems\
│   ├── Camera Status\
│   ├── Security Events\
│   └── Recording & Archive Status\
│\
├── Security Administration\
│   ├── Security Policies\
│   ├── Security Roles\
│   ├── Approval Requirements\
│   ├── Notifications & Escalation\
│   └── Integration Management\
│\
└── Security Intelligence\
&#x20;   ├── Security Briefings\
&#x20;   ├── Recommendations\
&#x20;   └── Investigation Assistant\


Navigation visibility is role-dependent.

A user without CCTV permissions, for example, must not receive access to CCTV recordings merely because the CCTV section exists in the application.

# **4. Global Security Centre layout**

The Security Centre follows the established Doku desktop shell:

- Navigation Panel
- Command Bar
- Main Workspace
- Notification and Activity Centre
- Doku Assistant

The Security Centre itself uses a consistent internal layout.

## **4.1 Main workspace regions**

\
┌──────────────────────────────────────────────────────────────────────────────┐\
│ DOKU SHELL                                                                    │\
├──────────────────────────────────────────────────────────────────────────────┤\
│ Security Centre          Business / Branch Context        Security Status    │\
├──────────────────────┬───────────────────────────────────────────────────────┤\
│                      │                                                       │\
│ SECURITY NAVIGATION  │                 MAIN WORKSPACE                        │\
│                      │                                                       │\
│ Overview             │  Selected security page                               │\
│ System Protection    │                                                       │\
│ Access & Identity    │  Dashboard, tables, timelines, investigation panels  │\
│ Devices & Trust      │                                                       │\
│ Incidents            │                                                       │\
│ Audit & Activity     │                                                       │\
│ CCTV & Physical      │                                                       │\
│ Administration       │                                                       │\
│ Intelligence         │                                                       │\
│                      │                                                       │\
├──────────────────────┴───────────────────────────────────────────────────────┤\
│ SECURITY ACTIVITY / TASKS / ALERTS                                           │\
└──────────────────────────────────────────────────────────────────────────────┘\


The bottom activity region can be expanded, collapsed, detached or moved to another monitor.

### **4.2 Context selector**

The context selector identifies the security environment currently being viewed.

It may include:

- Organisation.
- Legal business entity.
- Branch.
- Department.
- Registered installation.
- Device group.
- CCTV/NVR system, where authorised.

Security administrators with organisation-wide permissions can switch between branches.

Branch-level personnel must not automatically inherit organisation-wide access.

### **4.3 Security status indicator**

A compact security status indicator appears in the Security Centre header.

It summarises the latest available security assessment.

Suggested states:

| State              | Meaning                                                                         |
| ------------------ | ------------------------------------------------------------------------------- |
| Healthy            | No currently known high-priority security condition                             |
| Attention Required | One or more security issues require review                                      |
| Elevated Risk      | Significant security concerns have been identified                              |
| Critical           | A critical incident or protection failure requires urgent attention             |
| Unknown            | Security information is unavailable or insufficient                             |
| Out of Date        | The latest security assessment is older than the configured freshness threshold |

These are operational indicators, not guarantees of protection.

The status must reflect the completeness and freshness of the information available to Doku.

# **5. Security Overview**

Core V1 workspace

The Security Overview is the main landing page of the Security Centre.

It provides a high-level understanding of the business's security condition without requiring the user to inspect individual technical records.

## **5.1 Overview layout**

\
┌──────────────────────────────────────────────────────────────────────────────┐\
│ SECURITY OVERVIEW                                                            │\
│ Current security condition and important activity                           │\
├──────────────────────────────────────────────────────────────────────────────┤\
│                                                                              │\
│  Overall Security       Protection Services       Access Monitoring          │\
│  [Attention Required]   [3 of 4 Reporting]        [2 Active Alerts]          │\
│                                                                              │\
├──────────────────────────────────────────────────────────────────────────────┤\
│                                                                              │\
│  ACTIVE INCIDENTS       REGISTERED DEVICES       ACTIVE SESSIONS             │\
│  2                      5                        3                           │\
│                                                                              │\
├──────────────────────────────────────────────────────────────────────────────┤\
│                                                                              │\
│  SECURITY ATTENTION                                                        │\
│  • Endpoint protection has not reported recently                            │\
│  • Unrecognised sign-in attempt detected                                    │\
│  • Device registration requires review                                      │\
│                                                                              │\
├──────────────────────────────────────────────────────────────────────────────┤\
│                                                                              │\
│  RECENT SECURITY ACTIVITY                                                   │\
│  14:10  Administrator revoked a user session                                │\
│  13:55  Device registration completed                                       │\
│  13:21  Failed sign-in attempt recorded                                     │\
│                                                                              │\
├──────────────────────────────────────────────────────────────────────────────┤\
│                                                                              │\
│  DOKU SECURITY INTELLIGENCE                                                 │\
│  A protection service has stopped reporting. Review its connection.         │\
│                                                                              │\
└──────────────────────────────────────────────────────────────────────────────┘\


## **5.2 Overview components**

### **A. Overall Security Condition**

Displays the current security assessment.

It should communicate:

- Current status.
- Number of unresolved security issues.
- Most important contributing factors.
- Last assessment time.
- Information freshness.
- Whether relevant protection services are reporting.

The user can open the underlying assessment to inspect its evidence.

### **B. Protection Services**

Shows the reporting condition of supported security services.

Examples:

- Endpoint protection.
- File scanning.
- Application integrity monitoring.
- Device trust monitoring.
- Security event collection.
- CCTV/NVR connection, where configured.

The interface distinguishes between:

- Active and reporting.
- Active but unhealthy.
- Disabled by authorised policy.
- Not installed.
- Unsupported.
- Connection unavailable.
- Status unknown.

A missing integration must never be displayed as though it were active protection.

### **C. Access Monitoring**

Displays important access information:

- Active sessions.
- Recent successful sign-ins.
- Failed sign-in attempts.
- Unrecognised devices.
- Unusual access events.
- Recently revoked sessions.

### **D. Security Incidents**

Displays:

- Open incidents.
- Critical incidents.
- Incidents awaiting investigation.
- Incidents awaiting approval.
- Incidents awaiting resolution.
- Recently resolved incidents.

### **E. Registered Devices**

Displays:

- Registered device count.
- Trusted devices.
- Devices requiring review.
- Untrusted or restricted devices.
- Devices that have not reported recently.

### **F. Recent Security Activity**

A chronological feed of significant security events.

Each entry should include:

- Event type.
- Date and time.
- Actor, if known.
- Affected resource.
- Source device or service.
- Outcome.
- Severity.
- Link to the full record.

### **G. Doku Security Intelligence**

A contextual intelligence panel that summarises important findings.

Example:

> Three security services are reporting normally. One endpoint protection integration has not submitted a status update within the expected reporting period. Doku recommends checking the service connection.

AI-generated statements must be distinguishable from verified system records.

# **6. Security assessment and protection indicators**

The Security Centre should provide a meaningful overview of security health without pretending that a single score represents complete security.

## **6.1 Security assessment categories**

The overall assessment may consider:

1. Identity and access protection.
2. Device trust.
3. Endpoint protection reporting.
4. Application integrity.
5. Security event monitoring.
6. Security configuration.
7. Backup and recovery readiness.
8. Incident response readiness.
9. CCTV/NVR connectivity, if configured.

Not every business will use every category.

The assessment must account for whether a capability is installed, enabled, supported and reporting.

## **6.2 Security health indicator**

A numerical indicator may be provided as an optional visual summary.

However:

- It must have a documented calculation method.
- It must not imply a guarantee against attacks.
- It must not hide critical individual failures.
- It must not treat unconfigured services as successful protection.
- It must expose the underlying findings.
- It must identify missing information.

A critical issue must remain visible even when the overall score appears acceptable.

## **6.3 Assessment detail panel**

When a user opens the overall security assessment, Doku displays:

| Field             | Description                                 |
| ----------------- | ------------------------------------------- |
| Assessment status | Current result                              |
| Assessment time   | When the assessment was generated           |
| Reporting period  | Period covered by the available information |
| Sources           | Services and records used                   |
| Missing sources   | Services not reporting or unavailable       |
| Findings          | Identified security conditions              |
| Limitations       | What the assessment cannot establish        |
| Recommendations   | Suggested corrective actions                |

The assessment should distinguish verified facts from inferred risks.

# **7. System Protection**

The System Protection section provides a business-facing view of the protection mechanisms operating within a Doku installation.

It is not a replacement for the operating system's security interface.

## **7.1 Protection dashboard**

\
┌──────────────────────────────────────────────────────────────────────────────┐\
│ SYSTEM PROTECTION                                                            │\
├──────────────────────────────────────────────────────────────────────────────┤\
│                                                                              │\
│ Protection Service       Status                  Last Report                │\
│                                                                              │\
│ Endpoint Protection      Reporting               14:00                      │\
│ File Scanning            Active                  13:58                      │\
│ Application Integrity    Attention Required      Yesterday                  │\
│ Device Trust             Active                  14:01                      │\
│ Security Event Monitor   Reporting               14:01                      │\
│                                                                              │\
├──────────────────────────────────────────────────────────────────────────────┤\
│ PROTECTION FINDINGS                                                          │\
│                                                                              │\
│ • Application integrity check requires review                              │\
│ • File scanning service is operating normally                              │\
│                                                                              │\
└──────────────────────────────────────────────────────────────────────────────┘\


## **7.2 Endpoint protection**

Doku should integrate with reputable endpoint security products where supported.

The interface may display:

- Provider name.
- Product name.
- Installation status.
- Protection status.
- Last successful update.
- Last scan.
- Detected threats.
- Quarantined items.
- Integration errors.

Doku must not claim to be an antivirus product unless DokuAI actually develops, validates and maintains a properly engineered endpoint protection product.

### **Provider integration requirements**

An endpoint protection integration should expose only the information and actions supported by its documented API.

Doku must not assume that every provider supports:

- Real-time protection status.
- Remote scanning.
- Quarantine management.
- Threat removal.
- Policy changes.
- Historical detection records.

Unsupported actions should be clearly unavailable.

## **7.3 File scanning**

File scanning provides a controlled workflow for inspecting potentially unsafe files.

The interface should display:

- File name.
- File location.
- File type.
- File size.
- Scan provider.
- Scan date.
- Scan status.
- Detection information.
- Recommended action.

Suggested scan states:

- Not scanned.
- Queued.
- Scanning.
- Clean according to the scanning provider.
- Suspicious.
- Threat detected.
- Scan failed.
- Provider unavailable.
- Quarantined.

A clean scan result is not a guarantee that a file is safe.

### **File inspection workflow**

1. User selects a file or file group.
2. Doku identifies the available scanning provider.
3. The file is submitted for scanning according to the provider's capabilities.
4. The scanning result is returned.
5. Doku presents the findings and their limitations.
6. The user or authorised policy determines the next action.

Potential actions:

- Open file location.
- View scan details.
- Scan again.
- Submit for authorised review.
- Quarantine, if supported.
- Restore from quarantine, with appropriate authority.
- Request security administrator assistance.

Doku must not automatically delete uncertain files.

### **Quarantine interface**

Quarantine is a controlled storage and access-restriction workflow.

A quarantine record should contain:

- Original file location.
- File identifier or hash, where available.
- Detection provider.
- Detection name.
- Detection time.
- Quarantine location or provider reference.
- User or service that initiated quarantine.
- Current status.
- Review history.

Restoration requires appropriate authority and must be recorded.

## **7.4 Application security**

This section displays information about the integrity and trustworthiness of Doku components and registered applications.

Potential information includes:

- Application or component name.
- Installed version.
- Publisher.
- Package signature status.
- Installation source.
- Permission requirements.
- Update availability.
- Known vulnerability information, where supported.
- Runtime isolation status.

### **Application trust states**

| State             | Meaning                                                      |
| ----------------- | ------------------------------------------------------------ |
| Verified          | Signature and trust checks passed                            |
| Unverified        | Trust cannot currently be established                        |
| Invalid Signature | Package signature validation failed                          |
| Restricted        | Execution is restricted by policy                            |
| Suspended         | Component has been disabled by authorised action             |
| Outdated          | Installed version is below the configured acceptable version |
| Unknown           | Insufficient verification information                        |

The interface should make it clear that a valid signature verifies package authenticity and integrity, not that the software is necessarily free from vulnerabilities.

## **7.5 Updates and vulnerabilities**

The Security Centre may display security-relevant updates and vulnerability findings.

Information includes:

- Affected component.
- Installed version.
- Recommended version.
- Vulnerability identifier, if available.
- Severity supplied by the source.
- Source and publication date.
- Available remediation.
- Update status.

The interface should distinguish:

- Security update available.
- Update downloaded.
- Update awaiting approval.
- Update installed.
- Update failed.
- Update unavailable.

Security updates must follow Doku's release management, package verification and rollback policies.

## **7.6 External device safety**

This section integrates with System Guardian / Device Manager.

It provides visibility into:

- Registered USB devices.
- Recently connected external storage.
- Scan status.
- Device trust status.
- Restricted devices.
- Security events associated with external devices.

Recommended behaviours include:

- Treat newly connected storage as untrusted until assessed.
- Scan files before opening or executing them where supported.
- Keep operating system autorun disabled through appropriate device policies.
- Never automatically execute programs from removable storage.
- Make device restrictions transparent to authorised users.
- Record significant security actions.

The Security Centre should not become a second file manager.

Detailed file operations remain in System Guardian / Device Manager.

# **8. Access & Identity**

Core V1 workspace

Access & Identity allows authorised personnel to monitor who can access the business's Doku environment and review important authentication activity.

## **8.1 Access overview**

The overview displays:

- Active user sessions.
- Recent successful sign-ins.
- Failed sign-in attempts.
- Suspicious access events.
- Recently revoked sessions.
- Accounts requiring security review.
- Relevant authentication configuration status.

## **8.2 Active Sessions**

The Active Sessions page lists authenticated sessions.

\
┌──────────────────────────────────────────────────────────────────────────────┐\
│ ACTIVE SESSIONS                                                              │\
├──────────────────────────────────────────────────────────────────────────────┤\
│ User       Device          Location/Network    Started       Status          │\
│                                                                              │\
│ Admin      Office-PC       Local Network        09:10         Active          │\
│ Manager    Laptop-02       Branch Network       10:25         Active          │\
│ Cashier    POS-Terminal    Local Network        11:05         Active          │\
│                                                                              │\
└──────────────────────────────────────────────────────────────────────────────┘\


Session information may include:

- User identity.
- Session identifier.
- Device identity.
- Device registration status.
- Authentication method.
- Session start time.
- Last activity time.
- IP address or network information, where available and appropriate.
- Session status.
- Session expiration.
- Branch or organisational context.

Location information must not imply precise physical tracking when only network-derived information is available.

### **Session actions**

Authorised administrators may:

- View session details.
- Revoke a session.
- Request reauthentication.
- Review related access events.

Revoking a session must invalidate the relevant backend session or token according to the authentication architecture.

The UI must not simply remove a row and imply that access has been terminated.

### **Session revocation confirmation**

Before revocation, the interface should display:

- User.
- Device.
- Session.
- Last activity.
- Reason for revocation.
- Consequences.

A confirmation is required.

High-impact revocation actions may require additional authentication or approval under policy.

## **8.3 Sign-in Activity**

The Sign-in Activity page displays authentication events.

Fields include:

| Field          | Description                                                         |
| -------------- | ------------------------------------------------------------------- |
| User           | Account involved                                                    |
| Event          | Successful sign-in, failed sign-in, logout or other supported event |
| Date and time  | Recorded event time                                                 |
| Device         | Device identifier, if available                                     |
| Network        | Available network information                                       |
| Authentication | Method used                                                         |
| Outcome        | Success, failure, blocked or challenged                             |
| Reason         | Safe, non-sensitive explanation                                     |

### **Event filters**

Users may filter by:

- Date range.
- User.
- Device.
- Branch.
- Event type.
- Outcome.
- Risk level.

### **Suspicious sign-in activity**

Doku may identify patterns such as:

- Repeated failed attempts.
- Sign-ins from newly registered devices.
- Unexpected access patterns.
- Access from unusual network locations.
- Access outside configured working periods, where such a policy exists.

These are indicators for investigation, not proof of malicious activity.

## **8.4 User Access**

The User Access page presents the security-related view of business users.

It may show:

- Account status.
- Assigned roles.
- Permission summary.
- Authentication configuration.
- Active sessions.
- Recent security events.
- Access review status.

Employee information and employment records remain in Administration & Workforce.

### **Account actions**

Depending on authority:

- Review access.
- Request a role review.
- Initiate account suspension.
- Initiate account reactivation.
- Revoke active sessions.
- Request password reset or authentication recovery.
- Review access history.

Changes to user roles and permissions must be handled through Identity and Authority services.

The Security Centre must not independently maintain a second permissions database.

## **8.5 Multi-factor authentication**

Where supported by the configured identity provider, the interface may display:

- MFA enabled.
- MFA not enabled.
- MFA required by policy.
- MFA enrolment pending.
- MFA recovery required.
- MFA status unavailable.

The Security Centre must not display authentication secrets, recovery codes or private authentication material.

MFA enforcement is governed by the identity and authority architecture.

## **8.6 Access Reviews**

Access Reviews allow authorised personnel to periodically examine whether users still require their assigned access.

A review may include:

- User identity.
- Current role.
- Assigned permissions.
- Business or branch scope.
- Last activity.
- Access justification.
- Reviewer.
- Review due date.
- Review outcome.

Possible outcomes:

- Access confirmed.
- Access requires modification.
- Access requires removal.
- Review pending.
- Escalated for approval.

An access review does not itself grant or remove permissions. Approved changes are submitted through the Authority and Identity services.

# **9. Devices & Trust**

This section provides a security-focused view of registered Doku devices.

It complements the Device Manager rather than replacing it.

## **9.1 Device overview**

Display:

- Total registered devices.
- Trusted devices.
- Devices requiring review.
- Restricted devices.
- Devices not reporting.
- Recently registered devices.

## **9.2 Registered Devices**

The device table should include:

| Field              | Description                                           |
| ------------------ | ----------------------------------------------------- |
| Device name        | Human-readable name                                   |
| Device ID          | Unique registered identifier                          |
| Device type        | Desktop, laptop, terminal, server or supported device |
| Branch             | Assigned organisational location                      |
| Owner or custodian | Responsible person, where configured                  |
| Trust state        | Current trust assessment                              |
| Last reported      | Last successful status update                         |
| Doku installation  | Associated installation                               |
| Status             | Active, inactive, restricted or revoked               |

## **9.3 Device trust details**

Opening a device displays:

- Device identity.
- Registration date.
- Device ownership or assignment.
- Registered installation.
- Trust state.
- Supported security information.
- Active sessions.
- Recent security events.
- Last connection.
- Device restrictions.
- Registration and revocation history.

### **Device trust states**

- Trusted.
- Pending verification.
- Unverified.
- Restricted.
- Revoked.
- Offline.
- Unknown.

Offline does not automatically mean untrusted.

The interface must distinguish device connectivity from device trust.

## **9.4 Device registration**

The registration workflow should:

1. Identify the device.
2. Establish its identity using the supported registration mechanism.
3. Associate it with the appropriate organisation or branch.
4. Verify registration authority.
5. Apply applicable security policies.
6. Record the registration event.
7. Display the resulting trust state.

Registration should not automatically grant unrestricted access to business data.

## **9.5 Device restrictions**

Authorised administrators may be able to:

- Restrict a device.
- Revoke device registration.
- Require re-verification.
- Review device activity.
- Revoke associated sessions.

These actions must follow the Authority Service and require confirmation.

Where a device is offline, the interface must explain that local enforcement or session invalidation may be delayed until communication resumes.

Doku must not claim that an offline device has received a restriction command.

# **10. Security Incidents**

Core V1 workspace

Security Incidents is the central workspace for investigating and coordinating security-related events.

An alert is not automatically an incident.

A security event may generate an alert, and an authorised user or configured workflow may create an incident for investigation.

## **10.1 Incident overview**

The overview displays:

- Active incidents.
- Critical incidents.
- Incidents awaiting assignment.
- Incidents under investigation.
- Incidents awaiting approval.
- Incidents awaiting resolution.
- Recently closed incidents.

## **10.2 Incident categories**

Suggested categories include:

- Suspicious sign-in.
- Unauthorised access attempt.
- Account compromise suspected.
- Device trust failure.
- Endpoint protection alert.
- Malware detection reported by provider.
- Suspicious file activity.
- Application integrity failure.
- Security configuration change.
- Data access anomaly.
- Unusual administrative activity.
- CCTV/NVR security event.
- Physical security alert.
- Security service outage.
- Unknown or unclassified event.

The categories should be extensible.

## **10.3 Incident list**

\
┌──────────────────────────────────────────────────────────────────────────────┐\
│ SECURITY INCIDENTS                                                           │\
├──────────────────────────────────────────────────────────────────────────────┤\
│ ID       Incident                Severity       Status        Assigned       │\
│                                                                              │\
│ SEC-014  Suspicious sign-in      High           Investigating  Admin          │\
│ SEC-013  Device trust failure    Medium         Open           Security       │\
│ SEC-012  Protection service down Low            Monitoring     System         │\
│                                                                              │\
└──────────────────────────────────────────────────────────────────────────────┘\


The table should support filtering and sorting by:

- Severity.
- Status.
- Category.
- Date.
- Branch.
- Assigned person.
- Affected device.
- Affected user.
- Incident source.

## **10.4 Incident severity**

| Severity      | Meaning                                         |
| ------------- | ----------------------------------------------- |
| Critical      | Immediate security response may be necessary    |
| High          | Significant risk requiring prompt investigation |
| Medium        | Security concern requiring investigation        |
| Low           | Limited or informational security concern       |
| Informational | Event recorded for awareness                    |

Severity is assigned according to defined rules or authorised assessment.

AI may recommend a severity but cannot silently override the authoritative incident record.

## **10.5 Incident lifecycle**

\
Detected\
&#x20;  │\
&#x20;  ▼\
Alert Created\
&#x20;  │\
&#x20;  ▼\
Incident Opened\
&#x20;  │\
&#x20;  ▼\
Assigned\
&#x20;  │\
&#x20;  ▼\
Investigating\
&#x20;  │\
&#x20;  ├──► Awaiting Approval\
&#x20;  │\
&#x20;  ▼\
Response / Containment\
&#x20;  │\
&#x20;  ▼\
Monitoring\
&#x20;  │\
&#x20;  ▼\
Resolution Review\
&#x20;  │\
&#x20;  ▼\
Closed\


The incident lifecycle must support:

- Reopening.
- Escalation.
- Reassignment.
- Additional evidence.
- Approval requests.
- Documented closure.
- Related incidents.

An incident must not be closed merely because its originating alert disappears.

## **10.6 Incident detail workspace**

The incident detail page should be divided into clear panels.

\
┌──────────────────────────────────────────────────────────────────────────────┐\
│ INCIDENT SEC-014                                        HIGH                  │\
│ Suspicious sign-in activity                                                  │\
├──────────────────────────────────────────────────────────────────────────────┤\
│                                                                              │\
│ SUMMARY                                                                      │\
│ Suspicious access pattern identified for a registered user account          │\
│                                                                              │\
├────────────────────────────────────┬─────────────────────────────────────────┤\
│ INCIDENT DETAILS                   │ RESPONSE                                │\
│                                    │                                         │\
│ Category                           │ Assigned to                             │\
│ Severity                           │ Current status                          │\
│ Detected time                      │ Response owner                          │\
│ Affected user                      │ Escalation                              │\
│ Affected device                    │ Approval state                          │\
│ Source                             │                                         │\
│                                    │ Available actions                       │\
├────────────────────────────────────┴─────────────────────────────────────────┤\
│ TIMELINE                                                                     │\
│                                                                              │\
│ 09:15 Event detected                                                         │\
│ 09:17 Alert generated                                                        │\
│ 09:20 Incident opened                                                        │\
│ 09:30 Investigation started                                                  │\
│                                                                              │\
├──────────────────────────────────────────────────────────────────────────────┤\
│ EVIDENCE                                                                     │\
│ Related sign-ins, device details, authentication records and notes           │\
├──────────────────────────────────────────────────────────────────────────────┤\
│ ACTIVITY / COMMENTS / APPROVAL HISTORY                                       │\
└──────────────────────────────────────────────────────────────────────────────┘\


### **Incident information**

Every incident should include:

- Unique incident ID.
- Incident title.
- Category.
- Severity.
- Current status.
- Detection source.
- Detection time.
- Affected organisation and branch.
- Affected users, devices or services.
- Incident description.
- Assigned investigator.
- Related alerts.
- Evidence references.
- Timeline.
- Response history.
- Approval history.
- Closure reason.

## **10.7 Investigation**

The investigation workspace should provide access to relevant evidence.

Examples:

- Sign-in records.
- Session history.
- Device trust history.
- Endpoint protection findings.
- Application integrity records.
- Administrative changes.
- Relevant audit records.
- CCTV/NVR event references, if authorised.

Evidence should retain its source and integrity information.

The interface must not modify original evidence simply because an investigator adds notes or interpretations.

## **10.8 Response and containment**

Possible response actions depend on the incident type and supported integrations.

Examples:

- Revoke a user session.
- Request account suspension.
- Restrict a device.
- Request a security scan.
- Initiate supported quarantine.
- Disable a compromised integration.
- Notify an authorised security administrator.
- Escalate to a designated response team.

Actions must be subject to policy and authority.

Some actions may be prepared by Doku and require approval before execution.

### **Response action confirmation**

Before a consequential action, display:

- What will happen.
- Why it is recommended.
- Affected user, device or service.
- Expected impact.
- Whether the action is reversible.
- Whether it requires approval.
- What will be recorded.

## **10.9 Incident closure**

Closure requires:

- Recorded resolution.
- Resolution summary.
- Evidence or supporting references, where appropriate.
- Closure reason.
- Closing user or authorised service.
- Closure timestamp.

High-severity incidents may require a separate reviewer.

The incident record remains available according to the retention policy.

# **11. Audit & Activity**

Core V1 workspace

Audit & Activity provides an authorised business-facing view of important security and administrative actions.

It is a presentation layer over the Trust Service and other authoritative event sources.

## **11.1 Audit overview**

The page displays:

- Recent security events.
- User access changes.
- Permission changes.
- Device registration and revocation.
- Session revocations.
- Security configuration changes.
- Incident response actions.
- Administrative approvals.
- Integration changes.

## **11.2 Audit activity table**

\
┌──────────────────────────────────────────────────────────────────────────────┐\
│ AUDIT & ACTIVITY                                                             │\
├──────────────────────────────────────────────────────────────────────────────┤\
│ Time       Actor         Activity                  Resource       Outcome     │\
│                                                                              │\
│ 14:10      Admin         Session revoked           User-102       Success     │\
│ 13:55      Admin         Device registered         Device-005     Success     │\
│ 13:21      System        Sign-in failed            User-014       Blocked     │\
│ 12:50      Manager       Access review submitted   User-018       Success     │\
│                                                                              │\
└──────────────────────────────────────────────────────────────────────────────┘\


## **11.3 Audit filters**

- Date range.
- Actor.
- Action category.
- Affected resource.
- Branch.
- Outcome.
- Source system.
- Event severity.
- Incident reference.

## **11.4 Audit record detail**

Each audit entry should display:

- Event identifier.
- Event type.
- Actor identity.
- Actor type.
- Target resource.
- Timestamp.
- Source service.
- Device or session reference, where available.
- Outcome.
- Relevant reason or justification.
- Approval reference, where applicable.
- Integrity verification status.

### **Actor types**

Doku must distinguish between:

- Human user.
- Doku AI agent.
- Trusted system service.
- Registered device.
- External integration.

AI actions must not be recorded as though a human performed them.

## **11.5 Trust records**

The Security Centre may display verification information from the Doku Trust Service.

Examples:

- Record integrity status.
- Record verification result.
- Source identity.
- Timestamp.
- Sequence or event reference.
- Related record references.

The UI should not expose cryptographic secrets or private signing keys.

### **Audit integrity**

The interface should distinguish:

- Verified record.
- Verification failed.
- Verification unavailable.
- Record incomplete.
- Pending synchronisation.

If a record cannot be verified, Doku must communicate that limitation.

## **11.6 Exporting audit records**

Authorised users may export permitted audit information.

Supported export formats may include:

- CSV.
- PDF.
- JSON, for technical administration.

Export controls must consider:

- User authority.
- Sensitive information.
- Business scope.
- Retention requirements.
- Data portability.
- Audit logging of the export itself.

The export must not silently omit records without explaining the selected scope or filters.

# **12. CCTV & Physical Security**

This section establishes the foundations for future integration with CCTV, NVR and compatible physical security systems.

It must not be interpreted as a commitment to build a complete video surveillance platform inside Doku V1.

## **12.1 Purpose**

The CCTV & Physical Security workspace provides an authorised business-facing overview of connected physical security systems.

It may support:

- CCTV/NVR registration.
- Camera connection status.
- Recording status.
- Security event visibility.
- Recording archive references.
- Authorised remote viewing.
- Incident linkage.
- Security personnel coordination.

## **12.2 Architecture principle**

Doku should integrate with compatible CCTV/NVR systems through controlled integration services or gateways.

It should not require every camera to connect directly to the public internet or directly to Doku Prime.

Preferred architecture:

\
CCTV Cameras\
&#x20;    │\
&#x20;    ▼\
Local NVR / Recording System\
&#x20;    │\
&#x20;    ▼\
Doku Video Integration Gateway\
&#x20;    │\
&#x20;    ▼\
Doku Security Services\
&#x20;    │\
&#x20;    ├── Security Centre\
&#x20;    ├── Security Incidents\
&#x20;    ├── Audit & Trust\
&#x20;    └── Authorised Video Viewer\


The integration gateway is responsible for controlled communication with supported camera and recording systems.

Where possible, video remains within the business's local network or approved recording environment.

## **12.3 Camera Overview**

The Camera Overview displays:

- Registered cameras.
- Connected NVR systems.
- Online cameras.
- Offline cameras.
- Recording status.
- Camera groups.
- Branch or location.
- Last successful status update.

## **12.4 Registered CCTV/NVR systems**

Each registered system should have:

- System name.
- Provider or manufacturer.
- Model, where available.
- Integration type.
- Network or local connection reference.
- Associated branch.
- Registration status.
- Connection health.
- Last successful communication.
- Responsible administrator.

Sensitive credentials must never be displayed in plain text.

## **12.5 Camera status**

Suggested states:

| State         | Meaning                                     |
| ------------- | ------------------------------------------- |
| Online        | Camera is responding                        |
| Offline       | Camera is not responding                    |
| Recording     | Recording status confirmed by provider      |
| Not Recording | Provider reports no active recording        |
| Degraded      | Connection or recording quality is impaired |
| Unknown       | Status cannot be established                |
| Restricted    | Access is restricted by policy              |

Doku must distinguish camera connectivity from recording status.

A connected camera is not necessarily recording.

## **12.6 Authorised video viewing**

Where supported, authorised users may open a video viewer.

The viewer should support:

- Live stream, where permitted.
- Recorded footage, where permitted.
- Camera selection.
- Time selection.
- Full-screen mode.
- Playback controls.
- Incident linkage.
- Access audit information.

The viewer may be implemented as a detachable workspace panel.

Video viewing should not be enabled for users who lack the relevant branch, camera and recording permissions.

## **12.7 Recording and archive status**

The interface may display:

- Recording availability.
- Storage condition.
- Retention configuration.
- Archive availability.
- Recording gaps.
- Export availability.

Actual recording retention remains controlled by the underlying NVR or video storage service.

Doku should not imply that a recording exists when the provider has not confirmed its availability.

## **12.8 Physical security events**

Supported systems may provide events such as:

- Motion detection.
- Camera disconnection.
- Recording interruption.
- Door or access-control alerts, where integrated.
- NVR health warnings.
- Other supported alarm events.

Each event should identify its source and provider.

AI-assisted video analysis is optional and must not be assumed to exist in V1.

## **12.9 CCTV privacy requirements**

The CCTV integration must follow the established Doku security and privacy principles.

Requirements:

- Camera access is explicitly authorised.
- Access is restricted by organisation and branch.
- Video viewing is auditable.
- Recording exports are controlled.
- Camera credentials are securely stored.
- Camera systems are not publicly exposed by default.
- No covert recording capability is introduced.
- No default facial recognition.
- No default employee scoring or productivity monitoring.
- No automatic identity inference from camera footage.
- Access and retention policies are visible to authorised administrators.

Where a business uses cameras in a workplace, appropriate employee and visitor notices and applicable legal requirements must be addressed.

# **13. Security Administration**

Authorised administration

Security Administration provides controlled access to security configuration and governance.

It is not a general replacement for Doku's Enterprise Administration or Authority services.

## **13.1 Security Administration overview**

The workspace contains:

- Security policies.
- Security role assignments.
- Approval requirements.
- Authentication policies.
- Device trust policies.
- Session policies.
- Protection integration configuration.
- Security notifications.
- Security retention settings.
- Security administrator assignments.

## **13.2 Security policies**

A policy should contain:

- Policy name.
- Description.
- Policy category.
- Scope.
- Current value.
- Status.
- Version.
- Effective date.
- Last modified by.
- Approval status.

Policies may apply at:

- Organisation level.
- Branch level.
- Department level.
- Device group level.
- Supported service level.

The policy hierarchy must be explicit.

A branch policy cannot silently override a mandatory organisation-level security requirement.

## **13.3 Policy management workflow**

1. Authorised administrator opens a policy.
2. Doku displays the current configuration.
3. Administrator proposes a change.
4. Doku validates the proposed configuration.
5. Approval is requested where required.
6. Authorised authority approves or rejects the change.
7. Configuration Service applies the approved change.
8. The result is recorded in Trust and audit records.
9. The Security Centre displays the resulting state.

The interface must distinguish:

- Current configuration.
- Proposed configuration.
- Pending approval.
- Applied configuration.
- Failed configuration.
- Configuration requiring synchronisation.

## **13.4 Security roles**

Security roles are defined through the established Identity and Authority architecture.

Possible role templates include:

| Role                   | Typical responsibility                   |
| ---------------------- | ---------------------------------------- |
| Business Owner         | Overall business security oversight      |
| Security Administrator | Security configuration and monitoring    |
| Security Investigator  | Incident investigation                   |
| Device Administrator   | Device registration and trust management |
| CCTV Administrator     | Camera and NVR integration management    |
| Security Reviewer      | Review of sensitive security actions     |
| Auditor                | Read-only audit access                   |

These are templates, not mandatory fixed roles.

A business may create its own roles.

## **13.5 Separation of duties**

Sensitive actions should support separation of duties.

Examples:

- A user proposing a sensitive policy change may not be permitted to approve it.
- A user requesting access escalation may require another authorised person to approve it.
- A high-severity incident may require independent closure review.
- An administrator should not be able to erase the audit record of their own actions.

The exact requirements are defined through Authority policies.

## **13.6 Emergency access**

Doku may support controlled emergency or break-glass access.

This capability must be tightly governed.

Requirements:

- Explicit emergency justification.
- Strong authentication.
- Time-limited access.
- Limited scope.
- Automatic expiry.
- Immediate audit recording.
- Post-use review.
- Notification to appropriate authorised personnel.

Emergency access must not create permanent administrator privileges.

# **14. Notifications and escalation**

Security notifications must be available through Doku's global Notification and Activity Centre.

## **14.1 Notification categories**

- Critical security incident.
- High-priority security alert.
- Suspicious sign-in.
- Session revocation.
- Device trust change.
- Endpoint protection failure.
- Security integration outage.
- Policy change requiring approval.
- CCTV/NVR disconnection.
- Incident assignment.
- Incident escalation.
- Incident closure.

## **14.2 Notification delivery**

Supported delivery methods depend on configured services.

Potential methods:

- In-app notification.
- Desktop notification.
- Email integration.
- Other approved notification channels.

The interface must show whether a notification was:

- Created.
- Delivered.
- Read.
- Acknowledged.
- Escalated.
- Failed.

Delivery failure must not silently erase the underlying security event.

## **14.3 Escalation rules**

An authorised administrator may configure escalation rules.

Example:

\
Critical incident detected\
&#x20;      │\
&#x20;      ▼\
Notify Security Administrator\
&#x20;      │\
&#x20;      ▼\
Acknowledgement required\
&#x20;      │\
&#x20;      ├── Acknowledged → Investigation begins\
&#x20;      │\
&#x20;      └── Not acknowledged within policy period\
&#x20;                   │\
&#x20;                   ▼\
&#x20;             Notify Business Owner\


Escalation timing and recipients must be explicitly configured.

Doku must not invent an emergency response team or imply that a person has been notified when delivery has not been confirmed.

# **15. Doku Security Intelligence**

Doku Intelligence integrates with the Security Centre to help users understand security information and prepare appropriate responses.

It is an assistance layer, not an independent security authority.

## **15.1 Intelligence capabilities**

Doku may:

- Explain security alerts in plain language.
- Summarise security activity.
- Explain why an incident was created.
- Identify patterns in available records.
- Recommend investigation steps.
- Prepare incident summaries.
- Assist with access reviews.
- Explain policy settings.
- Generate security reports.
- Summarise CCTV/NVR events where authorised.
- Prepare proposed response actions.

## **15.2 Contextual Security Assistant**

The assistant should understand the current workspace context.

For example, when a user opens an incident, the assistant should be able to answer:

- What happened?
- When was it detected?
- Which account or device was involved?
- What evidence supports the finding?
- What should I investigate next?
- What actions are available to me?
- Which actions require approval?

It should not need the user to manually repeat information already available in the authorised incident context.

## **15.3 Example interaction**

**User:**

"Why is this device marked as requiring review?"

**Doku:**

"The device has not completed its latest trust verification. Its last successful report was received yesterday. There is not enough current information to confirm its present status."

**Suggested actions:**

- Review device details.
- Request re-verification.
- Review recent device activity.

Doku should avoid unsupported claims such as declaring a device compromised merely because it has not connected recently.

## **15.4 AI action boundaries**

Doku Intelligence may prepare or recommend actions.

It must not independently:

- Grant itself security permissions.
- Disable mandatory protection.
- Change administrator authority.
- Remove audit records.
- Delete suspicious files.
- Restore quarantined files without authority.
- Close critical incidents.
- Revoke unrelated user accounts.
- Disable CCTV recording.
- Export private recordings.
- Override approvals.

Consequential actions must follow the established orchestration, authority and approval architecture.

## **15.5 Evidence and explanation**

Every material security recommendation should identify:

- Relevant source records.
- Detection time.
- Assessment method, where available.
- Assumptions.
- Confidence or uncertainty.
- Limitations.
- Proposed next step.

AI-generated summaries must not replace original records.

# **16. Security reporting**

The Security Centre should provide useful reporting for business owners and authorised administrators.

## **16.1 Standard reports**

Potential reports include:

1. Security Overview Report.
2. Security Incident Report.
3. User Access Report.
4. Active Sessions Report.
5. Device Trust Report.
6. Protection Service Status Report.
7. Audit Activity Report.
8. Security Configuration Report.
9. CCTV/NVR Status Report.
10. Security Review Report.

## **16.2 Report contents**

Reports should identify:

- Organisation and branch.
- Reporting period.
- Generated date.
- Report creator.
- Included systems.
- Findings.
- Missing information.
- Important incidents.
- Recommendations.
- Data limitations.

## **16.3 Reporting access**

A report's visibility must follow the authority of the user generating and viewing it.

A branch manager must not gain access to organisation-wide security information simply by receiving a report export.

# **17. Security Centre workspace behaviour**

The Security Centre must use the established Doku Workspace Manager.

## **17.1 Detachable panels**

The following panels should support detachment where technically appropriate:

- Security Overview.
- Incident Queue.
- Incident Investigation.
- Active Sessions.
- Device Trust.
- Audit Activity.
- CCTV Viewer.
- Security Intelligence.

## **17.2 Multi-monitor workflows**

Example:

\
MONITOR 1                         MONITOR 2\
┌───────────────────────────┐     ┌────────────────────────────┐\
│ SECURITY OVERVIEW         │     │ INCIDENT INVESTIGATION     │\
│                           │     │                            │\
│ Current status            │     │ Incident evidence          │\
│ Active incidents          │     │ Timeline                   │\
│ Protection status         │     │ Response actions           │\
│ Recent activity           │     │ Investigation notes        │\
└───────────────────────────┘     └────────────────────────────┘\
\
MONITOR 3\
┌──────────────────────────────────────────────────────────────┐\
│ CCTV / NVR VIEWER                                            │\
│                                                              │\
│ Authorised camera streams and recording playback             │\
└──────────────────────────────────────────────────────────────┘\


The user may save this as a Security Investigation workspace profile.

## **17.3 Workspace profiles**

Suggested profiles:

- Security Overview.
- Incident Investigation.
- Access Monitoring.
- Device Security.
- Audit Review.
- CCTV Monitoring.
- Security Administration.

Workspace profiles control layout only.

They do not grant permissions.

# **18. User roles and permissions**

The Security Centre must use the established Identity and Authority services.

## **18.1 Permission categories**

Suggested permission categories:

| Permission                       | Description                              |
| -------------------------------- | ---------------------------------------- |
| `security.view_overview`         | View security overview                   |
| `security.view_protection`       | View protection information              |
| `security.manage_protection`     | Manage supported protection integrations |
| `security.view_access`           | View access and identity activity        |
| `security.manage_sessions`       | Revoke authorised sessions               |
| `security.view_devices`          | View registered device security          |
| `security.manage_devices`        | Manage device trust and restrictions     |
| `security.view_incidents`        | View security incidents                  |
| `security.manage_incidents`      | Assign and manage incidents              |
| `security.investigate_incidents` | Access incident investigation tools      |
| `security.approve_responses`     | Approve restricted response actions      |
| `security.view_audit`            | View audit activity                      |
| `security.export_audit`          | Export permitted audit information       |
| `security.view_cctv`             | View authorised camera information       |
| `security.manage_cctv`           | Manage CCTV/NVR integration              |
| `security.view_policies`         | View security policies                   |
| `security.manage_policies`       | Propose or modify permitted policies     |
| `security.approve_policies`      | Approve restricted policy changes        |
| `security.manage_integrations`   | Manage approved security integrations    |
| `security.view_reports`          | View permitted security reports          |

These names are proposed API-level permission identifiers. They must be aligned with the final Authority Service permission registry.

## **18.2 Role examples**

| Role                   | Typical access                                              |
| ---------------------- | ----------------------------------------------------------- |
| Business Owner         | Security overview, reports and authorised approvals         |
| Security Administrator | Broad security administration                               |
| Security Investigator  | Incident and evidence access                                |
| Device Administrator   | Device security management                                  |
| CCTV Administrator     | CCTV/NVR management                                         |
| Auditor                | Read-only audit and security reports                        |
| Branch Manager         | Branch-scoped security overview and incidents               |
| General Employee       | Limited security notices and permitted self-service actions |

## **18.3 Scope restrictions**

Permissions must be evaluated together with scope.

Examples:

- Organisation-wide.
- Branch-specific.
- Department-specific.
- Device-group-specific.
- Incident-specific.
- Camera-group-specific.

A user with permission to view incidents does not automatically have permission to view all incidents across the organisation.

# **19. Offline and synchronisation behaviour**

Doku is designed as a local-first business platform.

The Security Centre must therefore operate honestly when internet connectivity or central services are unavailable.

## **19.1 Offline capabilities**

Depending on the local installation, users may still be able to:

- View locally available security records.
- Review previously synchronised audit activity.
- View locally registered devices.
- Review locally available incident information.
- Create local incident notes.
- Review local protection service status.
- Perform supported local security operations.

Actual capabilities depend on which services and integrations are installed locally.

## **19.2 Offline limitations**

The interface must clearly identify actions that cannot currently be completed.

Examples:

- Cloud identity verification unavailable.
- Remote device status unavailable.
- Central audit synchronisation pending.
- Remote CCTV viewer unavailable.
- Cloud threat intelligence unavailable.
- External provider connection unavailable.

Doku must not imply that cloud-based checks or external security updates continue running when their required connections are unavailable.

## **19.3 Stale information**

Every important status should be associated with a last-updated time.

Example:

> Last confirmed device status: 10:15 AM. Current connection unavailable. Device state may have changed since the last report.

## **19.4 Synchronisation conflicts**

Security records should not be silently overwritten during synchronisation.

Conflicts involving security events, audit records or incident updates must follow the authoritative Trust and Synchronisation service rules.

Security events should retain their original source timestamps and identities.

# **20. Error, warning and recovery states**

The Security Centre must provide understandable feedback for common failure conditions.

| Condition                      | UI response                                        |
| ------------------------------ | -------------------------------------------------- |
| Security service unavailable   | Show service unavailable and last known status     |
| Endpoint provider disconnected | Show connection failure and last successful report |
| Audit verification failed      | Mark record verification as failed                 |
| Device offline                 | Show last known state and report time              |
| Session revocation failed      | Preserve session record and show failure           |
| Policy update rejected         | Show validation or authority reason                |
| Approval pending               | Show pending state and responsible approver        |
| CCTV connection lost           | Show camera/NVR unavailable                        |
| Recording status unknown       | Explicitly mark as unknown                         |
| Synchronisation pending        | Show local and central record status               |
| Insufficient permission        | Explain that access is restricted                  |
| Evidence unavailable           | Preserve incident and identify missing evidence    |

The interface should never convert an unknown condition into a successful status.

# **21. Security Centre visual design**

The Security Centre must follow the established Doku V1 design system.

## **21.1 Visual principles**

- Professional and trustworthy.
- Clear information hierarchy.
- Low visual clutter.
- Consistent status presentation.
- Strong readability.
- Understandable for non-technical business owners.
- Detailed enough for authorised technical personnel.
- Consistent with the rest of Doku.

## **21.2 Status colours**

Suggested semantic use:

| Status        | Visual treatment |
| ------------- | ---------------- |
| Healthy       | Green            |
| Attention     | Amber            |
| Elevated risk | Orange           |
| Critical      | Red              |
| Unknown       | Neutral grey     |
| Disabled      | Neutral muted    |
| Informational | Blue             |

Colour must never be the only means of communicating a security state.

Icons, labels and explanatory text must accompany meaningful status indicators.

## **21.3 Tables and records**

Security tables should support:

- Search.
- Sorting.
- Filtering.
- Pagination or virtualised lists.
- Row selection where appropriate.
- Detail panels.
- Export where authorised.
- Contextual actions.

Sensitive information must not be exposed in table previews unnecessarily.

## **21.4 Confirmation dialogs**

Confirmation dialogs are required for consequential actions such as:

- Revoking sessions.
- Restricting devices.
- Suspending accounts.
- Changing security policies.
- Disabling security integrations.
- Restoring quarantined files.
- Exporting sensitive recordings.
- Closing incidents that require review.

Dialogs must clearly explain the consequences.

# **22. KivyMD UI component architecture**

The Security Centre should be implemented as a modular Doku desktop component.

Suggested package structure:

```
doku/
└── components/
    └── security_centre/
        ├── __init__.py
        ├── manifest.json
        ├── component.py
        │
        ├── views/
        │   ├── security_overview.py
        │   ├── system_protection.py
        │   ├── endpoint_protection.py
        │   ├── file_scanning.py
        │   ├── application_security.py
        │   ├── access_identity.py
        │   ├── active_sessions.py
        │   ├── sign_in_activity.py
        │   ├── user_access.py
        │   ├── access_reviews.py
        │   ├── device_trust.py
        │   ├── registered_devices.py
        │   ├── security_incidents.py
        │   ├── incident_detail.py
        │   ├── incident_investigation.py
        │   ├── audit_activity.py
        │   ├── trust_records.py
        │   ├── cctv_overview.py
        │   ├── cctv_viewer.py
        │   ├── security_administration.py
        │   ├── security_policies.py
        │   └── security_intelligence.py
        │
        ├── widgets/
        │   ├── security_status_card.py
        │   ├── protection_status_card.py
        │   ├── incident_card.py
        │   ├── incident_timeline.py
        │   ├── security_event_row.py
        │   ├── active_session_row.py
        │   ├── device_trust_card.py
        │   ├── audit_record_view.py
        │   ├── evidence_panel.py
        │   ├── approval_status.py
        │   ├── security_health_indicator.py
        │   └── confirmation_dialogs.py
        │
        ├── services/
        │   ├── security_api.py
        │   ├── incident_service.py
        │   ├── access_service.py
        │   ├── device_security_service.py
        │   ├── protection_service.py
        │   ├── audit_service.py
        │   └── cctv_service.py
        │
        ├── state/
        │   ├── security_state.py
        │   ├── incident_state.py
        │   └── access_state.py
        │
        ├── permissions/
        │   └── security_permissions.py
        │
        ├── layouts/
        │   ├── security_overview.kv
        │   ├── incident_detail.kv
        │   └── security_panels.kv
        │
        └── tests/
            ├── test_security_permissions.py
            ├── test_incident_workflows.py
            ├── test_session_management.py
            ├── test_device_trust.py
            ├── test_audit_display.py
            └── test_offline_behaviour.py
```

This is a proposed implementation structure and must be reconciled with the established Doku V1 project structure.

## **22.1 Component responsibilities**

### **Views**

Present the different Security Centre workspaces.

### **Widgets**

Provide reusable UI elements.

### **Services**

Communicate with the backend APIs through approved service interfaces.

### **State**

Manage UI state, selected context, loading state and refresh status.

### **Permissions**

Provide UI-level permission awareness.

The backend remains authoritative for access enforcement.

## **22.2 UI implementation rules**

- Use KivyMD components and the established Doku theme.
- Do not implement business rules inside UI widgets.
- Do not store authoritative security records in UI state.
- Do not bypass API authentication.
- Do not embed security credentials in application code.
- Do not allow AI-generated commands to bypass Authority Service checks.
- Use asynchronous operations for network-dependent tasks.
- Clearly show loading, failure and stale-data states.
- Support detachable workspace panels through the Workspace Manager.
- Preserve consistent behaviour across Doku business centres.

# **23. Proposed backend API integration**

The following endpoints are proposed UI-facing contracts.

They are not a redesign of the established backend architecture. Their final names and schemas must be reconciled with the existing Doku V1 API specification.

## **23.1 Security overview**

```
GET /api/v1/security/overview/
GET /api/v1/security/health/
GET /api/v1/security/protection-status/
GET /api/v1/security/attention-items/
GET /api/v1/security/recent-activity/
```

## **23.2 System protection**

```
GET /api/v1/security/protection/
GET /api/v1/security/protection/providers/
GET /api/v1/security/scans/
POST /api/v1/security/scans/
GET /api/v1/security/quarantine/
GET /api/v1/security/applications/
GET /api/v1/security/vulnerabilities/
GET /api/v1/security/external-devices/
```

Any scan or quarantine action must be supported by an authorised integration.

## **23.3 Access and identity**

```
GET /api/v1/security/sessions/
GET /api/v1/security/sign-in-events/
GET /api/v1/security/users/
GET /api/v1/security/access-reviews/
POST /api/v1/security/sessions/{session_id}/revoke/
POST /api/v1/security/access-reviews/
```

Identity and Authority services remain authoritative for user and permission changes.

## **23.4 Device trust**

```
GET /api/v1/security/devices/
GET /api/v1/security/devices/{device_id}/
GET /api/v1/security/devices/{device_id}/trust/
POST /api/v1/security/devices/{device_id}/restrict/
POST /api/v1/security/devices/{device_id}/revoke/
POST /api/v1/security/devices/{device_id}/verify/
```

## **23.5 Security incidents**

```
GET /api/v1/security/incidents/
POST /api/v1/security/incidents/
GET /api/v1/security/incidents/{incident_id}/
PATCH /api/v1/security/incidents/{incident_id}/
POST /api/v1/security/incidents/{incident_id}/assign/
POST /api/v1/security/incidents/{incident_id}/escalate/
POST /api/v1/security/incidents/{incident_id}/evidence/
POST /api/v1/security/incidents/{incident_id}/actions/
POST /api/v1/security/incidents/{incident_id}/resolve/
POST /api/v1/security/incidents/{incident_id}/close/
```

## **23.6 Audit and Trust**

```
GET /api/v1/security/audit/
GET /api/v1/security/audit/{event_id}/
GET /api/v1/security/trust-records/
GET /api/v1/security/trust-records/{record_id}/verify/
POST /api/v1/security/audit/export/
```

The API must enforce access to sensitive records and export operations.

## **23.7 CCTV/NVR foundations**

```
GET /api/v1/security/video/systems/
POST /api/v1/security/video/systems/
GET /api/v1/security/video/systems/{system_id}/
GET /api/v1/security/video/cameras/
GET /api/v1/security/video/cameras/{camera_id}/
GET /api/v1/security/video/events/
GET /api/v1/security/video/recordings/
POST /api/v1/security/video/view-sessions/
POST /api/v1/security/video/exports/
```

Video viewing and export endpoints must use short-lived, scoped authorisation mechanisms where supported.

## **23.8 Security administration**

```
GET /api/v1/security/policies/
GET /api/v1/security/policies/{policy_id}/
POST /api/v1/security/policies/
PATCH /api/v1/security/policies/{policy_id}/
POST /api/v1/security/policies/{policy_id}/submit/
POST /api/v1/security/policies/{policy_id}/approve/
GET /api/v1/security/roles/
GET /api/v1/security/notifications/
GET /api/v1/security/integrations/
```

The API must not allow an administrator to bypass required approval workflows by calling an endpoint directly.

# **24. Integration requirements**

The Security Centre depends on the following Doku services.

| Service                    | Integration purpose                          |
| -------------------------- | -------------------------------------------- |
| Identity Service           | Authentication and user identity             |
| Organisation Service       | Business and branch scope                    |
| Authority Service          | Permission and approval enforcement          |
| Data Service               | Controlled security data access              |
| API Gateway                | Secure API communication                     |
| Configuration Service      | Security policies and settings               |
| Trust Service              | Audit and integrity records                  |
| Synchronisation Service    | Local and central record synchronisation     |
| Deployment Service         | Installation and deployment trust            |
| Doku Runtime               | Component execution and isolation            |
| System Guardian            | Device and file operations                   |
| Device Manager             | Device registration and management           |
| Doku Intelligence          | Security explanations and recommendations    |
| DIP                        | Intelligence orchestration and model routing |
| DAIS                       | Future authorised security-agent workflows   |
| Notifications              | Alerts and escalation                        |
| Backup and Recovery        | Recovery readiness and restoration           |
| Administration & Workforce | Employee and role context                    |
| Operations Centre          | Operational response coordination            |
| Video Integration Gateway  | CCTV/NVR integration                         |

## **24.1 External security providers**

External security integrations should be provider-independent.

Doku should support an integration framework that allows providers to be added, replaced or removed without redesigning the Security Centre.

Each provider must have:

- Defined capabilities.
- Documented API contracts.
- Authentication requirements.
- Permission requirements.
- Supported operations.
- Data handling rules.
- Error handling.
- Version compatibility.
- Security review.

# **25. V1 implementation scope**

The complete Security Centre described in this document represents the intended UI direction. Not every capability must be implemented in the first Doku V1 release.

The first release should prioritise reliable business-facing security administration.

## **25.1 V1 required capabilities**

| Capability                                  | V1 priority                                     |
| ------------------------------------------- | ----------------------------------------------- |
| Security Overview                           | Required                                        |
| Security status and reporting freshness     | Required                                        |
| Basic protection status                     | Required                                        |
| User access overview                        | Required                                        |
| Active session monitoring                   | Required                                        |
| Session revocation                          | Required                                        |
| Sign-in activity                            | Required                                        |
| Registered device overview                  | Required                                        |
| Device trust status                         | Required                                        |
| Basic device restriction workflow           | Required where supported                        |
| Security incident list                      | Required                                        |
| Incident detail and lifecycle               | Required                                        |
| Incident assignment and notes               | Required                                        |
| Security audit activity                     | Required                                        |
| Security policy visibility                  | Required                                        |
| Authorised security administration          | Required                                        |
| Security notifications                      | Required                                        |
| Basic Doku Security Intelligence assistance | Required, subject to configured AI availability |
| Offline and stale-state presentation        | Required                                        |

## **25.2 V1 capabilities subject to available integrations**

| Capability                       | V1 treatment                                             |
| -------------------------------- | -------------------------------------------------------- |
| Endpoint protection integration  | Implement when a suitable provider and API are available |
| File scanning integration        | Implement when a supported provider is available         |
| Quarantine management            | Only when supported by the provider                      |
| Application integrity monitoring | Basic Doku package and signature checks                  |
| Vulnerability information        | Limited to available trusted sources                     |
| External device security         | Integrate with System Guardian where implemented         |
| Access reviews                   | Basic workflow                                           |
| Audit export                     | Controlled CSV/PDF export where implemented              |
| Backup status                    | Read-only integration with Backup and Recovery           |

## **25.3 Future capabilities**

The following should remain architectural foundations or future implementation work unless a concrete V1 requirement emerges:

- Advanced endpoint detection and response.
- Automated threat intelligence correlation.
- Advanced security analytics.
- Complex security orchestration.
- Automated containment across multiple systems.
- Full SIEM-style event correlation.
- Advanced vulnerability management.
- Automated penetration testing.
- CCTV live viewing across multiple providers.
- Advanced recording search and archive management.
- AI-assisted video analytics.
- Advanced physical access control integrations.
- Dedicated security operations centre workflows.
- Advanced enterprise security compliance reporting.
- Autonomous security agents with carefully governed authority.

## **25.4 V1 implementation principle**

Doku must deliver a small number of dependable security workflows before attempting sophisticated cybersecurity capabilities.

A business should be able to understand its security condition, monitor access, review devices, investigate incidents and inspect audit activity even if advanced security integrations are not installed.

# **26. Acceptance criteria**

The Security Centre UI specification is considered successfully implemented when the following conditions are satisfied.

### **Security Overview**

- Displays the current security assessment.
- Shows the last assessment time.
- Displays protection service reporting status.
- Shows active security incidents.
- Displays important security attention items.
- Shows recent security activity.
- Clearly identifies missing or stale information.
- Does not present an assessment as a security guarantee.

### **System Protection**

- Displays available protection providers.
- Distinguishes active, inactive and unavailable services.
- Displays file scan information where supported.
- Displays application integrity information.
- Shows security-relevant updates where supported.
- Integrates with System Guardian for external device security where available.
- Does not automatically delete uncertain files.
- Does not claim Doku is antivirus software without an actual supported product.

### **Access & Identity**

- Displays active sessions.
- Displays sign-in activity.
- Supports authorised session revocation.
- Shows user access information.
- Respects Identity and Authority services.
- Displays authentication configuration where supported.
- Supports scoped access reviews.
- Does not expose authentication secrets.

### **Devices & Trust**

- Displays registered devices.
- Displays device trust state.
- Shows last reporting time.
- Distinguishes offline from untrusted.
- Supports authorised device restrictions.
- Records relevant device administration actions.

### **Security Incidents**

- Displays active and resolved incidents.
- Supports incident details.
- Supports assignment and investigation.
- Supports incident evidence references.
- Supports response and escalation workflows.
- Requires appropriate authority for consequential actions.
- Records incident lifecycle changes.
- Supports controlled closure and reopening.

### **Audit & Activity**

- Displays authoritative audit records.
- Shows actor identity and actor type.
- Displays event timestamps.
- Shows audit verification status where available.
- Restricts sensitive records according to authority.
- Logs permitted exports.
- Does not allow users to modify original audit records.

### **CCTV/NVR foundations**

- Supports registered integration records.
- Displays camera and NVR status where available.
- Distinguishes connectivity from recording status.
- Respects camera and recording permissions.
- Records video access events.
- Does not expose camera systems publicly by default.
- Preserves established privacy restrictions.

### **Security Administration**

- Displays security policies.
- Supports controlled policy changes.
- Enforces approval requirements.
- Respects separation of duties.
- Supports scoped security roles.
- Records administrative actions.
- Supports controlled emergency access if implemented.

### **General platform requirements**

- Uses the established Doku desktop shell.
- Supports detachable workspace panels.
- Supports multi-monitor layouts.
- Uses KivyMD and established design components.
- Communicates offline and stale-data conditions.
- Uses backend authority enforcement.
- Does not bypass established platform services.
- Integrates with Doku Intelligence through approved interfaces.
- Does not expose private customer business data to Doku Prime.

# **27. Proposed Security Centre decision register**

The following decisions are proposed for review. They are not automatically accepted architectural decisions.

| ID         | Proposed decision                                                                                                                     | Status   |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| SEC-UI-001 | Security Centre is the primary business-facing security workspace                                                                     | Proposed |
| SEC-UI-002 | Security Centre consumes existing platform security services rather than replacing them                                               | Proposed |
| SEC-UI-003 | Security Overview is the default landing page                                                                                         | Proposed |
| SEC-UI-004 | Security status must expose freshness and information completeness                                                                    | Proposed |
| SEC-UI-005 | Security assessments must not imply guaranteed protection                                                                             | Proposed |
| SEC-UI-006 | Access monitoring must distinguish user, device, agent and service identities                                                         | Proposed |
| SEC-UI-007 | Session revocation must be enforced by backend identity services                                                                      | Proposed |
| SEC-UI-008 | Device trust must be separate from device connectivity                                                                                | Proposed |
| SEC-UI-009 | Security incidents must have a traceable lifecycle                                                                                    | Proposed |
| SEC-UI-010 | Original security evidence and audit records must remain authoritative                                                                | Proposed |
| SEC-UI-011 | Consequential response actions must follow Authority Service rules                                                                    | Proposed |
| SEC-UI-012 | Security policy changes must support approval workflows                                                                               | Proposed |
| SEC-UI-013 | Sensitive administrative actions should support separation of duties                                                                  | Proposed |
| SEC-UI-014 | CCTV/NVR integration should use a controlled local integration gateway where practical                                                | Proposed |
| SEC-UI-015 | CCTV access and recording exports must be auditable                                                                                   | Proposed |
| SEC-UI-016 | No default facial recognition or employee scoring                                                                                     | Proposed |
| SEC-UI-017 | Doku Intelligence may recommend security actions but cannot independently bypass authority                                            | Proposed |
| SEC-UI-018 | Offline and stale security information must be explicitly identified                                                                  | Proposed |
| SEC-UI-019 | Security Centre panels should support detachable multi-monitor workflows                                                              | Proposed |
| SEC-UI-020 | Advanced cybersecurity and video analytics capabilities remain outside the initial V1 implementation scope unless separately approved | Proposed |

# **28. Final design position**

The Doku Security Centre is intended to make business security understandable, visible and manageable within the same unified environment used for everyday business operations.

Its purpose is not to overwhelm business owners with technical security terminology or to imitate a professional security operations platform.

Instead, it should connect security information to practical business decisions:

- Who has access?
- Which devices are trusted?
- What has changed?
- What needs investigation?
- Which protection services are working?
- What evidence is available?
- What action is authorised?
- Who is responsible for responding?

The Security Centre must remain grounded in the established Doku architecture:

- Identity remains authoritative for identities and authentication.
- Authority remains authoritative for permissions and approvals.
- Trust remains authoritative for audit and integrity records.
- Configuration remains authoritative for security configuration.
- Synchronisation remains responsible for local and central record coordination.
- System Guardian remains responsible for detailed device and file management.
- Doku Intelligence assists with understanding and recommendations.
- Human authority remains responsible for consequential security decisions.

**The defining principle is that Doku should make security easier to understand and administer without weakening the security architecture that protects the business.**

**End of document**

**Filename:** `DOKU_V1_SECURITY_CENTRE_UI_SPECIFICATION.md`