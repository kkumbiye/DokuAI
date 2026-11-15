The next document is the **Doku V1 Application Settings, System Configuration & Administration UI Specification**. It defines the central configuration environment and establishes clear boundaries between system-wide, organisation, branch, and local-device settings—without duplicating the existing Personal Settings, Organisation Management, Security Centre, or System Guardian specifications.

**Filename:** `DOKU_V1_APPLICATION_SETTINGS_SYSTEM_CONFIGURATION_AND_ADMINISTRATION_UI_SPECIFICATION.md`

````
# Doku V1 — Application Settings, System Configuration & Administration UI Specification

**Document ID:** DOKU-UI-SYS-001  
**Product:** Doku  
**Company:** DokuAI  
**Version:** 1.0  
**Status:** Design Specification  
**Target Release:** Doku V1  
**Primary Platform:** Windows Desktop  
**UI Framework:** KivyMD  
**Backend:** Django + Django REST Framework  
**Architecture:** Local-first, API-driven, modular application architecture

---

# 1. Document Purpose

This document defines the user interface, interaction patterns, functional requirements and implementation boundaries for the Doku V1 Application Settings and System Configuration environment.

The Application Settings environment provides authorised users with a central location to inspect, configure and administer the technical and operational configuration of a Doku installation.

It is responsible for presenting configuration capabilities in a structured, understandable and controlled manner.

The environment must support different Doku deployment arrangements, including:

- Single-computer installations.
- Local network installations.
- Local-server installations.
- Cloud-connected installations.
- Hybrid deployments.
- Future multi-branch and enterprise deployments.

The interface must make technical administration accessible without exposing ordinary business users to unnecessary infrastructure complexity.

An authorised administrator should be able to understand:

1. How their Doku installation is configured.
2. Which services and capabilities are available.
3. Whether the installation is operating correctly.
4. Which settings can be changed.
5. What consequences a configuration change may have.
6. Which changes require additional approval.
7. How to review, track and recover from configuration changes.

Application Settings is not intended to replace specialist administration environments. It provides the central configuration interface and connects users to the appropriate management centres.

---

# 2. Design Principles

## 2.1 Centralised configuration

Application Settings must provide a unified entry point for managing Doku configuration.

Users should not need to search through unrelated business modules to find system-level settings.

## 2.2 Clear configuration boundaries

Doku must distinguish between:

- Personal settings.
- Application-wide settings.
- Installation settings.
- Organisation settings.
- Branch settings.
- Department settings.
- Device-specific settings.
- Component-specific settings.
- External provider settings.

The interface must identify the configuration scope before displaying or modifying a setting.

## 2.3 Role-aware administration

Not every user should be able to access every configuration capability.

Access depends on:

- User identity.
- Assigned roles.
- Organisation context.
- Administrative responsibilities.
- Specific permissions.
- Approval authority.
- Applicable security policies.

An employee may be allowed to view printer availability without being allowed to change printer configuration.

## 2.4 Configuration safety

Doku must not silently apply potentially disruptive configuration changes.

Changes should be validated, previewed and confirmed before execution.

High-impact changes may require:

- Additional authentication.
- Approval from another authorised person.
- A maintenance window.
- A backup or recovery point.
- A staged deployment.
- Explicit confirmation of the expected consequences.

## 2.5 Progressive complexity

The interface should support different technical experience levels.

Recommended presentation levels:

| Level | Intended user | Presentation |
|---|---|---|
| Basic | Business owner or general administrator | Plain-language settings and guided configuration |
| Advanced | IT officer or experienced administrator | Detailed configuration, diagnostics and service information |
| Technical | Authorised system administrator | Advanced deployment, integration and infrastructure information |

These are presentation levels, not independent security roles.

A user changing the presentation level must not gain additional permissions.

## 2.6 Integration instead of duplication

Application Settings must connect to existing Doku management capabilities rather than reproduce them.

Examples:

- Security administration connects to Security Centre.
- Device configuration connects to System Guardian.
- Organisation configuration connects to Business Profile and Organisation Management.
- Personal preferences connect to User Account and Personal Settings.
- Backup management connects to Backup and Disaster Recovery capabilities.
- Updates connect to Release Management.
- External services connect to Provider Management.
- Monitoring connects to Operational Monitoring and Diagnostics.

## 2.7 Reversible administration

Where technically possible, configuration changes should be reversible.

Doku should preserve:

- Previous configuration values.
- Change history.
- The identity of the person or service that made the change.
- Approval records.
- Execution results.
- Recovery information.

Not every change can be automatically reversed. The interface must communicate this clearly.

---

# 3. Relationship With Other Doku Management Centres

Application Settings is a central administrative environment, not a replacement for specialist management centres.

| Existing environment | Responsibility | Application Settings relationship |
|---|---|---|
| User Account & Personal Settings | Individual user preferences | Links to personal preferences |
| Business Profile & Organisation Management | Organisation identity, structure and business configuration | Links to organisation-scoped configuration |
| Security Centre | Security overview, incidents, access monitoring and security administration | Links to security configuration |
| System Guardian & Device Manager | Devices, peripherals, files and local system protection | Links to device and peripheral configuration |
| Workspace Manager | Workspaces, layouts, monitors and component placement | Links to workspace configuration |
| Notification & Activity Centre | Notifications, tasks and approvals | Displays configuration-related notifications and approvals |
| Backup & Recovery | Backup, restoration and disaster recovery | Links to backup policies and recovery operations |
| Release Management | Versions, updates, releases and rollback | Links to update configuration |
| External Integrations | Provider connections and external service configuration | Links to integration management |
| Monitoring & Diagnostics | Logs, performance, service health and diagnostic information | Links to service health and diagnostic views |
| Localisation & Regional Configuration | Languages, currencies, regional formats and country-specific configuration | Links to regional configuration |
| Privacy & Data Governance | Data lifecycle, retention, privacy and governance | Links to data governance settings |

Application Settings may display summaries from these environments where useful, but specialist environments remain authoritative for their own functions.

---

# 4. Configuration Scope and Hierarchy

One of the most important responsibilities of this interface is helping users understand where a configuration value applies.

Doku must support a hierarchical configuration model.

## 4.1 Configuration hierarchy

```text
DOKU INSTALLATION
│
├── Installation-wide Configuration
│   │
│   ├── Application Behaviour
│   ├── Local Services
│   ├── Storage Configuration
│   ├── Synchronisation Defaults
│   ├── Update Policies
│   └── Installation Security Policies
│
├── ORGANISATION CONFIGURATION
│   │
│   ├── Organisation A
│   │   │
│   │   ├── Organisation-wide Settings
│   │   │
│   │   ├── Branch A
│   │   │   ├── Branch Settings
│   │   │   ├── Department Settings
│   │   │   └── Device Settings
│   │   │
│   │   └── Branch B
│   │       ├── Branch Settings
│   │       ├── Department Settings
│   │       └── Device Settings
│   │
│   └── Organisation B
│       └── Independent Configuration
│
├── COMPONENT CONFIGURATION
│   ├── Installed Components
│   ├── Component Preferences
│   └── Component Service Requirements
│
└── PERSONAL CONFIGURATION
    ├── User Preferences
    ├── Personal Workspace
    └── Personal Accessibility Settings
````

The hierarchy is a logical configuration model. Actual deployment boundaries may differ depending on whether the installation is local, cloud or hybrid.

## **4.2 Configuration scope types**

| Scope        | Description                       | Example                                |
| ------------ | --------------------------------- | -------------------------------------- |
| Installation | Applies to the Doku installation  | Local service settings                 |
| Organisation | Applies to an entire organisation | Organisation-wide module configuration |
| Branch       | Applies to a specific branch      | Branch-specific operating settings     |
| Department   | Applies to a department or team   | Department workflow defaults           |
| Device       | Applies to a registered device    | Local printer defaults                 |
| Component    | Applies to an installed component | Component behaviour                    |
| User         | Applies to an individual user     | Personal preferences                   |

## **4.3 Inherited configuration**

Doku should support inherited settings where appropriate.

For example:

```
Organisation Default
        │
        ▼
