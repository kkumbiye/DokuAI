
**Filename:** `DOKU_V1_BACKUP_AND_RECOVERY_CENTRE_UI_SPECIFICATION.md`

````
# Doku V1 — Backup & Recovery Centre UI Specification

**Document ID:** DOKU-UI-BRC-001  
**Product:** Doku  
**Company:** DokuAI  
**Version:** 1.0  
**Status:** Proposed UI specification  
**Target application:** Doku V1 Desktop  
**Primary UI technology:** KivyMD  
**Backend:** Local Doku Django REST API  
**Related architecture:** Doku Platform Core Architecture, Security Architecture, Data Architecture and Business Continuity & Disaster Recovery Policy

---

# 1. Purpose

The Backup & Recovery Centre provides business owners and authorised administrators with a unified interface for protecting Doku business information, managing backup operations, verifying recovery readiness and restoring business data when required.

The Centre must make backup and recovery understandable to ordinary business operators while providing the technical controls required by IT administrators.

It must answer five important questions:

1. Is this business's information protected?
2. When was the last successful backup?
3. Where are the backups stored?
4. Can the business recover its information if something goes wrong?
5. What would happen if the business needed to restore its system?

The Centre is not simply a file-copying interface. It is the business-facing management layer for Doku's backup, retention, integrity verification and disaster recovery services.

## 1.1 Design objectives

The interface must:

- Make backup status immediately understandable.
- Show when the last successful backup occurred.
- Identify missing, overdue or failed backups.
- Allow authorised users to configure backup policies.
- Support appropriate local and external backup destinations.
- Provide visibility into backup jobs and history.
- Support backup integrity verification.
- Make recovery points easy to inspect.
- Guide authorised users through safe restoration.
- Show the potential impact of a restore before execution.
- Support business continuity and disaster recovery planning.
- Maintain a complete record of backup and recovery activity.
- Operate reliably when internet connectivity is unavailable.
- Integrate with the System Updates & Maintenance Centre.

## 1.2 Design principles

| Principle | UI requirement |
|---|---|
| Business clarity | Explain backup and recovery in understandable language |
| Security | Protect backups, credentials and recovery access |
| Transparency | Show what is included and excluded |
| Verification | Distinguish a completed backup from a verified backup |
| Recovery safety | Preview consequences before restoring |
| Least privilege | Restrict sensitive actions to authorised users |
| Accountability | Record important operations and approvals |
| Local-first | Support local backup operations without requiring cloud connectivity |
| Portability | Preserve supported ways to recover or move business information |
| Reliability | Never report recovery readiness based only on the existence of a backup file |

---

# 2. Relationship with Other Doku Systems

The Backup & Recovery Centre must integrate with existing Doku services rather than independently implementing backup operations.

| Doku system | Responsibility |
|---|---|
| Backup & Recovery Services | Execute backup, verification and restoration operations |
| Data Service | Provide controlled access to business data |
| Identity Service | Identify the user requesting an operation |
| Authority Service | Determine permissions and approval requirements |
| Trust Service | Record security-relevant activity and audit events |
| Deployment Service | Provide installation and deployment information |
| Synchronisation Service | Coordinate supported synchronisation and recovery states |
| System Updates & Maintenance Centre | Coordinate maintenance windows and update-related recovery |
| Security Centre | Display relevant security incidents and recovery concerns |
| System Guardian | Report relevant device, storage and system health |
| Notification Centre | Deliver backup, verification and recovery alerts |
| Data Import, Export & Migration Centre | Handle data portability and migration workflows |
| Doku Intelligence | Explain backup health and identify potential risks |

The UI must never perform raw database copying, filesystem manipulation or restoration directly.

All operations must be requested through authorised backend services.

---

# 3. Important Distinction: Backup, Export, Migration and Rollback

Doku must clearly distinguish four different operations.

| Operation | Purpose | Example |
|---|---|---|
| Backup | Preserve recoverable business or installation state | Protect business data and supported configuration |
| Export | Produce portable information for another system or external use | Export customers or inventory to a supported format |
| Migration | Move information between systems or Doku installations | Import existing inventory records into Doku |
| Update rollback | Reverse a supported software update | Return to a previous application version after an update failure |

These operations must not be presented as interchangeable.

## 3.1 Doku Export Archive

A Doku Export Archive is intended for structured data portability.

It may contain selected business information, documents and metadata according to its export configuration.

It is not automatically a complete installation backup.

## 3.2 Full installation backup

A full installation backup is intended to preserve the supported recoverable state of a Doku installation.

Depending on deployment configuration, it may include:

- Business database state.
- Business configuration.
- Supported application data.
- Selected stored documents and files.
- Required metadata.
- Supported component configuration.
- Recovery manifests and integrity information.

The exact coverage depends on the backup implementation and deployment environment.

The UI must display the actual coverage of each backup policy. It must not imply that every installation backup includes every application file, external service or device configuration.

## 3.3 Restore is not rollback

A restore may replace or overwrite current business state.

An update rollback reverses a software update through the supported update recovery process.

A restore operation must therefore have its own review, approval, safety and audit workflow.

---

# 4. Global Centre Layout

The Backup & Recovery Centre follows the established Doku desktop shell and design system.

## 4.1 Main layout

