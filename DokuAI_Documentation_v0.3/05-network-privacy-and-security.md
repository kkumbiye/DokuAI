# 5. Doku Network, Privacy and Security Architecture

## 5.1 Doku Network

Doku Network connects authorised Doku installations and devices
belonging to the same business.

### Doku Central

The central business management environment for: - Business identity. -
Organisation and branches. - Roles and permissions. - Settings. -
Consolidated reporting. - Synchronisation coordination. - AI
coordination where authorised.

Doku Central must not depend on the owner's personal computer as its
only point of failure.

### Doku Node

An authorised local Doku installation or branch environment supporting
local operations such as POS, printing, scanning, inventory, customer
orders, tasks, device management and offline work.

## 5.2 Device identity and registration

Each installation should have a secure Doku Device Identity, distinct
from a hostname or hardware serial number.

It may include: - Unique device ID. - Business and branch association. -
Device name and type. - Registration status. - Assigned department or
user context. - Local configuration.

Credentials must be revocable.

Device registration, joining a business and creating an employee account
are separate operations.

A new installation may create a new business or join an existing
business through an authorised invitation or registration process.
Invitation codes should be scoped and expire.

A business may have multiple users on one device, and one user may use
multiple devices.

## 5.3 Offline-first operation and synchronisation

Potential local-first operations: - POS. - Printing and scanning. -
Local inventory operations. - Customer orders and locally available
customer records. - Cashbook entries. - Document creation. - File
management. - Local reports and logs.

Cloud AI and cross-branch synchronisation may be unavailable during an
outage.

The Sync Engine should support: - Unique transaction IDs. - Safe
retry. - Duplicate prevention. - Conflict detection. - Retention until
successful synchronisation. - Record-specific conflict rules.

Example: two branches sell the last unit while offline. Doku must
identify and reconcile the discrepancy rather than silently overwrite
one branch's record.

## 5.4 Hosting and data planes

Three conceptual planes are distinguished:

1.  **Doku Control Plane:** installation management, deployments,
    updates, service health, licensing and approved technical telemetry.
2.  **Doku Business Data Plane:** private business records hosted
    locally, in Doku Cloud or in a hybrid arrangement.
3.  **AI Processing Plane:** processes content specifically approved for
    AI inference. Processing content does not grant Doku Prime general
    permission to inspect it.

Doku Prime should not act as a general-purpose intermediary that
inspects raw customer prompts or business records.

## 5.5 Doku Prime privacy boundary

Doku Prime must never receive private customer business data as part of
routine ecosystem management.

### Permitted technical and operational telemetry, subject to filtering

-   Installation ID.
-   Software version.
-   Connection and service status.
-   Device health.
-   Synchronisation status.
-   Sanitised errors.
-   Update status.
-   AI service health.
-   Licensing status.

### Prohibited private business information

-   Financial records.
-   Customer details.
-   Employee records.
-   Business documents.
-   Inventory records.
-   Private communications.
-   Creative projects.
-   Authentication secrets.

Business intelligence, such as declining sales, remains within the
business data environment by default.

Industry benchmarking should require explicit opt-in, aggregation and
safeguards against identifying a business.

## 5.6 Privacy Gateway

The Privacy Gateway should use an allowlist model: 1. Classify outgoing
information. 2. Validate against approved schemas. 3. Remove prohibited
fields. 4. Reject unapproved payloads. 5. Record approved transfers and
rejections.

Prime should have no general-purpose database access to customer
business data.

Cloud hosting does not automatically grant Prime access.

## 5.7 Doku Cloud isolation

For Doku Cloud, proposed controls include: - Logical isolation for each
business. - Business-specific encryption keys. - Strict role-based
access. - Separate business data credentials and Prime administration
credentials. - Restricted and audited support access. - Scoped,
time-limited, approved support sessions. - Encrypted backups. - Export
and migration capabilities.

Customer-controlled keys and stronger encryption architectures should be
investigated as the design matures.

DokuAI employee administration privileges must not automatically grant
access to customer business content.

## 5.8 AI provider privacy

AI provider routing must be transparent and permissioned.

If private content is processed by an external provider or
DokuAI-operated inference service: - Disclose the processing route. -
Obtain the required business authorisation. - Apply isolation and
retention restrictions. - Do not use customer content for model training
by default. - Audit significant processing and transfer events. -
Respect the business's provider and privacy settings.

## 5.9 Privacy Centre and Trust Ledger

The proposed Privacy Centre provides settings for: - Data hosting. - AI
privacy and providers. - Data sharing. - Device access. - Permissions. -
Encryption. - Backups. - Export and migration. - Privacy activity.

The Doku Trust Ledger records significant events: - Access and record
changes. - Approvals. - Exports and transfers. - Device registration and
revocation. - Backup events. - AI provider use. - Permission changes. -
Workflow execution.

The ledger should be tamper-resistant and access-controlled. It is not a
covert employee-surveillance system.

## 5.10 System Guardian and device security

System Guardian should manage files, devices and peripherals with safe,
transparent controls.

### File management

-   Analyse folders and files.
-   Suggest folder structures and filenames.
-   Search and preview.
-   Detect duplicates.
-   Recommend cleanup.
-   Manage drives and files.

No silent move, rename or deletion. Use previews, explicit approval,
backups or undo where feasible, and audit logs.

### Security integration

Do not build an antivirus engine from scratch or claim that AI alone can
reliably detect malware. Integrate reputable security engines, explain
findings and quarantine suspicious files. Avoid automatic deletion of
uncertain files.

### USB and external devices

-   Treat inserted devices as untrusted.
-   Scan before opening or executing content.
-   Disable autorun.
-   Do not execute programs automatically.
-   Identify capacity and filesystem.
-   Provide safe transfer, printing and save workflows.
-   Support safe eject.
-   Log significant external-device actions with appropriate employee
    notice and privacy safeguards.

### Remote support

IT Officers may receive device health and support tools. Remote support
should be authorised, visible to the employee and audited. No covert
monitoring.

## 5.11 Incident and recovery scenarios

Design should address: - Stolen devices. - Employee departures. -
Suspicious USB devices. - Backup failures. - Unauthorised transfers. -
Cloud outages. - Lost connectivity. - Device revocation. - Business data
export and migration.

## 5.12 Trust principles

Ownership, Prime separation, privacy by design, minimum collection,
explicit permission, transparent AI, secure storage, portability and
accountability are foundational.