Branch A
        │
        ▼
Department
        │
        ▼
Local Override
```

A branch may inherit its configuration from the organisation.

An authorised administrator may override selected settings at branch level.

The interface should identify whether a setting is:

- Inherited.
- Locally configured.
- Overridden.
- Locked by a higher-level policy.
- Unavailable because of deployment limitations.

## **4.4 Configuration inheritance interface**

Each configurable setting should display:

- Setting name.
- Current value.
- Configuration scope.
- Source of the current value.
- Whether an override exists.
- Whether the user can modify it.
- Whether a change affects subordinate scopes.

Example:

```
SETTING: Default Receipt Format

Current Value: A4 PDF
Scope: Branch
Source: Organisation Default
Status: Inherited

[View Organisation Setting]
[Create Branch Override]
```

The interface must never imply that a user can override a higher-level policy when they do not have the necessary authority.

# **5. Application Settings Main Interface**

## **5.1 Main screen**

The main Application Settings screen provides an overview of the Doku installation and access to configuration categories.

Proposed layout:

```
┌───────────────────────────────────────────────────────────────┐
│ DOKU APPLICATION SETTINGS                                     │
│                                                               │
│ Installation: Doku Desktop                                    │
│ Version: 1.x                                                   │
│ Configuration Scope: Current Installation                     │
│                                                               │
│ [Search Settings.................................]             │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│ SYSTEM OVERVIEW                                               │
│                                                               │
│ Application Status      Services          Storage              │
│ Operational             Running           Available            │
│                                                               │
│ Synchronisation         Updates           Configuration        │
│ Current                 Up to date        No pending changes   │
│                                                               │
├───────────────────────────────────────────────────────────────┤
│ CONFIGURATION CATEGORIES                                      │
│                                                               │
│ [General Application Settings]                                 │
│ [System & Installation]                                        │
│ [Services & Backend]                                            │
│ [Storage & Data]                                                │
│ [Synchronisation]                                               │
│ [Backup & Recovery]                                             │
│ [Updates & Releases]                                            │
│ [Integrations & Providers]                                      │
│ [Hardware & Peripherals]                                        │
│ [Data Governance & Retention]                                   │
│ [Modules & Capabilities]                                        │
│ [Diagnostics & Maintenance]                                     │
│ [Configuration History]                                         │
│                                                               │
├───────────────────────────────────────────────────────────────┤
│ RECENT CONFIGURATION ACTIVITY                                 │
│                                                               │
│ • Backup schedule updated                                      │
│ • New integration configured                                   │
│ • Application update installed                                 │
│                                                               │
└───────────────────────────────────────────────────────────────┘
```

The exact status indicators must be derived from actual service and configuration information.

Doku must not display a service as healthy merely because the settings interface has loaded.

## **5.2 Main screen regions**

The screen contains:

1. Page header.
2. Installation and context information.
3. Global settings search.
4. System overview.
5. Configuration category navigation.
6. Recent configuration activity.
7. Pending changes and approvals.
8. Administrative alerts.

## **5.3 System overview cards**

Recommended overview cards:

| Card               | Information                              |
| ------------------ | ---------------------------------------- |
| Application Status | Overall application availability         |
| Local Services     | Status of required local services        |
| Storage            | Available storage and relevant warnings  |
| Synchronisation    | Last successful sync and pending changes |
| Backup             | Most recent successful backup            |
| Updates            | Installed version and available updates  |
| Configuration      | Pending or unapplied changes             |
| Integrations       | Connection health summaries              |

Cards should open the relevant specialist management screen.

## **5.4 Search settings**

Users should be able to search for configuration items using natural language or setting names.

Examples:

- Change application language.
- Configure automatic updates.
- View database status.
- Change backup frequency.
- Configure printer defaults.
- View synchronisation settings.
- Manage installed modules.

Search results must include the relevant configuration scope and required permission.

Search must not expose confidential configuration values to unauthorised users.

# **6. General Application Settings**

This section contains general application behaviour that affects the Doku installation.

It is separate from individual user preferences.

## **6.1 Application information**

Display:

- Application name.
- Installed version.
- Build number.
- Installation identifier.
- Installation date, where available.
- Current release channel.
- Application architecture.
- Operating system information.
- Installation status.

Sensitive identifiers should not be unnecessarily exposed to ordinary users.

## **6.2 General application behaviour**

Potential settings:

- Application startup behaviour.
- Default landing workspace.
- Application shutdown behaviour.
- Session restoration policy.
- Background service behaviour.
- Application error reporting preferences.
- General system notifications.
- Default application behaviour for supported file types.

Personal workspace preferences remain under User Account and Personal Settings.

## **6.3 Startup configuration**

Authorised administrators may configure:

- Start Doku when the operating system starts.
- Start required local services.
- Restore the last authorised session.
- Display startup diagnostics.
- Start in a restricted maintenance state when required.

The system must distinguish between:

- Starting the Doku desktop application.
- Starting local backend services.
- Starting background workers.
- Starting optional components.

Failure of an optional component should not necessarily prevent the main application from starting.

## **6.4 Shutdown behaviour**

The interface should communicate whether active operations may be interrupted.

Before shutdown, Doku should identify:

- Active printing jobs.
- Pending synchronisation.
- Running background tasks.
- Unsaved user work.
- Active administrative operations.

Where possible, the application should allow safe completion or controlled cancellation.

# **7. System & Installation Configuration**

This section provides information about the current Doku installation.

It must not expose unrestricted operating-system administration.

## **7.1 Installation overview**

Display:

- Installation type.
- Deployment mode.
- Host computer information.
- Local backend availability.
- Application version.
- Registered local services.
- Registered devices.
- Deployment health.
- Current configuration profile.

Deployment types include:

| Deployment      | Description                                                |
| --------------- | ---------------------------------------------------------- |
| Single-computer | Application and backend operate on one computer            |
| Local network   | Multiple authorised computers connect to local services    |
| Local server    | A dedicated local server hosts shared services             |
| Cloud-connected | Selected services communicate with approved cloud services |
| Hybrid          | Local services operate alongside approved cloud services   |

These are supported architectural modes, not a claim that every mode must be fully implemented in V1.

## **7.2 Deployment mode display**

The interface should clearly show the current deployment arrangement.

Example:

```
DEPLOYMENT OVERVIEW

Deployment Mode: Local-first
Desktop Application: This Computer
Backend: Local Django Service
Database: Local Database
Cloud Connection: Optional
Synchronisation: Configured