```text
+-----------------------------------------------------------------------+
| DOKU GLOBAL SHELL                                                     |
| Navigation | Command Bar | Business Context | Notifications | User   |
+-----------------------------------------------------------------------+
| BACKUP & RECOVERY CENTRE                                              |
+----------------------+------------------------------------------------+
|                      |                                                |
| CENTRE NAVIGATION    | MAIN WORKSPACE                                 |
|                      |                                                |
| Overview             | Current selected page                          |
| Backup Policies      |                                                |
| Backup Destinations  |                                                |
| Backup Jobs          |                                                |
| Recovery Points      |                                                |
| Restore Centre       |                                                |
| Recovery Readiness   |                                                |
| Disaster Recovery    |                                                |
| Verification         |                                                |
| Retention            |                                                |
| Activity & Audit     |                                                |
| Settings             |                                                |
|                      |                                                |
+----------------------+------------------------------------------------+
| SYSTEM STATUS | BACKUP SERVICE STATUS | STORAGE | LAST SYNC             |
+-----------------------------------------------------------------------+
````

## **4.2 Centre navigation**

| Navigation item    | Purpose                                       |
| ------------------ | --------------------------------------------- |
| Overview           | Overall backup and recovery status            |
| Backup Policies    | Configure what is backed up and when          |
| Destinations       | Manage backup storage locations               |
| Backup Jobs        | View running, completed and failed jobs       |
| Recovery Points    | Browse available recovery points              |
| Restore Centre     | Start and manage restoration workflows        |
| Recovery Readiness | Evaluate the ability to recover               |
| Disaster Recovery  | Manage major disruption and recovery plans    |
| Verification       | Review backup integrity checks                |
| Retention          | Manage backup retention and rotation          |
| Activity & Audit   | Review backup and recovery activity           |
| Settings           | Configure Centre behaviour and administration |

Navigation items must be permission-aware.

A user may be allowed to view backup status without being allowed to configure destinations or initiate a restore.

# **5. Backup & Recovery Overview**

**Screen ID:** BRC-OV-001

The Overview screen is the primary landing page.

It should communicate the current protection status without requiring the user to inspect individual backup jobs.

## **5.1 Header**

Display:

- Backup & Recovery Centre.
- Current business or organisation context.
- Current branch or installation context.
- Last status refresh.
- Backup service availability.
- Primary action: Run Backup.
- Secondary action: Review Recovery Points.

The Run Backup action must be available only to users with the appropriate authority.

## **5.2 Protection summary**

The overview should contain the following information.

| Indicator              | Description                                   |
| ---------------------- | --------------------------------------------- |
| Protection status      | Overall state of configured backup protection |
| Last successful backup | Most recent successful backup                 |
| Last verified backup   | Most recent backup that passed verification   |
| Next scheduled backup  | Next planned backup execution                 |
| Active backup jobs     | Number of currently running jobs              |
| Backup destinations    | Available and configured destinations         |
| Storage utilisation    | Used and available storage                    |
| Recovery points        | Number of available recovery points           |
| Verification status    | Most recent verification result               |
| Recovery readiness     | Current readiness assessment                  |

Do not display an invented percentage for protection coverage.

Any coverage score must be calculated from explicit, documented criteria and accompanied by an explanation.

## **5.3 Protection status**

Suggested states:

| State              | Meaning                                                                             |
| ------------------ | ----------------------------------------------------------------------------------- |
| Protected          | Required backup policies are active and recent backups meet configured requirements |
| Attention required | One or more protection requirements need attention                                  |
| At risk            | Important backup requirements are not currently being met                           |
| Unprotected        | No effective backup protection is configured                                        |
| Checking           | The system is evaluating backup status                                              |
| Unknown            | The backup service cannot currently establish the status                            |

The status must be derived from backend evidence.

A green status must not imply that recovery has been successfully tested unless an appropriate restore test has been completed.

## **5.4 Backup health cards**

Display cards for:

1. Business Data.
2. Documents and Files.
3. System Configuration.
4. Backup Destinations.
5. Integrity Verification.
6. Recovery Readiness.

Each card should show:

- Current status.
- Last relevant operation.
- Outstanding issue.
- Recommended action.
- View Details action.

## **5.5 Recent activity**

Display the latest:

- Successful backups.
- Failed backups.
- Verification results.
- Destination changes.
- Retention operations.
- Restore operations.
- Recovery tests.

## **5.6 Attention panel**

Examples:

- No successful backup has been completed within the configured protection window.
- The external backup drive is unavailable.
- The latest backup failed integrity verification.
- A backup destination is running low on storage.
- An encryption credential requires attention.
- A restore test is overdue.
- The next scheduled backup cannot run during the configured maintenance window.

Each warning should explain the problem and provide a relevant action.

# **6. Backup Policies**

**Screen ID:** BRC-POL-001

Backup Policies determine what information Doku protects, how frequently backups run, where they are stored and how long recovery points are retained.

## **6.1 Policy list**

Display:

- Policy name.
- Policy type.
- Enabled or disabled state.
- Backup coverage.
- Schedule.
- Destination.
- Retention configuration.
- Last successful execution.
- Last verification.
- Policy owner.

Available actions:

- View.
- Edit.
- Duplicate.
- Enable.
- Disable.
- Run Now.
- View History.

Deleting a policy must not silently delete its existing backup files.

## **6.2 Policy types**

Suggested policy templates:

| Policy                       | Purpose                                              |
| ---------------------------- | ---------------------------------------------------- |
| Essential Business Backup    | Protect critical business records                    |
| Complete Installation Backup | Preserve supported installation state                |
| Documents & Files Backup     | Protect selected business documents                  |
| Configuration Backup         | Protect supported system and business configuration  |
| Custom Backup                | Allow an authorised administrator to define coverage |

These are templates, not promises that every deployment supports every backup type.

The available options must be generated from the capabilities of the installed backup service.

## **6.3 Create backup policy wizard**

**Screen ID:** BRC-POL-002

The creation workflow should use a guided wizard.

### **Step 1 — Policy identity**

Fields:

- Policy name.
- Description.
- Policy owner.
- Business or branch scope.
- Policy template.

### **Step 2 — Backup coverage**

Allow the administrator to select supported data categories.

Possible categories:

- Business database.
- Products and inventory.
- Sales and transactions.
- Financial records.
- Customers and suppliers.
- Employees and organisational records.
- Printing jobs and associated business records.
- Business documents.
- Selected files and attachments.
- Business configuration.
- Supported component data.
- Application configuration.

The interface must show unavailable or unsupported categories clearly.

### **Step 3 — Backup method**

Where supported by the backend architecture, expose:

- Full backup.
- Incremental backup.
- Differential backup.

Explain these methods in simple language.

| Method       | Explanation                                         |
| ------------ | --------------------------------------------------- |
| Full         | Creates a complete backup of the selected scope     |
| Incremental  | Captures changes since the previous relevant backup |
| Differential | Captures changes since the last full backup         |

The UI must not expose a backup method unless the underlying implementation supports it.

It must also explain any dependencies between backup files.

For example, an incremental recovery chain may depend on an earlier full backup and subsequent incremental backups.

### **Step 4 — Schedule**

Possible scheduling options:

- Manual.
- Daily.
- Weekly.
- Monthly.
- Custom schedule.
- Event-triggered, where supported.

Schedule fields:

- Frequency.
- Preferred start time.
- Time zone.
- Days of the week.
- Permitted execution window.
- Retry policy.
- Behaviour when the device is unavailable.

The interface should explain that a scheduled backup cannot run if the required device, destination or backup service is unavailable.

### **Step 5 — Destination**

Select one or more supported backup destinations.

The destination must already be configured or created through the destination workflow.

### **Step 6 — Retention**

Configure:

- Number of recovery points.
- Retention duration.
- Rotation policy.
- Minimum protected recovery points.
- Storage limits.
- Archive rules, where supported.

Retention settings must be validated against the available storage and recovery requirements.

### **Step 7 — Security**

Display:

- Encryption status.
- Encryption method as determined by the backend.
- Key-management arrangement.
- Credential requirements.
- Recovery access arrangements.

Do not display encryption as enabled merely because the destination uses a password.

### **Step 8 — Review**

Show a complete policy summary:

- Coverage.
- Backup method.
- Schedule.
- Destination.
- Retention.
- Encryption.
- Estimated storage requirements, where reliable.

Require confirmation before saving.

## **6.4 Policy recommendations**

Doku Intelligence may recommend:

- More frequent backups.
- Additional backup destinations.
- Improved retention.
- Verification schedules.
- A separate recovery location.
- A recovery test.

Recommendations must explain their reasons.

Doku must not silently modify backup policies.

# **7. Backup Destinations**

**Screen ID:** BRC-DST-001

The Destinations screen manages the locations where backups are stored.

## **7.1 Supported destination categories**

Depending on deployment and implementation support:

1. Local application storage.
2. External USB storage.
3. External hard drives.
4. Network-attached storage.
5. Supported network file shares.
6. Supported cloud storage providers.
7. Dedicated backup servers.

A destination type must only appear as available when the installed deployment supports it.

## **7.2 Destination list**

Display:

- Destination name.
- Destination type.
- Location or provider.
- Connection status.
- Available storage.
- Used storage.
- Encryption status.
- Last successful backup.
- Last accessibility check.
- Assigned policies.

## **7.3 Add destination**

**Screen ID:** BRC-DST-002

The add-destination wizard should include:

### **Step 1 — Select destination type**

Display available destination types.

### **Step 2 — Configure location**

Depending on destination type:

- Select a connected drive.
- Select an approved folder.
- Enter a supported network location.
- Select a configured cloud provider.
- Select a backup server.

### **Step 3 — Connection and authentication**

Where required:

- Configure credentials.
- Validate access.
- Confirm destination ownership.
- Check available storage.
- Confirm write permissions.

Credentials must be stored through approved secure credential-management services.

They must not be stored in plaintext in UI configuration files.

### **Step 4 — Security configuration**

Display encryption and key-management options supported by the backend.

### **Step 5 — Destination test**

Run a controlled write/read test where supported.

Display:

- Connection result.
- Write test.
- Read test.
- Available storage.
- Access permissions.
- Verification result.

### **Step 6 — Confirmation**

Save the destination only after validation succeeds or an authorised administrator explicitly accepts a documented limitation.

## **7.4 Destination status**

Suggested states:

- Available.
- Connected.
- Disconnected.
- Read-only.
- Authentication required.
- Storage low.
- Full.
- Unavailable.
- Verification failed.
- Configuration error.

## **7.5 Multiple destinations**

A policy may support multiple destinations where the backend permits it.

The UI should distinguish:

- Primary destination.
- Secondary destination.
- Off-site destination.
- Archive destination.

The system must not report that a backup is safely stored in multiple locations unless the relevant copies have actually been completed and verified.

## **7.6 External drive handling**

When an external backup drive is connected:

- Identify the device.
- Validate that it matches the configured destination.
- Check available storage.
- Confirm the destination is writable.
- Prevent accidental use of an unrelated drive.
- Display any required preparation steps.

Doku must not automatically format an external drive.

Formatting requires a separate explicit workflow, a clear warning and appropriate authority.

# **8. Backup Jobs**

**Screen ID:** BRC-JOB-001

The Backup Jobs screen provides operational visibility into backup execution.

## **8.1 Job list**

Display:

- Job ID.
- Policy.
- Backup type.
- Start time.
- Completion time.
- Duration.
- Destination.
- Data scope.
- Result.
- Verification state.

## **8.2 Job states**

| State                   | Meaning                                 |
| ----------------------- | --------------------------------------- |
| Scheduled               | Waiting for its scheduled execution     |
| Queued                  | Waiting for processing resources        |
| Preparing               | Preparing the backup                    |
| Running                 | Backup operation in progress            |
| Verifying               | Integrity checks are running            |
| Completed               | Backup operation completed              |
| Completed with warnings | Backup completed with known limitations |
| Failed                  | Backup operation failed                 |
| Cancelled               | Operation cancelled                     |
| Interrupted             | Operation stopped unexpectedly          |
| Awaiting destination    | Required destination unavailable        |
| Awaiting approval       | Required approval not yet granted       |

## **8.3 Job details**

**Screen ID:** BRC-JOB-002

Display:

- Job summary.
- Policy information.
- Backup scope.
- Destination.
- Execution timeline.
- Processing stages.
- Data volume, where available.
- Warnings.
- Errors.
- Verification results.
- Recovery dependencies.
- Related audit events.

Sensitive technical details should be restricted to authorised administrators.

## **8.4 Job actions**

Depending on permissions and state:

- View details.
- Cancel.
- Retry.
- Run verification.
- Open destination.
- View associated recovery point.

A running backup must not be forcibly terminated through an unsafe UI action.

Cancellation must use the backend's supported cancellation mechanism.

## **8.5 Backup progress**

Display:

- Current stage.
- Progress where measurable.
- Estimated remaining time only when reliable.
- Current destination.
- Current operation.
- Warnings.

Do not invent percentage completion for operations that cannot provide meaningful progress information.

## **8.6 Failure details**

When a job fails, show:

1. What happened.
2. Which stage failed.
3. Whether any backup data was produced.
4. Whether that data is usable.
5. What remains protected.
6. What the user should do next.

Do not label a partially completed backup as a successful recovery point.

# **9. Recovery Points**

**Screen ID:** BRC-RP-001

Recovery Points are the available states from which Doku can attempt a supported restoration.

## **9.1 Recovery point list**

Display:

- Recovery point identifier.
- Backup policy.
- Creation date and time.
- Backup type.
- Coverage.
- Destination.
- Verification status.
- Encryption status.
- Recovery dependencies.
- Availability.

## **9.2 Recovery point status**

| Status               | Meaning                                    |
| -------------------- | ------------------------------------------ |
| Verified             | Integrity verification passed              |
| Verification pending | Verification has not completed             |
| Verification failed  | Integrity verification failed              |
| Incomplete           | Backup did not complete fully              |
| Unavailable          | Backup cannot currently be accessed        |
| Dependency missing   | Required backup-chain data is missing      |
| Expired              | Recovery point is outside retention policy |
| Recovery tested      | A supported restoration test succeeded     |
| Recovery test failed | A restoration test failed                  |

A recovery point may be verified without having been successfully restored in a test.

These are different states and must be displayed separately.

## **9.3 Recovery point details**

Display:

- Creation time.
- Policy.
- Backup method.
- Data coverage.
- Source installation.
- Destination.
- Encryption information.
- Integrity verification.
- Required dependencies.
- Retention expiry.
- Previous and subsequent recovery points.
- Related backup jobs.

## **9.4 Recovery timeline**

Provide a timeline showing available recovery points.

Allow filtering by:

- Date.
- Policy.
- Business data category.
- Destination.
- Verification status.
- Recovery test status.

The user should be able to identify the most appropriate recovery point without needing to understand the internal backup file structure.

# **10. Backup Verification**

**Screen ID:** BRC-VER-001

Verification determines whether backup data meets defined integrity and accessibility checks.

## **10.1 Verification overview**

Display:

- Last verification.
- Verification status.
- Recovery points checked.
- Failed checks.
- Pending checks.
- Verification schedule.
- Next scheduled verification.

## **10.2 Verification types**

Where supported:

| Verification             | Purpose                                                           |
| ------------------------ | ----------------------------------------------------------------- |
| Manifest verification    | Check backup metadata and manifest consistency                    |
| Checksum verification    | Check data integrity against recorded checksums                   |
| Archive verification     | Confirm supported archive structures can be read                  |
| Dependency verification  | Confirm required backup-chain dependencies exist                  |
| Destination verification | Confirm backup data remains accessible                            |
| Restore test             | Test restoration through an isolated or approved recovery process |

Not every verification method proves that a complete installation can be restored.

The UI must explain what each test establishes and what it does not establish.

## **10.3 Verification details**

Display:

- Verification ID.
- Recovery point.
- Verification type.
- Start and completion times.
- Result.
- Failed checks.
- Warnings.
- Recommended action.

## **10.4 Verification failure**

If verification fails:

- Flag the affected recovery point.
- Explain the failed check.
- Prevent the UI from presenting it as verified.
- Identify other available recovery points.
- Recommend a new backup where appropriate.
- Notify authorised administrators.

A failed verification must not automatically delete the backup.

# **11. Restore Centre**

**Screen ID:** BRC-RST-001

The Restore Centre manages supported restoration workflows.

It is one of the most sensitive areas of Doku.

Restoration can replace existing information, overwrite business records or affect the availability of the installation.

The interface must therefore prioritise review, impact assessment and explicit authority.

## **11.1 Restore overview**

Display:

- Available recovery points.
- Last successful restore.
- Active restoration jobs.
- Restore test results.
- Current installation status.
- Outstanding recovery warnings.

Primary action:

**Start Restore**

The action must be permission-controlled.

## **11.2 Restore workflow**

**Screen ID:** BRC-RST-002

The restore wizard should have the following stages.

### **Stage 1 — Select restoration source**

Choose:

- Recovery point.
- Backup destination.
- Source installation, if applicable.

Display verification and recovery-test status.

### **Stage 2 — Select restoration scope**

Where supported:

- Full installation restoration.
- Business data restoration.
- Selected data categories.
- Documents and files.
- Supported configuration restoration.

The interface must clearly state which restoration scopes are supported by the current backup implementation.

### **Stage 3 — Restoration target**

Determine whether restoration is intended for:

- The current installation.
- A replacement installation.
- A supported recovery environment.
- An isolated test environment.

Display compatibility information.

### **Stage 4 — Impact assessment**

Before proceeding, show:

- Data that may be replaced.
- Data that may be overwritten.
- Data that may be lost.
- Data created after the selected recovery point.
- Potential effects on current business operations.
- Required downtime.
- Required services or dependencies.
- Any limitations or warnings.

The interface must clearly distinguish data that will be restored from data that will be affected or excluded.

### **Stage 5 — Pre-restore protection**

Where supported, require a fresh safety backup or snapshot of the current state before restoration.

If this is not possible, explain why.

Require additional authority where the restoration may replace current business records.

### **Stage 6 — Approval**

The system must evaluate:

- User identity.
- Restore permissions.
- Business scope.
- Approval requirements.
- Separation-of-duties rules.

High-impact restoration may require approval from another authorised person.

The requester must not approve their own restoration when policy requires independent approval.

### **Stage 7 — Final confirmation**

Show a clear warning:

**This restoration may replace existing Doku data and affect current business operations.**

Require an explicit confirmation action.

For high-impact restores, require the user to acknowledge the target installation and restoration scope.

### **Stage 8 — Execution**

Display:

- Current restoration stage.
- Progress where available.
- Services affected.
- Warnings.
- Execution status.

Do not allow ordinary navigation or application closure to silently interrupt a critical restoration process.

### **Stage 9 — Post-restore verification**

After restoration, verify supported areas:

- Database accessibility.
- Business data integrity.
- Required files and documents.
- Configuration consistency.
- Application startup.
- Required service availability.
- User access.
- Relevant integration status.

### **Stage 10 — Completion report**

Display:

- Restore result.
- Source recovery point.
- Restored scope.
- Verification results.
- Warnings.
- Outstanding issues.
- Audit reference.

A restore must not be reported as fully successful merely because the restoration process exited without an error.

# **12. Restore Safety and Recovery Controls**

**Screen ID:** BRC-RST-003

This screen provides the controls and information necessary to reduce restoration mistakes.

## **12.1 Safety checks**

Before restoration, the backend should evaluate:

- Recovery point integrity.
- Backup dependencies.
- Destination availability.
- Installation compatibility.
- Required application versions.
- Database schema compatibility.
- Encryption key availability.
- Available storage.
- Current installation health.
- Required maintenance state.

## **12.2 Restore warnings**

Examples:

- The selected recovery point is older than the latest available backup.
- Transactions recorded after this recovery point may not be included.
- The destination installation has a different application version.
- The backup contains configuration that differs from the current installation.
- A required encryption key is unavailable.
- The selected recovery point has not passed a restore test.
- The current installation cannot be safely backed up before restoration.

Warnings must be specific to the operation.

## **12.3 Recovery point comparison**

Allow users to compare two recovery points.

Display:

- Creation time.
- Coverage.
- Verification state.
- Restore-test state.
- Data categories.
- Differences in supported metadata.
- Relevant limitations.

The comparison should help users choose an appropriate recovery point.

## **12.4 Emergency restoration**

Provide a guided emergency workflow for authorised administrators.

Possible scenarios:

- Database corruption.
- Device failure.
- Accidental deletion.
- Failed software update.
- Ransomware or malware incident.
- Storage failure.
- Complete installation replacement.

The emergency workflow must not bypass identity verification, authority checks or required audit recording.

Where the normal installation cannot start, recovery must be performed through a supported recovery environment.

# **13. Recovery Readiness**

**Screen ID:** BRC-RDY-001

Recovery Readiness evaluates whether a business has the necessary resources and verified procedures to recover from disruption.

## **13.1 Readiness dashboard**

Display:

- Current backup policy coverage.
- Recent successful backups.
- Recent verification results.
- Available recovery destinations.
- Encryption and key availability.
- Recovery test history.
- Recovery plan status.
- Outstanding recovery risks.

## **13.2 Recovery Point Objective**

**Recovery Point Objective (RPO)** describes the maximum acceptable amount of data loss measured in time.

Example:

If the configured RPO is 24 hours, the business aims to have a recoverable point no older than 24 hours.

Display:

- Configured RPO.
- Latest successful backup age.
- Current RPO status.
- Last known breach.
- Recommended action.

Do not report an RPO target as achieved unless the available recovery data supports that conclusion.

## **13.3 Recovery Time Objective**

**Recovery Time Objective (RTO)** describes the target time within which a service or business function should be restored.

Display:

- Configured RTO.
- Relevant service or business function.
- Estimated recovery duration, if supported by evidence.
- Last tested recovery duration.
- Recovery limitations.

Do not present an untested estimate as a guaranteed recovery time.

## **13.4 Recovery readiness assessment**

Suggested states:

| State           | Description                                           |
| --------------- | ----------------------------------------------------- |
| Ready           | Required backup and recovery conditions are satisfied |
| Mostly ready    | Minor gaps remain                                     |
| Needs attention | Important recovery requirements are incomplete        |
| Not ready       | Critical recovery requirements are missing            |
| Unknown         | Insufficient evidence to assess readiness             |

Every readiness state must include its supporting evidence.

## **13.5 Recovery test history**

Display:

- Test date.
- Recovery point used.
- Test environment.
- Test scope.
- Duration.
- Result.
- Issues identified.
- Follow-up actions.

A recovery test should use an isolated or otherwise approved environment wherever practical.

It must not overwrite production business data.

# **14. Disaster Recovery**

**Screen ID:** BRC-DR-001

The Disaster Recovery section supports major incidents that threaten the availability of the business or its Doku installation.

## **14.1 Disaster recovery overview**

Display:

- Current recovery plan.
- Plan status.
- Last review.
- Last exercise or test.
- Critical systems.
- Recovery priorities.
- Outstanding risks.

## **14.2 Incident scenarios**

Provide configurable scenarios:

1. Primary computer failure.
2. Storage device failure.
3. Database corruption.
4. Accidental data deletion.
5. Malware or ransomware incident.
6. Power-related hardware failure.
7. Local network failure.
8. Loss of the business premises.
9. Loss of a remote backup destination.
10. Complete installation failure.

The scenarios are planning categories, not claims that Doku can automatically recover every incident.

## **14.3 Recovery plan**

Each plan should contain:

- Incident type.
- Recovery priority.
- Affected systems.
- Responsible personnel.
- Required resources.
- Recovery point requirements.
- Recovery location.
- Recovery procedure.
- Communication instructions.
- Verification steps.
- Escalation contacts.

## **14.4 Recovery priorities**

Allow authorised administrators to define priorities such as:

| Priority | Example                                                      |
| -------- | ------------------------------------------------------------ |
| Critical | Restore essential business records and transaction access    |
| High     | Restore POS and inventory operations                         |
| Medium   | Restore document production and reporting                    |
| Normal   | Restore non-essential configuration and historical resources |

Actual priorities must be configured by the business.

## **14.5 Disaster recovery checklist**

The UI should provide a guided checklist:

- Confirm incident.
- Identify affected installation or business location.
- Determine whether the environment is safe to restore.
- Protect remaining accessible data.
- Identify available recovery points.
- Confirm encryption key availability.
- Select recovery location.
- Assign recovery responsibility.
- Obtain required approvals.
- Execute recovery.
- Verify restored services.
- Record the incident outcome.

## **14.6 Disaster recovery plan testing**

Allow authorised users to schedule and record:

- Tabletop exercises.
- Backup availability checks.
- Recovery-point verification.
- Isolated restore tests.
- Full recovery exercises where supported.

The interface must distinguish a discussion-based exercise from an actual technical recovery test.

# **15. Retention and Backup Rotation**

**Screen ID:** BRC-RET-001

The Retention screen manages how long backup recovery points are preserved.

## **15.1 Retention overview**

Display:

- Active retention policies.
- Recovery points approaching expiry.
- Expired recovery points.
- Storage utilisation.
- Estimated storage requirements.
- Retention warnings.

## **15.2 Retention settings**

Possible settings:

- Retain a fixed number of recovery points.
- Retain backups for a defined duration.
- Daily recovery-point retention.
- Weekly recovery-point retention.
- Monthly recovery-point retention.
- Long-term archive retention, where supported.

The available settings must reflect the backend implementation.

## **15.3 Rotation policy**

Display:

- Rotation schedule.
- Eligible recovery points.
- Retention exceptions.
- Storage requirements.
- Upcoming expiry operations.

## **15.4 Deletion safeguards**

Before removing recovery points:

- Check whether another recovery point depends on them.
- Check whether retention rules protect them.
- Check whether a legal or business hold applies.
- Check whether they are the only verified recovery option.
- Display the impact.

The system must not delete required incremental or differential backup dependencies.

Destructive retention operations must be logged.

## **15.5 Retention exceptions**

Allow authorised administrators to protect specific recovery points from normal expiry where policy permits.

Examples:

- End-of-financial-year backup.
- Important business milestone.
- Pre-migration backup.
- Pre-update backup.
- Recovery point associated with an incident.

# **16. Storage and Capacity Management**

**Screen ID:** BRC-STO-001

This screen helps administrators understand backup storage requirements.

## **16.1 Storage overview**

Display:

- Total configured capacity.
- Used capacity.
- Available capacity.
- Backup storage consumption.
- Estimated growth.
- Destination health.
- Low-storage warnings.

## **16.2 Storage breakdown**

Where measurable, show storage consumption by:

- Backup policy.
- Recovery point.
- Data category.
- Destination.
- Retention group.

## **16.3 Capacity warnings**

Examples:

- Destination storage is running low.
- A scheduled backup may exceed available capacity.
- Retention policy may require more storage.
- An external destination is approaching its configured limit.

Recommendations may include:

- Adding another destination.
- Increasing storage capacity.
- Reviewing retention settings.
- Reducing unnecessary backup scope where appropriate.
- Investigating unexpected data growth.

Doku must not silently reduce backup coverage to solve a storage problem.

# **17. Encryption and Recovery Key Management**

**Screen ID:** BRC-KEY-001

Encryption and recovery key management are security-sensitive functions.

The interface should integrate with Doku's approved key-management architecture.

## **17.1 Security overview**

Display:

- Encryption status.
- Protected destinations.
- Key-management status.
- Credential status.
- Key rotation status.
- Recovery access readiness.

## **17.2 Recovery access**

Authorised administrators should be able to review:

- Which recovery credentials are required.
- Where recovery access is managed.
- Who has authorised access.
- Whether recovery access has been tested.
- Whether any credential is unavailable or expired.

## **17.3 Key protection**

The UI must never:

- Display secret keys in ordinary screens.
- Store keys in plaintext UI settings.
- Send recovery keys to Doku Prime.
- Automatically email encryption keys.
- Allow unauthorised staff to retrieve recovery credentials.

## **17.4 Recovery key procedures**

Where supported, provide a guided procedure for:

- Establishing recovery access.
- Confirming authorised custodians.
- Verifying recovery credentials.
- Updating key-management arrangements.
- Recording key rotation.
- Testing recovery access.

The business must understand that losing the required encryption keys may make encrypted backups unrecoverable.

# **18. Backup Notifications**

**Screen ID:** BRC-NOT-001

Backup and recovery notifications integrate with the Notification, Activity Centre and Task Inbox.

## **18.1 Notification events**

Examples:

- Backup started.
- Backup completed.
- Backup failed.
- Backup completed with warnings.
- Verification completed.
- Verification failed.
- Destination unavailable.
- Storage low.
- Recovery point approaching expiry.
- Recovery test overdue.
- Restore awaiting approval.
- Restore completed.
- Restore failed.
- Encryption credential requires attention.

## **18.2 Notification severity**

| Severity      | Example                               |
| ------------- | ------------------------------------- |
| Informational | Backup completed                      |
| Attention     | Verification pending                  |
| Warning       | Destination storage low               |
| High          | Scheduled backup failed               |
| Critical      | No usable recovery point is available |

## **18.3 Notification routing**

Allow authorised administrators to configure:

- Notification recipients.
- In-application notifications.
- Supported email notifications.
- Escalation rules.
- Repeated failure alerts.

The UI must respect the user's notification preferences and organisational notification policies.

# **19. Backup and Recovery Activity & Audit**

**Screen ID:** BRC-AUD-001

This screen provides an accountable history of backup and recovery operations.

## **19.1 Recorded events**

Record relevant events such as:

- Backup policy created.
- Backup policy modified.
- Backup policy disabled.
- Destination added.
- Destination removed.
- Destination credentials changed.
- Backup started.
- Backup completed.
- Backup failed.
- Verification performed.
- Recovery point created.
- Recovery point expired.
- Recovery point protected.
- Restore requested.
- Restore approved.
- Restore rejected.
- Restore started.
- Restore completed.
- Restore failed.
- Recovery test performed.
- Recovery plan modified.

## **19.2 Audit record fields**

Each event should include:

- Event ID.
- Date and time.
- User or service identity.
- Organisation and branch context.
- Operation.
- Target resource.
- Result.
- Approval reference, if applicable.
- Relevant reason or description.

Sensitive credentials and encryption material must never appear in audit records.

## **19.3 Audit filters**

Allow filtering by:

- Date range.
- User.
- Operation.
- Destination.
- Policy.
- Recovery point.
- Result.
- Severity.

## **19.4 Audit export**

Where authorised, allow export of relevant audit information through the Data Import, Export & Migration Centre or approved reporting services.

# **20. Backup Administration and Permissions**

**Screen ID:** BRC-ADM-001

Backup operations require carefully separated permissions.

## **20.1 Permission categories**

| Permission             | Capability                                |
| ---------------------- | ----------------------------------------- |
| View Backup Status     | View protection status                    |
| View Backup History    | Inspect backup jobs                       |
| View Recovery Points   | Inspect available recovery points         |
| Manage Backup Policies | Create and modify policies                |
| Manage Destinations    | Configure backup destinations             |
| Run Backup             | Initiate a backup                         |
| Cancel Backup          | Cancel supported running jobs             |
| Verify Backup          | Initiate or manage verification           |
| Manage Retention       | Change retention settings                 |
| Request Restore        | Submit a restoration request              |
| Approve Restore        | Approve restoration when required         |
| Execute Restore        | Execute an authorised restoration         |
| Manage Recovery Plans  | Configure disaster recovery plans         |
| Manage Recovery Access | Manage authorised recovery procedures     |
| View Audit History     | Inspect backup and recovery audit records |

## **20.2 Role examples**

### **Business Owner**

May:

- View protection status.
- Review backup history.
- Approve high-impact restoration.
- Review recovery readiness.
- Authorise backup policy changes.

### **IT Administrator**

May:

- Configure destinations.
- Manage backup policies.
- Run backups.
- Verify recovery points.
- Manage supported recovery procedures.

### **Branch Manager**

May:

- View branch-level backup status.
- Review relevant backup history.
- Request authorised recovery actions.

### **Employee**

May have limited visibility or no access, depending on organisational policy.

## **20.3 Separation of duties**

The Authority Service must determine whether an operation requires independent approval.

For example, a restore that replaces the current production database may require:

1. A request from an authorised administrator.
2. Review of the restoration impact.
3. Approval by a separate authorised person.
4. Execution by an authorised recovery operator.

The UI must display approval requirements before the user submits the operation.

# **21. Doku Intelligence Integration**

**Screen ID:** BRC-AI-001

Doku Intelligence may assist users in understanding backup status and recovery options.

## **21.1 Supported assistance**

Examples:

- Explain why a backup failed.
- Explain the difference between a verified backup and a tested restore.
- Identify overdue backup policies.
- Summarise storage risks.
- Explain the consequences of a proposed restore.
- Compare available recovery points.
- Recommend a recovery test.
- Help prepare a disaster recovery checklist.
- Explain recovery terminology.

## **21.2 Recommendation examples**

"Doku has identified that your most recent successful backup is older than your configured protection target."

"Your external backup destination has not been available for the last two scheduled backup attempts."

"The selected recovery point has passed integrity verification, but it has not been tested through a restoration."

## **21.3 AI authority boundaries**

Doku Intelligence may:

- Explain.
- Analyse.
- Recommend.
- Prepare an operation for review.

It must not independently:

- Delete recovery points.
- Disable backup policies.
- Change encryption settings.
- Retrieve secret recovery keys.
- Approve its own restoration requests.
- Restore production business data.
- Modify retention policies without authority.

All consequential actions must use the established Doku Authority and approval architecture.

# **22. Offline and Local-First Behaviour**

Doku must continue to support appropriate backup operations without internet connectivity.

## **22.1 Offline capabilities**

Depending on the local installation:

- View locally available backup history.
- Run local backups.
- Back up to connected external storage.
- Verify locally accessible backups.
- Review local recovery points.
- Access locally stored recovery instructions.

## **22.2 Offline limitations**

The UI must clearly identify operations requiring:

- Network-attached storage.
- Remote backup servers.
- Cloud storage.
- Remote authentication.
- Online key-management services.
- External recovery infrastructure.

## **22.3 Synchronisation**

Backup records and status information may be synchronised through approved Doku services where supported.

The synchronisation process must not upload private business backup contents to Doku Prime.

Doku Prime may receive only approved technical and operational telemetry.

Private customer business data and backup contents remain under the business's configured data-control arrangements.

# **23. Integration with System Updates & Maintenance Centre**

The two Centres must work together.

## **23.1 Before system updates**

Where required by update policy:

- Check the latest backup status.
- Identify a suitable recovery point.
- Verify the backup where supported.
- Create a pre-update backup.
- Record the recovery point associated with the update.

## **23.2 Before major maintenance**

The Maintenance Centre may request a backup readiness check.

The Backup & Recovery Centre must return an evidence-based result.

## **23.3 After failed updates**

The Maintenance Centre manages supported software rollback.

The Backup & Recovery Centre manages restoration of business or installation state where required.

The two systems must coordinate without confusing update rollback with full restoration.

## **23.4 Shared maintenance window**

Backup, verification, restore and update operations must use coordinated maintenance scheduling.

The UI should warn about conflicting operations.

For example, a restoration should not begin while another operation is modifying the same database.

# **24. UI Component Catalogue**

The following reusable components should be developed or reused through the Doku UI Component Library.

| Component                 | Purpose                                 |
| ------------------------- | --------------------------------------- |
| Backup Status Card        | Show backup protection status           |
| Recovery Point Card       | Summarise a recovery point              |
| Backup Job Row            | Display job execution information       |
| Backup Timeline           | Show backup and verification history    |
| Destination Card          | Display destination health and capacity |
| Storage Usage Indicator   | Show storage consumption                |
| Policy Summary Card       | Summarise backup policy configuration   |
| Recovery Readiness Panel  | Display readiness evidence              |
| Verification Result Panel | Display verification findings           |
| Restore Impact Panel      | Explain restoration consequences        |
| Restore Approval Panel    | Display required approvals              |
| Recovery Checklist        | Guide recovery activities               |
| Backup Warning Panel      | Explain protection problems             |
| Audit Activity Row        | Display audit events                    |
| Retention Timeline        | Display recovery-point retention        |
| Encryption Status Panel   | Display key and encryption readiness    |

All components must follow the established Doku design system.

They should support the Workspace Manager's docking, floating, resizing and multi-monitor capabilities where appropriate.

# **25. KivyMD Desktop Implementation Guidance**

## **25.1 UI responsibility**

KivyMD is responsible for:

- Screen composition.
- Navigation.
- Forms and validation feedback.
- Progress presentation.
- Confirmation workflows.
- Status indicators.
- Tables and lists.
- Restore previews.
- User interaction.

It must not implement the underlying backup engine.

## **25.2 Backend responsibility**

The Django backend and associated backup services are responsible for:

- Policy validation.
- Backup scheduling.
- Backup execution.
- Storage access.
- Encryption.
- Manifest generation.
- Integrity verification.
- Recovery-point management.
- Restoration.
- Retention.
- Approval enforcement.
- Audit recording.

## **25.3 Suggested UI module structure**

```
doku_desktop/
└── centres/
    └── backup_recovery/
        ├── __init__.py
        ├── centre.py
        ├── navigation.py
        ├── screens/
        │   ├── overview.py
        │   ├── policies.py
        │   ├── policy_editor.py
        │   ├── destinations.py
        │   ├── destination_editor.py
        │   ├── backup_jobs.py
        │   ├── recovery_points.py
        │   ├── restore_centre.py
        │   ├── restore_wizard.py
        │   ├── verification.py
        │   ├── recovery_readiness.py
        │   ├── disaster_recovery.py
        │   ├── retention.py
        │   ├── storage.py
        │   ├── audit.py
        │   └── settings.py
        ├── components/
        │   ├── backup_status_card.py
        │   ├── recovery_point_card.py
        │   ├── backup_job_row.py
        │   ├── destination_card.py
        │   ├── restore_impact_panel.py
        │   ├── recovery_checklist.py
        │   └── verification_panel.py
        ├── services/
        │   ├── backup_api.py
        │   ├── recovery_api.py
        │   ├── destination_api.py
        │   ├── verification_api.py
        │   └── audit_api.py
        ├── viewmodels/
        │   ├── overview_viewmodel.py
        │   ├── policy_viewmodel.py
        │   ├── backup_job_viewmodel.py
        │   └── restore_viewmodel.py
        └── state/
            └── centre_state.py