[View Deployment Details]
```

Changing deployment architecture is a high-impact administrative operation.

The interface must not offer a simple toggle that changes a local installation into a cloud installation without migration, validation and security procedures.

## **7.3 Installation registration**

The installation may have a registration relationship with DokuAI infrastructure.

The interface may display:

- Installation registration status.
- Installation identity.
- Supported service entitlements.
- Last successful registration communication.
- Approved technical telemetry status.

Doku Prime must not receive unrestricted private business data.

Any permitted technical telemetry must follow the existing privacy architecture and Privacy Gateway controls.

# **8. Services & Backend Configuration**

This section presents the local services required by Doku.

The local Django backend is an important part of the V1 architecture.

## **8.1 Local service overview**

Potential service categories:

| Service                 | Responsibility                                  |
| ----------------------- | ----------------------------------------------- |
| Local API Service       | Provides authorised application APIs            |
| Database Service        | Stores local application records                |
| Synchronisation Service | Coordinates approved data synchronisation       |
| Background Task Service | Executes background operations                  |
| File Service            | Manages application-controlled file operations  |
| Notification Service    | Coordinates notification delivery               |
| Printing Integration    | Communicates with supported printing facilities |
| Intelligence Gateway    | Coordinates approved AI service requests        |

Not every service must run as an independent process in V1.

The interface should represent logical services separately even when some are implemented within a modular monolith.

## **8.2 Service status**

Each service should display:

- Service name.
- Current state.
- Availability.
- Last health check.
- Last successful operation, where relevant.
- Version or component version.
- Dependencies.
- Error summary.
- Recommended action.

Example:

```
LOCAL API SERVICE

Status: Running
Health: Healthy
Version: 1.x
Last Health Check: Recently checked

[View Diagnostics]
```

## **8.3 Service states**

Recommended states:

| State       | Meaning                                        |
| ----------- | ---------------------------------------------- |
| Running     | Service is operating                           |
| Healthy     | Service passed its health checks               |
| Degraded    | Service is available but experiencing problems |
| Stopped     | Service is not running                         |
| Starting    | Service is starting                            |
| Stopping    | Service is shutting down                       |
| Unavailable | Service cannot currently be reached            |
| Maintenance | Service is intentionally under maintenance     |
| Unknown     | Current state cannot be established            |

Running and healthy are not equivalent.

## **8.4 Service controls**

Authorised administrators may be able to:

- View service information.
- Restart a service.
- Stop a service where safe.
- Start a service.
- View dependencies.
- View diagnostic information.

Service controls must be restricted by authority and deployment type.

Before stopping a service, Doku must identify affected functions.

For example:

```
RESTART LOCAL API SERVICE

The following capabilities may be temporarily unavailable:

• POS
• Inventory
• Customer Centre
• Printing Centre
• Administration

Active operations may be interrupted.

[Cancel] [Review Impact] [Continue]
```

The interface must not promise uninterrupted operation when the underlying architecture cannot guarantee it.

## **8.5 Configuration boundaries**

Users must not directly edit:

- Internal service databases.
- Arbitrary environment variables.
- Protected application secrets.
- Internal runtime files.
- Service execution parameters outside approved configuration APIs.

Advanced service configuration must use validated, documented settings.

# **9. Storage & Data Configuration**

This section provides storage information and approved storage configuration.

It is not a database administration console.

## **9.1 Storage overview**

Display:

- Application data storage.
- Document and attachment storage.
- Creative asset storage.
- Backup storage.
- Temporary storage.
- Available disk capacity.
- Storage utilisation.
- Storage warnings.

## **9.2 Storage categories**

| Category         | Examples                                        |
| ---------------- | ----------------------------------------------- |
| Business Records | Sales, inventory, customers and finance records |
| Documents        | Uploaded files, generated documents and PDFs    |
| Printing Files   | Customer print jobs and production files        |
| Creative Assets  | Images, designs and templates                   |
| Application Data | Configuration and internal application records  |
| Backups          | Protected backup archives                       |
| Temporary Data   | Cache and temporary processing files            |

Actual physical storage arrangements depend on deployment configuration.

## **9.3 Storage health**

The interface should identify:

- Low disk space.
- Storage unavailable.
- Storage permission errors.
- Failed write operations.
- Backup storage problems.
- Unexpected storage growth.

## **9.4 Database information**

Display:

- Database engine.
- Database version, where available.
- Connection status.
- Database health.
- Last successful maintenance operation.
- Database size.
- Migration status.
- Backup status.

V1 architectural guidance:

- SQLite may be used for a single-user local prototype.
- PostgreSQL is the preferred foundation for multi-user and server deployments.
- SQLite must not be used as a network-shared database.

## **9.5 Database safety**

Application Settings must not provide arbitrary SQL execution or unrestricted database editing.

Database maintenance operations must be performed through controlled backend services and approved procedures.

Potential future operations:

- Database integrity checks.
- Controlled maintenance.
- Schema migration.
- Database backup.
- Database restoration.
- Storage optimisation.

A database restoration must require explicit authority and a clear recovery procedure.

# **10. Synchronisation Configuration**

Synchronisation connects local Doku installations and approved remote services.

It must follow the established local-first architecture.

## **10.1 Synchronisation overview**

Display:

- Synchronisation enabled or disabled.
- Current connection state.
- Last successful synchronisation.
- Pending outbound changes.
- Pending inbound changes.
- Failed synchronisation operations.
- Conflict count.
- Last error.
- Next scheduled attempt, where applicable.

## **10.2 Synchronisation policies**

Potential configuration options:

- Automatic synchronisation.
- Manual synchronisation.
- Synchronisation intervals.
- Network usage policies.
- Synchronisation during selected operating periods.
- Retry behaviour.
- Conflict notification preferences.

The interface must not expose arbitrary data-transfer permissions without Privacy Gateway and Authority Service enforcement.

## **10.3 Synchronisation modes**

| Mode         | Description                                               |
| ------------ | --------------------------------------------------------- |
| Offline      | Local operation without remote synchronisation            |
| Manual       | User initiates synchronisation                            |
| Scheduled    | Synchronisation occurs according to a schedule            |
| Event-driven | Synchronisation follows selected events                   |
| Hybrid       | Combination of scheduled and event-driven synchronisation |

## **10.4 Conflict management**

Where conflicts occur, the interface should show:

- Affected record.
- Source of each version.
- Relevant timestamps.
- Conflict category.
- Recommended resolution.
- Available authorised actions.

Financial and business-critical records must not be silently overwritten by a generic last-write-wins policy.

Conflict resolution must follow domain-specific rules.

## **10.5 Synchronisation safety**

Doku must distinguish between:

- Local business records.
- Approved operational metadata.
- Technical telemetry.
- AI service requests.
- Personal information.
- Confidential business information.

The user interface must not imply that all local data is automatically uploaded to Doku Prime.

# **11. Backup & Recovery Configuration**

This section provides an administrative entry point to backup and recovery settings.

The specialist Backup and Disaster Recovery specification remains authoritative.

## **11.1 Backup overview**

Display:

- Backup status.
- Last successful backup.
- Next scheduled backup.
- Backup destination.
- Backup size.
- Backup verification status.
- Backup retention policy.
- Outstanding backup warnings.

## **11.2 Backup configuration**

Authorised administrators may configure supported policies:

- Automatic backup schedule.
- Backup frequency.
- Backup destination.
- Retention period.
- Backup encryption policy.
- Verification schedule.
- Backup notification policy.

All options must be constrained by the backup service's capabilities.

## **11.3 Backup destinations**

Potential destinations:

- Local protected storage.
- External storage.
- Approved local network storage.
- Approved remote storage.
- Approved cloud storage.

External destinations must be validated and secured.

## **11.4 Recovery interface**

The Application Settings overview may link to recovery operations.

A recovery operation must show:

- Available recovery points.
- Backup verification state.
- Recovery timestamp.
- Data included.
- Potential data loss.
- Expected service interruption.
- Required authority.

Restoration must never occur silently.

## **11.5 Recovery confirmation**

Example:

```
RESTORE FROM BACKUP

Selected Recovery Point:
15 November 2026 — 08:00 AM

Warning:
Restoring this recovery point may replace newer
business records created after the selected time.

Before proceeding:
• Verify the backup.
• Confirm the recovery target.
• Protect the current database.
• Review expected downtime.

[Cancel] [Review Recovery Plan]
```

The actual recovery workflow belongs to the backup and recovery subsystem.

# **12. Updates & Release Configuration**

Application Settings provides access to Doku update policies.

The Release Management specification remains authoritative.

## **12.1 Update overview**

Display:

- Installed version.
- Available version.
- Release channel.
- Update availability.
- Update status.
- Release notes.
- Compatibility information.
- Last update check.

## **12.2 Release channels**

Potential release channels:

| Channel     | Intended use                           |
| ----------- | -------------------------------------- |
| Stable      | Recommended production releases        |
| Preview     | Early access to upcoming functionality |
| Development | Developer and internal testing         |

The V1 production default should be Stable.

Preview and Development channels must require appropriate authority and should not be presented as normal production choices.

## **12.3 Update policies**

Potential settings:

- Automatic update checking.
- Download updates automatically.
- Notify before installation.
- Require administrator approval.
- Restrict updates to maintenance windows.
- Enable staged rollout where supported.

Downloading and installing are separate operations.

## **12.4 Update impact preview**

Before an update, display:

- Current version.
- Target version.
- Release notes.
- Required storage.
- Compatibility checks.
- Database migration requirements.
- Component compatibility.
- Expected downtime.
- Recovery and rollback options.

## **12.5 Update safety**

Doku must:

- Verify update package integrity.
- Validate package authenticity.
- Check compatibility.
- Protect configuration and business records.
- Apply supported migrations.
- Record the update.
- Provide recovery procedures where supported.

An update must not silently remove user data or unsupported components.

# **13. Integrations & External Provider Configuration**

This category provides access to approved external service connections.

The External Integrations and Provider Management specification remains authoritative.

## **13.1 Integration overview**

Display:

- Installed integrations.
- Available integrations.
- Connection status.
- Provider identity.
- Integration version.
- Permission scope.
- Last successful communication.
- Outstanding errors.

## **13.2 Integration categories**

Examples:

- AI model providers.
- Email services.
- Messaging services.
- Website hosting.
- Domain services.
- Payment providers.
- Mapping providers.
- Cloud storage.
- Printing and scanning integrations.
- CCTV/NVR integrations.
- External accounting or business services.

Availability depends on supported integrations and the deployment environment.

## **13.3 Provider configuration**

An authorised administrator may:

- Connect an approved provider.
- Configure supported settings.
- Review requested permissions.
- Test connectivity.
- Disconnect a provider.
- Review integration activity.

## **13.4 Secret management**

Credentials and API keys must:

- Be stored securely.
- Be masked in the interface.
- Never be displayed in ordinary activity logs.
- Be accessible only through approved secret-management services.
- Support rotation and revocation where supported.

The interface must not expose secret values simply because a user has access to Application Settings.

## **13.5 Integration permission review**

Before activating an integration, show:

- Information the provider may receive.
- Information the provider may return.
- Required permissions.
- Data-processing location where known.
- Whether the integration operates locally or remotely.
- Whether business information leaves the installation.
- Any relevant cost or subscription implications.

External AI providers must follow the established DIP, Authority and Privacy Gateway controls.

# **14. Hardware & Peripheral Defaults**

Application Settings may provide general hardware defaults, but physical device administration belongs to System Guardian and Device Manager.

## **14.1 Hardware overview**

Display summaries for:

- Printers.
- Scanners.
- Storage devices.
- Supported peripherals.
- Other registered hardware.

## **14.2 Default hardware configuration**

Potential settings:

- Default printer.
- Default scanner.
- Default document output device.
- Default print paper size.
- Default scanning format.
- Default scan resolution.
- Default output folder.

Business-specific print settings may also be configured in the Printing Centre.

## **14.3 Device management handoff**

The interface should provide direct access to:

- Device Manager.
- Printer configuration.
- Scanner configuration.
- Peripheral diagnostics.
- Device registration.
- Device security status.

## **14.4 Device safety**

Doku must not silently:

- Install unknown drivers.
- Execute files from external devices.
- Disable operating-system security controls.
- Change device security policies.
- Grant unapproved device access.

Device operations must follow System Guardian security controls.

# **15. Data Governance & Retention Configuration**

This category provides access to approved data lifecycle policies.

The Privacy and Data Governance specification remains authoritative.

## **15.1 Data governance overview**

Display:

- Applicable retention policies.
- Archival policies.
- Data categories.
- Data lifecycle status.
- Scheduled housekeeping operations.
- Retention exceptions.
- Pending governance actions.

## **15.2 Retention categories**

Potential categories:

- Financial records.
- Customer records.
- Employee records.
- Supplier records.
- Printing job files.
- Documents and attachments.
- System logs.
- Audit records.
- Temporary files.
- AI interaction records.

Different categories may have different legal, contractual and operational requirements.

## **15.3 Retention policy interface**

Each policy should show:

- Policy name.
- Data category.
- Scope.
- Retention duration.
- Policy source.
- Effective date.
- Applicable exceptions.
- Responsible authority.

## **15.4 Archival configuration**

Where supported, authorised administrators may configure:

- Archive schedules.
- Archive destinations.
- Archive verification.
- Archive access permissions.
- Restoration procedures.

## **15.5 Deletion safeguards**

Doku must not interpret an ordinary cleanup operation as permission to delete business records.

Deletion of protected records must follow applicable retention, legal and approval rules.

The interface must distinguish:

- Temporary file cleanup.
- Archival.
- Soft deletion.
- Permanent deletion.
- Legal hold.
- Retention expiry.

Permanent deletion should require appropriate authority and auditable confirmation.

# **16. Modules & Capability Configuration**

Doku is a universal business application whose capabilities are configured according to business needs.

This category provides an administrative entry point to module and capability activation.

Business Profile and Organisation Management remains authoritative for organisation-specific module configuration.

## **16.1 Module overview**

Display:

- Installed modules.
- Enabled modules.
- Disabled modules.
- Available modules.
- Module version.
- Module health.
- Dependency status.
- Licence or entitlement status where applicable.

## **16.2 Module categories**

Examples:

- POS.
- Inventory.
- Finance.
- Customer Centre.
- Procurement.
- Printing Centre.
- Creative Studio.
- Marketing Centre.
- Business Intelligence.
- Administration.
- Fleet and Logistics.
- Security Centre.
- Agent Studio.

## **16.3 Module configuration**

Authorised administrators may:

- View module information.
- View module dependencies.
- Activate supported modules.
- Deactivate modules where safe.
- Review module permissions.
- View module compatibility.
- Open the module's management environment.

## **16.4 Activation safeguards**

Before activating a module, Doku should identify:

- Required dependencies.
- Required permissions.
- Required configuration.
- Required storage.
- External services.
- Additional costs, where known.
- Potential impact on existing workflows.

Before deactivating a module, Doku must check:

- Active workflows.
- Pending transactions.
- Stored business records.
- Connected integrations.
- Dependent components.

Deactivating a module must not automatically delete its historical records.

## **16.5 Licensing and entitlements**

Where commercial licensing is introduced, the interface may display:

- Current entitlement.
- Licensed capabilities.
- Subscription status.
- Expiry or renewal information.
- Usage limits.
- Activation requirements.

The interface must not imply that a capability is available merely because its configuration screen exists.

# **17. Diagnostics & Maintenance**

Application Settings provides a central entry point for system diagnostics and maintenance.

Operational Monitoring, Logging and Diagnostics remains authoritative.

## **17.1 Diagnostics overview**

Display summaries of:

- Application health.
- Local service health.
- Database health.
- Storage health.
- Synchronisation health.
- Backup health.
- Integration health.
- Component health.

## **17.2 Diagnostic tools**

Potential tools:

- Run basic health check.
- Check local backend connection.
- Check database connectivity.
- Check available storage.
- Check required service dependencies.
- Check update compatibility.
- Check backup integrity.
- Check synchronisation state.

The available diagnostic operations must be defined by the relevant service.

## **17.3 Diagnostic results**

Each diagnostic result should include:

- Test name.
- Result.
- Severity.
- Time performed.
- Affected service.
- Explanation.
- Recommended action.
- Whether administrator intervention is required.

## **17.4 Diagnostic severity**

| Severity      | Meaning                                        |
| ------------- | ---------------------------------------------- |
| Informational | No immediate action required                   |
| Warning       | Potential issue requiring attention            |
| Error         | Functionality is affected                      |
| Critical      | Major service or business operation is at risk |

## **17.5 Diagnostic privacy**

Diagnostic reports must not automatically include unnecessary private business information.

Where diagnostic information is shared externally, the interface must identify:

- What will be shared.
- Why it is required.
- Where it will be sent.
- Whether private business data is included.
- Which approval is required.

# **18. Configuration Change Management**

Configuration change management is a core responsibility of Application Settings.

Doku must treat configuration as controlled, auditable system state.

## **18.1 Configuration change lifecycle**

```
USER REQUESTS CHANGE
        │
        ▼