```

This is a proposed UI organisation and must align with the established Doku project structure.

## **25.4 API integration**

The UI should consume versioned Django REST API endpoints.

Illustrative endpoint groups:

```
/api/v1/backup/overview/
/api/v1/backup/policies/
/api/v1/backup/policies/{policy_id}/
/api/v1/backup/destinations/
/api/v1/backup/destinations/{destination_id}/
/api/v1/backup/jobs/
/api/v1/backup/jobs/{job_id}/
/api/v1/backup/jobs/{job_id}/cancel/
/api/v1/backup/recovery-points/
/api/v1/backup/recovery-points/{recovery_point_id}/
/api/v1/backup/verification/
/api/v1/backup/verification/{verification_id}/
/api/v1/backup/restore-requests/
/api/v1/backup/restore-requests/{request_id}/
/api/v1/backup/restore-requests/{request_id}/approve/
/api/v1/backup/restore-requests/{request_id}/execute/
/api/v1/backup/recovery-readiness/
/api/v1/backup/disaster-recovery-plans/
/api/v1/backup/retention/
/api/v1/backup/audit/
```

These are proposed endpoint names, not a replacement for the authoritative API specification.

Long-running operations must use persistent backend job records.

The UI should retrieve job status through supported polling, event or notification mechanisms.

## **25.5 Error handling**

The UI must handle:

- API unavailable.
- Backup service unavailable.
- Destination disconnected.
- Permission denied.
- Approval required.
- Invalid policy.
- Insufficient storage.
- Encryption key unavailable.
- Recovery point unavailable.
- Integrity verification failure.
- Restore compatibility failure.
- Interrupted operation.

Error messages should explain the situation without exposing credentials, secret keys or sensitive internal implementation details.

# **26. Suggested Backend Data Concepts**

The UI will require backend resources representing:

| Concept                     | Purpose                                      |
| --------------------------- | -------------------------------------------- |
| BackupPolicy                | Backup configuration                         |
| BackupScope                 | Data included in a policy                    |
| BackupSchedule              | Execution schedule                           |
| BackupDestination           | Backup storage location                      |
| BackupJob                   | Individual execution record                  |
| BackupArtifact              | Generated backup resource                    |
| RecoveryPoint               | Recoverable state                            |
| BackupManifest              | Backup contents and metadata                 |
| VerificationJob             | Integrity verification operation             |
| VerificationResult          | Verification findings                        |
| RestoreRequest              | Requested restoration                        |
| RestorePlan                 | Validated restoration plan                   |
| RestoreJob                  | Restoration execution                        |
| RestoreResult               | Restoration outcome                          |
| RetentionPolicy             | Recovery-point retention rules               |
| RecoveryPlan                | Disaster recovery procedure                  |
| RecoveryTest                | Recovery exercise or test                    |
| RecoveryReadinessAssessment | Readiness evaluation                         |
| BackupAuditEvent            | Auditable activity                           |
| EncryptionKeyReference      | Secure reference to key-management resources |

These are UI-facing conceptual resources. Their final structure must follow the database design and backend architecture.

# **27. Performance and Usability Requirements**

The Centre must remain responsive while large backup and restoration operations execute.

Requirements:

- Long-running jobs execute outside the UI thread.
- UI status updates do not block navigation.
- Large backup histories use pagination.
- Recovery-point lists support filtering.
- Storage calculations are performed by backend services.
- Progress updates are efficient.
- Interrupted UI sessions can recover job status.
- Critical operation state is persisted by the backend.
- The UI does not assume that closing a screen cancels a job.
- Users receive clear feedback when a destination becomes unavailable.

## **27.1 Accessibility**

Support:

- Keyboard navigation.
- Screen-reader-friendly labels where supported.
- Clear status descriptions.
- Colour-independent warning indicators.
- Adjustable text scaling.
- High-contrast themes.
- Understandable recovery terminology.
- Confirmation screens with explicit consequences.

## **27.2 Language**

The interface should use simple explanations for technical concepts.

For example:

Instead of displaying only:

"Incremental chain dependency failure."

Display:

"This backup depends on an earlier backup that is currently unavailable. Doku cannot confirm that this recovery point can be restored."

Technical details may be available through an expandable administrator view.

# **28. V1 Scope**

The Backup & Recovery Centre must be delivered in stages.

## **28.1 Essential V1 capabilities**

For the initial single-computer stationery and printing business deployment:

- Backup overview.
- Basic backup policy configuration.
- Local backup destination.
- Supported external-drive destination.
- Manual backup execution.
- Scheduled local backups where supported.
- Backup job history.
- Recovery-point listing.
- Basic backup integrity verification.
- Retention configuration.
- Guided restoration of supported backup types.
- Restore impact review.
- Permission-controlled restoration.
- Backup and restore audit events.
- Clear backup failure notifications.
- Local-first operation.

## **28.2 V1.1 or later**

Subject to implementation capacity:

- Multiple backup destinations.
- Network backup destinations.
- More advanced scheduling.
- Incremental or differential backup, if supported by the chosen engine.
- Automated verification scheduling.
- Recovery readiness dashboard.
- Isolated restoration tests.
- More advanced retention policies.
- Disaster recovery planning.
- Enhanced storage capacity forecasting.

## **28.3 Future capabilities**

- Managed cloud backup integrations.
- Multi-branch recovery coordination.
- Enterprise disaster recovery orchestration.
- Advanced recovery automation.
- Cross-site recovery workflows.
- Advanced immutable backup integrations.
- Automated recovery testing infrastructure.

These capabilities must not be represented as available V1 functionality before implementation.

# **29. V1 Acceptance Criteria**

The Backup & Recovery Centre is acceptable for V1 when:

1. An authorised user can view the backup overview.
2. The overview accurately reflects backend backup status.
3. An authorised user can create a supported backup policy.
4. The user can configure an available local destination.
5. The user can configure a supported external destination.
6. The system can execute a supported backup.
7. The user can inspect backup job history.
8. Failed jobs display useful explanations.
9. The system can display available recovery points.
10. Verification results are distinguishable from backup completion.
11. The system can perform supported integrity verification.
12. Retention policies are enforced by the backend.
13. The user can request an authorised restoration.
14. Restoration impact is shown before execution.
15. Required approvals are enforced.
16. Restoration outcomes are recorded.
17. Supported post-restore checks are performed.
18. Backup and recovery operations generate audit events.
19. The system can operate locally without internet connectivity where supported.
20. The UI does not claim that untested backups guarantee successful recovery.
21. The UI does not expose encryption keys or credentials.
22. Backup operations integrate with maintenance and update workflows.
23. Private business backup contents are not sent to Doku Prime.

# **30. Proposed Decision Register**

The following are proposals for formal review. They are not automatically approved architectural decisions.

| ID      | Proposed decision                                                                 | Rationale                                          |
| ------- | --------------------------------------------------------------------------------- | -------------------------------------------------- |
| BRC-001 | Establish Backup & Recovery Centre as the unified backup administration interface | Consistent business-facing management              |
| BRC-002 | Keep backup execution outside the KivyMD UI                                       | Reliability and separation of responsibilities     |
| BRC-003 | Use backend-managed persistent backup jobs                                        | Recovery after UI interruption                     |
| BRC-004 | Make backup coverage visible for every policy                                     | Avoid misleading protection claims                 |
| BRC-005 | Distinguish verified backups from restore-tested backups                          | More accurate recovery readiness                   |
| BRC-006 | Support local backup as an essential V1 capability                                | Local-first deployment                             |
| BRC-007 | Support external-drive backup where technically feasible                          | Affordable additional protection                   |
| BRC-008 | Require explicit approval for high-impact restores                                | Prevent accidental data replacement                |
| BRC-009 | Require restoration impact assessment                                             | Improve operational safety                         |
| BRC-010 | Preserve backup dependencies during retention operations                          | Prevent unusable recovery chains                   |
| BRC-011 | Integrate encryption with Doku key-management architecture                        | Protect backup contents                            |
| BRC-012 | Never transmit private backup contents to Doku Prime                              | Preserve business data ownership                   |
| BRC-013 | Integrate backup readiness checks with system updates                             | Improve update recovery                            |
| BRC-014 | Record backup and recovery operations through Trust Service                       | Accountability                                     |
| BRC-015 | Provide recovery readiness based on measurable evidence                           | Avoid misleading health indicators                 |
| BRC-016 | Support isolated recovery testing where feasible                                  | Validate actual restoration capability             |
| BRC-017 | Keep export archives distinct from installation backups                           | Prevent confusion between portability and recovery |
| BRC-018 | Make destination capabilities deployment-dependent                                | Avoid unsupported promises                         |
| BRC-019 | Require secure handling of recovery credentials                                   | Prevent unauthorised access                        |
| BRC-020 | Deliver advanced cloud and enterprise recovery features after V1                  | Keep the initial release achievable                |

# **31. Final Design Position**

The Doku Backup & Recovery Centre should make business protection visible, understandable and manageable.

Its most important responsibility is not simply to show that backups exist. It must help users establish whether their business information is actually recoverable.

The Centre therefore combines:

- Backup policy management.
- Destination management.
- Backup execution visibility.
- Integrity verification.
- Recovery-point management.
- Controlled restoration.
- Disaster recovery planning.
- Recovery readiness.
- Audit and accountability.

The initial release should prioritise reliable local backups, supported external storage, verification, clear recovery-point visibility and safe restoration.

Advanced cloud, multi-branch and enterprise recovery capabilities can follow as Doku's deployment architecture matures.

**End of document.**

```

**Next in the sequence:** Help & Knowledge Centre UI Specification. This will cover the user-facing knowledge base, contextual assistance, tutorials, learning resources and troubleshooting interface, building on the existing onboarding and help-system engineering specification.
```