CHECK IDENTITY & AUTHORITY
        │
        ▼
VALIDATE INPUT
        │
        ▼
CHECK DEPENDENCIES
        │
        ▼
GENERATE CHANGE PREVIEW
        │
        ▼
ASSESS IMPACT & RISK
        │
        ▼
REQUIRE APPROVAL IF NECESSARY
        │
        ▼
EXECUTE CHANGE
        │
        ▼
VERIFY RESULT
        │
        ▼
RECORD AUDIT EVENT
        │
        ▼
DISPLAY RESULT
```

## **18.2 Change preview**

Before applying a configuration change, Doku should display:

- Current value.
- Proposed value.
- Configuration scope.
- Affected services.
- Affected branches or devices.
- Dependencies.
- Expected downtime, if any.
- Security implications.
- Recovery options.

Example:

```
CONFIGURATION CHANGE PREVIEW

Setting: Automatic Synchronisation
Scope: Organisation
Current Value: Disabled
Proposed Value: Enabled

Potential Impact:
• Local changes may synchronise automatically.
• Network connectivity will be required.
• Approved data-transfer policies remain enforced.

Approval Required: No

[Cancel] [Apply Change]
```

The preview must be generated from actual configuration and dependency information.

## **18.3 Configuration staging**

For high-impact changes, Doku should support staged configuration.

A staged change may be:

- Draft.
- Validated.
- Awaiting approval.
- Scheduled.
- Applying.
- Applied.
- Failed.
- Cancelled.

The user should be able to inspect staged changes before execution.

## **18.4 Configuration versioning**

Doku should preserve versioned configuration snapshots where appropriate.

Each snapshot should contain:

- Configuration version.
- Scope.
- Creation timestamp.
- Creator.
- Change summary.
- Relevant approval.
- Application status.

Secrets must not be stored as readable values in ordinary configuration snapshots.

## **18.5 Rollback**

Where supported, authorised administrators may restore a previous configuration version.

Before rollback, Doku must:

- Identify the selected version.
- Validate compatibility.
- Identify dependent changes.
- Check whether rollback is safe.
- Explain potential consequences.
- Require approval where necessary.

Some changes may require manual recovery rather than automatic rollback.

# **19. Configuration History & Audit Activity**

This section provides visibility into configuration-related changes.

The Security Centre and Trust Ledger remain authoritative for security and audit records.

## **19.1 Configuration activity**

Display:

- Configuration changes.
- Administrative actions.
- Service restarts.
- Module activation or deactivation.
- Integration changes.
- Update operations.
- Backup policy changes.
- Synchronisation policy changes.
- Maintenance operations.

## **19.2 Activity record**

Each record should contain:

| Field          | Description                                             |
| -------------- | ------------------------------------------------------- |
| Event ID       | Unique event identifier                                 |
| Event Type     | Configuration or administrative action                  |
| Actor          | User, service or authorised agent                       |
| Timestamp      | Event time                                              |
| Scope          | Installation, organisation, branch, device or component |
| Target         | Configuration item                                      |
| Previous State | Previous value where safe to retain                     |
| New State      | New value where safe to retain                          |
| Approval       | Approval information where applicable                   |
| Result         | Success, failure or partial completion                  |
| Correlation ID | Related operation identifier                            |

## **19.3 Filtering**

Users should be able to filter by:

- Date range.
- User.
- Event type.
- Configuration category.
- Scope.
- Result.
- Severity.

## **19.4 Audit integrity**

Audit records must be protected against unauthorised alteration.

Application Settings may display audit information but must not provide unrestricted deletion or modification of protected audit records.

# **20. Maintenance Mode & Planned Downtime**

Certain administrative operations may require services to be temporarily unavailable.

Application Settings should provide controlled access to maintenance operations.

## **20.1 Maintenance mode overview**

Display:

- Current maintenance state.
- Maintenance scope.
- Affected services.
- Scheduled start and end.
- Responsible administrator.
- Current operational restrictions.

## **20.2 Maintenance mode types**

| Type                     | Description                               |
| ------------------------ | ----------------------------------------- |
| Application Maintenance  | Restricts selected application operations |
| Service Maintenance      | Temporarily affects one or more services  |
| Database Maintenance     | Restricts database-dependent operations   |
| Installation Maintenance | Restricts most installation activity      |
| Component Maintenance    | Temporarily disables a selected component |

These modes require explicit technical implementation.

## **20.3 Maintenance planning**

An administrator should be able to:

- Review maintenance requirements.
- Identify affected functions.
- Schedule an operation.
- Notify affected users.
- Confirm the maintenance window.
- Monitor progress.
- Review completion results.

## **20.4 Business continuity**

Where possible, Doku should preserve access to unaffected local capabilities.

For example, maintenance of an optional AI integration should not unnecessarily prevent ordinary POS operations.

The actual behaviour depends on service dependencies and offline capability.

# **21. Role-Based Access & Administrative Authority**

Application Settings must use the existing Doku Identity, Organisation and Authority architecture.

## **21.1 Administrative roles**

Potential role templates:

| Role                       | Typical responsibility                         |
| -------------------------- | ---------------------------------------------- |
| Business Owner             | Overall business configuration authority       |
| Organisation Administrator | Organisation-level configuration               |
| Branch Administrator       | Branch-level configuration                     |
| IT Officer                 | Technical administration                       |
| System Administrator       | Installation and infrastructure administration |
| Security Administrator     | Security configuration and oversight           |
| Department Administrator   | Department-specific configuration              |
| Auditor                    | Read-only review and audit access              |

These are role templates, not fixed identities.

An organisation may create custom roles with different permissions.

## **21.2 Permissions**

Example permission groups:

```
application_settings.view
application_settings.search

configuration.view
configuration.create
configuration.update
configuration.validate

configuration.approve
configuration.apply
configuration.rollback

services.view
services.start
services.stop
services.restart

storage.view
storage.manage

synchronisation.view
synchronisation.configure

backup.view
backup.configure
backup.restore

updates.view
updates.configure
updates.install

integrations.view
integrations.manage

modules.view
modules.activate
modules.deactivate

maintenance.view
maintenance.schedule
maintenance.execute

configuration_audit.view
```

The final permission catalogue must be defined through the Authority Service and related security implementation.

## **21.3 Separation of duties**

Where appropriate, the person proposing a high-risk configuration change should not be the only person approving it.

Examples:

- Changing security policies.
- Altering backup destinations.
- Modifying sensitive data retention policies.
- Changing external data-transfer settings.
- Performing a full database restoration.
- Changing installation trust configuration.

Separation-of-duties requirements should be configurable within approved governance limits.

## **21.4 Authentication requirements**

High-risk operations may require:

- Re-authentication.
- Multi-factor authentication where supported.
- Approval by another authorised user.
- A recorded reason.
- An explicit confirmation.

A user's ability to open Application Settings does not automatically grant permission to execute administrative operations.

# **22. Offline and Limited-Connectivity Behaviour**

Doku is designed around local-first operation.

Application Settings must remain useful when internet connectivity is unavailable.

## **22.1 Offline availability**

When offline, users should still be able to view available local information, including:

- Application version.
- Local service status.
- Local storage status.
- Local configuration.
- Local device information.
- Locally stored configuration history.

## **22.2 Offline restrictions**

Operations requiring external services may be unavailable.

Examples:

- Cloud provider connection tests.
- Remote licence validation.
- Cloud update checks.
- Remote synchronisation.
- External AI provider configuration tests.

## **22.3 Offline indicators**

The interface should clearly identify:

- Offline.
- Locally available.
- Remote service unavailable.
- Pending synchronisation.
- Changes waiting to be synchronised.

## **22.4 Offline administrative changes**

Local configuration changes may be allowed when:

- The user has local authority.
- The relevant service is available.
- The operation is safe offline.
- The change does not violate higher-level policy.

Where central approval is required, the change must remain pending until approval is available.

# **23. Doku Assistant Integration**

The Doku Assistant should help users understand and navigate Application Settings.

## **23.1 Conversational settings assistance**

Example requests:

- "Show me the system configuration."
- "Why is synchronisation not working?"
- "How much storage space is available?"
- "Show me the last successful backup."
- "Which services are currently unavailable?"
- "Help me configure automatic updates."
- "Show me which settings have changed recently."

## **23.2 AI-assisted configuration**

Doku may:

- Explain settings.
- Recommend configuration changes.
- Identify configuration inconsistencies.
- Explain service dependencies.
- Generate change previews.
- Guide administrators through approved configuration procedures.

## **23.3 Authority boundaries**

The Doku Assistant must not:

- Grant itself administrative authority.
- Bypass the Authority Service.
- Modify protected configuration without approval.
- Expose secrets.
- Disable mandatory security controls.
- Apply high-impact changes without required approval.
- Misrepresent a proposed change as an executed change.

The Assistant proposes and explains. Trusted backend services validate, authorise and execute.

## **23.4 Conversational example**

User:

"Why is the backup warning showing?"

Doku:

"The most recent scheduled backup did not complete successfully. The backup service reports that the selected storage destination is unavailable.

I can show you the destination details and the diagnostic result."

The Assistant should then open the relevant diagnostic view.

# **24. Notifications & Administrative Alerts**

Application Settings should integrate with the Notification, Activity Centre and Task Inbox.

Potential notifications:

- Backup failed.
- Storage capacity is low.
- Local service unavailable.
- Synchronisation is delayed.
- Update available.
- Update failed.
- Configuration approval required.
- Configuration change failed.
- Integration disconnected.
- Maintenance scheduled.
- Database migration required.

Notifications should include:

- Severity.
- Affected service or setting.
- Relevant context.
- Recommended action.
- Authorised action link.

The notification system must not duplicate the authoritative configuration or audit record.

# **25. Proposed Navigation Structure**

Recommended navigation hierarchy:

```
APPLICATION SETTINGS
│
├── Overview
│
├── General Application
│   ├── Application Information
│   ├── Startup & Shutdown
│   └── General Behaviour
│
├── System & Installation
│   ├── Installation Overview
│   ├── Deployment Configuration
│   └── Installation Registration
│
├── Services & Backend
│   ├── Service Overview
│   ├── Local API
│   ├── Database Connectivity
│   └── Background Services
│
├── Storage & Data
│   ├── Storage Overview
│   ├── Database Information
│   └── Storage Health
│
├── Synchronisation
│   ├── Overview
│   ├── Synchronisation Policies
│   └── Conflict Status
│
├── Backup & Recovery
│   ├── Backup Overview
│   ├── Backup Policies
│   └── Recovery Centre
│
├── Updates & Releases
│   ├── Version Information
│   ├── Update Policies
│   └── Release History
│
├── Integrations & Providers
│   ├── Connected Providers
│   ├── Available Integrations
│   └── Provider Diagnostics
│
├── Hardware & Peripherals
│   ├── Hardware Overview
│   └── Default Device Configuration
│
├── Data Governance
│   ├── Retention Policies
│   ├── Archival Policies
│   └── Housekeeping
│
├── Modules & Capabilities
│   ├── Installed Modules
│   ├── Available Modules
│   └── Dependencies
│
├── Diagnostics & Maintenance
│   ├── System Diagnostics
│   ├── Health Checks
│   └── Maintenance Mode
│
└── Configuration Management
    ├── Pending Changes
    ├── Configuration History
    ├── Approvals
    └── Rollback
```

Some entries should open specialist management centres rather than duplicate their full functionality.

# **26. UI Component Design**

The Application Settings environment should use the shared Doku V1 design system.

## **26.1 Main components**

| Component                   | Purpose                                |
| --------------------------- | -------------------------------------- |
| Settings Navigation Panel   | Configuration category navigation      |
| Settings Search             | Search configuration items             |
| System Overview Card        | Display service or installation status |
| Configuration Card          | Display a configurable setting         |
| Scope Indicator             | Identify configuration scope           |
| Inheritance Indicator       | Show inherited or overridden values    |
| Configuration Editor        | Edit supported configuration           |
| Change Preview Panel        | Display proposed changes               |
| Approval Panel              | Display approval requirements          |
| Service Status Card         | Show service health                    |
| Diagnostic Result Panel     | Display diagnostic information         |
| Configuration History Table | Show previous changes                  |
| Maintenance Banner          | Indicate maintenance state             |
| Risk Warning Panel          | Explain potentially disruptive changes |

## **26.2 Configuration card example**

```
┌──────────────────────────────────────────────┐
│ Automatic Synchronisation                   │
│                                              │
│ Status: Enabled                              │
│ Scope: Installation                          │
│ Source: Local Configuration                  │
│                                              │
│ Automatically synchronises approved data    │
│ when the required connection is available.  │
│                                              │
│ [View Details]                 [Configure]   │
└──────────────────────────────────────────────┘
```

## **26.3 Configuration editor**

The editor should provide:

- Setting description.
- Current value.
- Editable control.
- Scope selector, where authorised.
- Validation message.
- Save or apply action.
- Cancel action.
- Relevant warning.

The editor must use the appropriate input type.

Examples:

- Toggle for boolean values.
- Select for predefined options.
- Number input for validated numeric values.
- Text input for supported text values.
- Structured editor for complex configuration.
- Date/time controls for scheduling.

## **26.4 Status indicators**

Use consistent status semantics:

- Healthy.
- Warning.
- Error.
- Critical.
- Pending.
- Disabled.
- Unknown.

Status must be conveyed through both text and visual treatment, not colour alone.

## **26.5 Responsive layout**

The interface should support:

- Standard desktop windows.
- Resized application windows.
- High display scaling.
- Multiple monitors.
- Detachable settings panels where supported by Workspace Manager.

The settings interface should remain usable at narrower widths.

# **27. KivyMD Implementation Requirements**

## **27.1 Architectural separation**

The KivyMD interface must not contain authoritative configuration logic.

Recommended structure:

```
Doku Desktop Application
│
├── Application Settings UI
│   ├── Settings Overview
│   ├── Configuration Navigation
│   ├── Configuration Editors
│   ├── Service Overview
│   ├── Diagnostics Views
│   └── Configuration History
│
├── Settings Presentation Layer
│   ├── View Models
│   ├── UI State
│   ├── Validation Presentation
│   └── Error Presentation
│
├── API Client Layer
│   ├── Configuration API Client
│   ├── Service API Client
│   ├── Diagnostics API Client
│   ├── Approval API Client
│   └── Audit API Client
│
└── Local Django Backend
    ├── Configuration Service
    ├── Authority Service
    ├── Service Management
    ├── Diagnostics Service
    ├── Approval Service
    └── Audit Integration
```

This is a logical structure. The final project package layout must follow the established Doku V1 codebase architecture.

## **27.2 Backend responsibilities**

The backend must:

- Store configuration.
- Validate configuration.
- Enforce configuration scope.
- Resolve inherited values.
- Enforce permissions.
- Manage approval requirements.
- Apply authorised changes.
- Coordinate dependent services.
- Record configuration activity.
- Support safe recovery where possible.

## **27.3 API integration**

The UI should use versioned APIs.

Potential endpoint groups:

```
/api/v1/settings/overview/

/api/v1/configuration/
/api/v1/configuration/{id}/
/api/v1/configuration/{id}/validate/
/api/v1/configuration/{id}/preview/
/api/v1/configuration/{id}/apply/
/api/v1/configuration/{id}/history/
/api/v1/configuration/{id}/rollback/

/api/v1/services/
/api/v1/services/{id}/
/api/v1/services/{id}/health/
/api/v1/services/{id}/restart/

/api/v1/storage/overview/
/api/v1/synchronisation/overview/
/api/v1/backup/overview/
/api/v1/updates/overview/
/api/v1/integrations/overview/
/api/v1/modules/overview/

/api/v1/diagnostics/
/api/v1/maintenance/
/api/v1/administration/approvals/
```

These are proposed endpoint groupings, not approved final API contracts.

They must be reconciled with the existing Doku V1 API specification before implementation.

## **27.4 API security**

Every configuration API must:

- Authenticate the caller.
- Validate organisation and installation context.
- Check the requested configuration scope.
- Enforce Authority Service permissions.
- Validate the requested operation.
- Apply applicable approval requirements.
- Record protected administrative actions.

The desktop interface must never be trusted as the sole security boundary.

## **27.5 Configuration storage**

Configuration data should be stored through the appropriate configuration service and database models.

The design should distinguish:

- Configuration definitions.
- Configuration values.
- Configuration scopes.
- Inheritance relationships.
- Configuration versions.
- Pending changes.
- Approval records.
- Execution results.
- Audit references.

Secrets must use protected secret-management facilities rather than ordinary configuration fields.

## **27.6 Background operations**

Long-running operations should execute through controlled background tasks.

Examples:

- Database maintenance.
- Backup verification.
- Update installation.
- Large diagnostic scans.
- Service recovery.
- Configuration migrations.

The UI should display task status without blocking the main application.

# **28. Suggested Backend Data Concepts**

The following are logical data concepts for implementation planning.

They are not a final database schema.

| Concept                     | Purpose                                  |
| --------------------------- | ---------------------------------------- |
| ConfigurationDefinition     | Defines an available setting             |
| ConfigurationValue          | Stores a setting value                   |
| ConfigurationScope          | Identifies where a setting applies       |
| ConfigurationInheritance    | Represents inherited configuration       |
| ConfigurationVersion        | Stores version information               |
| ConfigurationChange         | Represents a proposed or executed change |
| ConfigurationApproval       | Stores approval information              |
| ConfigurationExecution      | Records application results              |
| ServiceDefinition           | Identifies a logical service             |
| ServiceStatus               | Stores service health information        |
| MaintenanceWindow           | Represents scheduled maintenance         |
| DiagnosticRun               | Records a diagnostic operation           |
| DiagnosticResult            | Stores individual test results           |
| ConfigurationAuditReference | Links changes to protected audit records |

## **28.1 Important data rules**

- Configuration changes must be traceable.
- Configuration values must be validated against their definitions.
- Scope boundaries must be enforced by backend services.
- Inherited settings must be distinguishable from overrides.
- Secrets must not appear in ordinary configuration history.
- Configuration updates must be atomic where practical.
- Long-running operations must have persistent execution state.
- Duplicate requests must not cause duplicate administrative actions.

# **29. Error Handling & Recovery**

The interface must provide understandable error messages.

## **29.1 Common error scenarios**

| Scenario                 | Expected behaviour                           |
| ------------------------ | -------------------------------------------- |
| Permission denied        | Explain that the user lacks authority        |
| Invalid setting          | Identify the invalid value and correction    |
| Dependency unavailable   | Explain which dependency is missing          |
| Service restart failed   | Display failure and diagnostic details       |
| Configuration conflict   | Show the conflicting configuration           |
| Network unavailable      | Identify unavailable remote functionality    |
| Approval required        | Create or display the approval request       |
| Change partially applied | Identify completed and incomplete operations |
| Rollback unavailable     | Explain the limitation and recovery path     |

## **29.2 Partial failure**

A configuration operation may involve multiple services.

Doku must not automatically report success when only part of the operation completed.

The interface should show:

- Completed steps.
- Failed steps.
- Remaining steps.
- Whether the system is in a consistent state.
- Recommended recovery action.

## **29.3 Recovery behaviour**

Where safe recovery is available, Doku should provide a guided recovery procedure.

For example:

```
CONFIGURATION CHANGE FAILED

Operation:
Update synchronisation policy

Result:
Configuration validation succeeded.
Service application failed.

Current State:
Previous configuration remains active.

Recommended Action:
Review the synchronisation service diagnostic.

[View Diagnostic] [Close]
```

This example assumes the backend can preserve the previous active configuration. The implementation must not make this guarantee unless it is technically enforced.

# **30. Accessibility & Localisation**

Application Settings must follow the established Doku accessibility and localisation specifications.

Requirements include:

- Keyboard navigation.
- Screen-reader-compatible labels.
- Clear focus indicators.
- Accessible status descriptions.
- Text scaling.
- High-contrast support.
- Consistent icon usage.
- Plain-language explanations.
- Localised dates and numbers.
- Localised language strings.
- Appropriate regional defaults.

Technical errors should provide both a human-readable explanation and an optional technical detail view.

Regional financial, legal and tax settings must be sourced from the relevant regional configuration rather than hardcoded into Application Settings.

# **31. V1 Scope Definition**

The V1 implementation must remain achievable while preserving the broader Doku architecture.

## **31.1 V1 required functionality**

| Capability                             | V1 priority                    |
| -------------------------------------- | ------------------------------ |
| Application Settings overview          | Required                       |
| Settings category navigation           | Required                       |
| Settings search                        | Basic                          |
| Application information                | Required                       |
| Installation information               | Required                       |
| General application configuration      | Basic                          |
| Local service status                   | Required                       |
| Backend connection status              | Required                       |
| Database status                        | Basic                          |
| Storage overview                       | Basic                          |
| Synchronisation overview               | Basic                          |
| Backup status and configuration access | Required                       |
| Update status and configuration access | Required                       |
| Integration overview                   | Basic                          |
| Hardware management handoff            | Required                       |
| Module overview                        | Basic                          |
| Configuration permissions              | Required                       |
| Configuration validation               | Required                       |
| Change preview                         | Required for supported changes |
| Configuration history                  | Required                       |
| Audit integration                      | Required                       |
| Diagnostic access                      | Basic                          |
| Offline settings access                | Required                       |
| Doku Assistant integration             | Basic                          |

## **31.2 V1 deferred capabilities**

The following should be treated as future capabilities unless required by the initial deployment:

- Full distributed deployment administration.
- Advanced multi-branch configuration orchestration.
- Sophisticated configuration rollout management.
- Enterprise-wide configuration policy propagation.
- Advanced automated rollback orchestration.
- Full infrastructure provisioning.
- Complex service dependency visualisation.
- Advanced database administration.
- Multi-region deployment management.
- Advanced configuration compliance analytics.
- Automated enterprise maintenance scheduling.
- Full third-party administration marketplace.

## **31.3 V1 implementation strategy**

The recommended implementation sequence is:

1. Build the Application Settings shell.
2. Implement configuration category navigation.
3. Connect installation information.
4. Connect local backend and service status.
5. Connect basic storage and database status.
6. Implement configuration definitions and values.
7. Implement scope and permission checks.
8. Implement validation and change previews.
9. Integrate backup, updates and synchronisation summaries.
10. Integrate configuration history and audit.
11. Add basic diagnostics.
12. Add Doku Assistant navigation and explanation support.

Do not attempt to build every future administration feature before the first Doku business pilot.

# **32. Acceptance Criteria**

The Application Settings environment is acceptable for V1 when the following requirements are met.

## **32.1 Navigation and usability**

- Application Settings is accessible from global navigation.
- Configuration categories are clearly organised.
- Users can identify the current configuration scope.
- Settings search returns relevant authorised results.
- Specialist management environments open correctly.

## **32.2 Configuration**

- Users can view settings they are authorised to access.
- Configuration scope is clearly identified.
- Inherited settings are distinguishable from overrides.
- Invalid values are rejected.
- Changes are validated by the backend.
- Supported changes display a preview.
- Changes are applied only after appropriate authorisation.
- Configuration history is recorded.

## **32.3 Services and installation**

- Local backend status is displayed.
- Available service health information is displayed.
- Service states are distinguishable.
- Failed service operations are reported accurately.
- Installation information is available.

## **32.4 Data and continuity**

- Storage information is displayed.
- Database connection status is available.
- Backup status is visible.
- Synchronisation status is visible.
- Offline limitations are communicated.
- Recovery actions are appropriately protected.

## **32.5 Security and governance**

- Backend permissions are enforced.
- Users cannot bypass configuration scope restrictions.
- Sensitive values are protected.
- High-impact operations require appropriate authority.
- Approval requirements are enforced.
- Administrative changes are auditable.
- Protected audit records cannot be modified through Application Settings.

## **32.6 Reliability**

- The interface handles unavailable services.
- Long-running operations do not freeze the main UI.
- Partial failures are reported accurately.
- Duplicate requests are safely handled.
- Configuration state remains consistent after supported failures.
- The settings environment remains usable when remote connectivity is unavailable.

# **33. Proposed Design Decisions Register**

The following items are recommendations introduced by this UI specification. They are not automatically approved architectural decisions.

| ID         | Proposed decision                                 | Recommendation                    |
| ---------- | ------------------------------------------------- | --------------------------------- |
| APPSET-001 | Central Application Settings environment          | Adopt                             |
| APPSET-002 | Explicit configuration scope indicators           | Adopt                             |
| APPSET-003 | Hierarchical configuration inheritance            | Adopt                             |
| APPSET-004 | Basic, Advanced and Technical presentation levels | Adopt                             |
| APPSET-005 | Configuration change previews                     | Adopt                             |
| APPSET-006 | Versioned configuration history                   | Adopt                             |
| APPSET-007 | High-impact change approval workflow              | Adopt                             |
| APPSET-008 | Specialist management centre integration          | Adopt                             |
| APPSET-009 | Service health overview                           | Adopt                             |
| APPSET-010 | Central diagnostic entry point                    | Adopt                             |
| APPSET-011 | Configuration staging for high-impact changes     | Future expansion                  |
| APPSET-012 | Controlled configuration rollback                 | Adopt where technically supported |
| APPSET-013 | Central maintenance mode interface                | Adopt with restricted authority   |
| APPSET-014 | Module activation and dependency overview         | Adopt                             |
| APPSET-015 | Offline configuration visibility                  | Adopt                             |
| APPSET-016 | Conversational settings assistance                | Adopt                             |
| APPSET-017 | Advanced configuration rollout management         | Future expansion                  |
| APPSET-018 | Enterprise configuration compliance dashboard     | Future expansion                  |

# **34. Final Design Position**

Application Settings is the central administrative configuration environment for Doku.

Its purpose is to make the application understandable, manageable and maintainable without turning the main business interface into a technical administration console.

It must connect installation configuration, local services, storage, synchronisation, backup, updates, integrations, modules, diagnostics and configuration governance through one coherent interface.

The environment must preserve the boundaries established by Doku's foundational architecture:

- Identity Service establishes who is acting.
- Organisation Service establishes organisational context.
- Authority Service determines what the actor may do.
- Configuration Service manages configuration state.
- Trust Service supports trusted operations and auditability.
- Synchronisation Service manages approved data synchronisation.
- Deployment Service governs deployment configuration.
- Privacy Gateway enforces approved data-transfer boundaries.
- Doku Intelligence assists users but does not bypass authorisation.
- Specialist management centres remain responsible for their respective domains.

The most important design principle is that **Doku configuration must be understandable, scoped, authorised, validated and auditable**.

A business owner should be able to manage essential application settings without needing to understand the underlying infrastructure. An IT officer should be able to investigate technical problems without receiving unrestricted access to private business information. A system administrator should have the tools needed to maintain the installation while remaining subject to Doku's security, governance and accountability requirements.

Application Settings therefore becomes the administrative foundation connecting Doku's user experience to its underlying platform configuration and management services.

**End of Document**

```

**Next logical document:** `DOKU_V1_HELP_SUPPORT_AND_FEEDBACK_CENTRE_UI_SPECIFICATION.md` — a unified user-facing help environment covering contextual assistance, searchable documentation, guided tutorials, troubleshooting, support requests, feedback and escalation into the existing Customer Support and Service Operations architecture. <MemoryCite />
```