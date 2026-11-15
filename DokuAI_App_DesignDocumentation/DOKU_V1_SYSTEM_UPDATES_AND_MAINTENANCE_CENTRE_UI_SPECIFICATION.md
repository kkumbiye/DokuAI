Next: **Doku V1 System Updates & Maintenance Centre UI Specification**.

This document will define how businesses manage application updates, component updates, maintenance operations, compatibility checks, update approvals, installation health, rollback and release information. It will build on the existing Release Management, Versioning & Update Policy and Deployment & Installation specifications.

**Filename:** `DOKU_V1_SYSTEM_UPDATES_AND_MAINTENANCE_CENTRE_UI_SPECIFICATION.md`

````
# Doku V1 — System Updates & Maintenance Centre UI Specification

**Document ID:** DOKU-UI-SUMC-001  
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

This document defines the user interface, workflows, functional requirements and implementation boundaries for the Doku V1 System Updates & Maintenance Centre.

The centre provides a controlled environment for managing the maintenance and lifecycle of a Doku installation.

It enables authorised users to:

- View the installed Doku version.
- Check for available updates.
- Review release information.
- Download approved updates.
- Inspect update compatibility.
- Manage application updates.
- Manage supported component updates.
- Review update dependencies.
- Schedule maintenance.
- Monitor update installation.
- Review maintenance history.
- Diagnose update failures.
- Recover from unsuccessful updates.
- Roll back supported changes.
- Monitor installation health.
- Review system maintenance recommendations.
- Manage update policies.
- Understand maintenance requirements.

The centre must make software maintenance understandable to business owners while providing the technical controls required by administrators.

It must also protect business continuity.

Updates must not be installed in ways that unnecessarily interrupt business operations, corrupt business information or bypass established security and authority controls.

---

# 2. Product Objectives

## 2.1 Maintain secure and reliable installations

Doku installations must remain maintainable throughout their operational lifecycle.

The centre should help administrators identify and install approved updates that address:

- Security vulnerabilities.
- Software defects.
- Compatibility issues.
- Performance improvements.
- Feature enhancements.
- Reliability improvements.

## 2.2 Give businesses control over maintenance

Businesses should be able to understand when updates are available, what they change and when installation will occur.

Automatic installation policies must remain subject to business authority and platform security requirements.

## 2.3 Reduce maintenance-related disruption

The centre should help administrators schedule updates around business operations.

For example, a stationery and printing business may prefer to install major updates after closing rather than during a busy printing or sales period.

## 2.4 Protect business information

Updates must integrate with Doku Backup & Recovery Centre.

Where an update requires a backup or other recovery safeguard, the update workflow must enforce that prerequisite.

## 2.5 Support controlled version management

The centre must distinguish between:

- Application version.
- Component version.
- Database schema version.
- Runtime version.
- API version.
- Installed dependency versions.

These versions may evolve independently.

## 2.6 Support future platform growth

The architecture must allow Doku to manage updates across local, networked, cloud and hybrid deployments as these deployment models mature.

---

# 3. Foundational Design Principles

## 3.1 Security before convenience

Only trusted, authenticated and appropriately signed update packages should be eligible for installation.

## 3.2 Business continuity

Updates should minimise interruption to essential business operations.

## 3.3 Explicit authority

Installation, rollback and maintenance actions must follow the Authority Service.

## 3.4 Compatibility before installation

Doku must check relevant dependencies and compatibility requirements before applying updates.

## 3.5 Backup before risky changes

Where an update may affect business data, database schemas, configuration or other recoverable state, appropriate backup safeguards must be completed first.

## 3.6 Transparent update information

Users should understand what an update does, why it is recommended and whether it requires downtime.

## 3.7 Reversible where possible

The system should support rollback for changes that can safely be reversed.

Not every update is necessarily reversible.

## 3.8 Local-first operation

A local Doku installation should be able to use approved local update packages and perform supported maintenance without requiring permanent internet access.

## 3.9 Separation of responsibilities

The UI presents and coordinates maintenance workflows.

Trusted backend services and deployment mechanisms perform authoritative update operations.

---

# 4. Relationship With Other Doku Environments

The System Updates & Maintenance Centre integrates with:

| Doku Environment | Relationship |
|---|---|
| Command Centre | Displays important update and maintenance alerts |
| Security Centre | Security updates and package trust |
| System Guardian & Device Manager | Installation and device health |
| Backup & Recovery Centre | Backup safeguards and rollback preparation |
| Help & Knowledge Centre | Update guidance and troubleshooting |
| Notification & Activity Centre | Update and maintenance notifications |
| Workspace Manager | Maintenance notices and workspace state |
| Business Profile & Organisation Management | Organisation and branch context |
| Administration & Workforce Centre | Administrator authority |
| Operational Monitoring | Installation health and diagnostic information |
| Deployment & Installation Services | Update installation and deployment |
| Release Management | Version and release policy |
| Component Runtime | Component compatibility and lifecycle |
| Doku Trust Service | Package verification and trusted execution |
| Doku Intelligence Platform | Maintenance explanations and recommendations |

The centre must not duplicate the underlying release management or deployment engines.

It provides a business-facing interface to those services.

---

# 5. Main Centre Overview

## 5.1 Main screen

```text
┌──────────────────────────────────────────────────────────────┐
│ DOKU SYSTEM UPDATES & MAINTENANCE CENTRE                     │
│                                                              │
│ Keep Doku secure, current and operating reliably.            │
│                                                              │
│ [Check for Updates] [Review Updates] [Maintenance History]   │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ INSTALLATION STATUS                                          │
│                                                              │
│ Installed Version       Update Status      System Health     │
│ Doku V1                 Updates Available   Healthy           │
│                                                              │
│ Last Checked: Today                                           │
│ Last Updated: Previous maintenance window                    │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ AVAILABLE UPDATES                                             │
│                                                              │
│ Security Update       Important                              │
│ Application Update    Recommended                            │
│ Component Update      Available                               │
│                                                              │
│ [Review Available Updates]                                    │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ MAINTENANCE READINESS                                         │
│                                                              │
│ Backup Status        Compatibility       Installation        │
│ Verified             Passed               Ready               │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ RECENT MAINTENANCE ACTIVITY                                   │
│                                                              │
│ Update Check         Completed                                 │
│ Package Download     Completed                                 │
│ Installation        Not Started                                │
│                                                              │
└──────────────────────────────────────────────────────────────┘
````

All statuses shown above are illustrative.

Actual status must come from trusted backend services.

## **5.2 Main screen regions**

1. Centre header.
2. Installed version information.
3. Update availability.
4. Security update alerts.
5. Maintenance readiness.
6. Backup readiness.
7. Compatibility status.
8. Recent maintenance activity.
9. Maintenance schedule.
10. System health summary.

## **5.3 Primary actions**

- Check for Updates.
- Review Updates.
- Install Approved Updates.
- Schedule Maintenance.
- View Maintenance History.
- Review System Health.

Actions must be visible only when permitted.

# **6. Installation Overview**

The centre should provide a clear overview of the installed Doku environment.

## **6.1 Installation information**

Display:

- Installation identifier.
- Doku release version.
- Installation type.
- Operating system.
- Installation date.
- Last update date.
- Runtime version.
- Database type.
- Database schema version.
- Installed components.
- Update channel.
- Installation health.

Sensitive identifiers should be displayed only where necessary and according to permissions.

## **6.2 Installation types**

Potential deployment types:

- Single-computer local installation.
- Local network installation.
- Cloud-hosted installation.
- Hybrid installation.

The interface must reflect the actual deployment model.

## **6.3 Installation health**

Potential states:

| State                | Meaning                                      |
| -------------------- | -------------------------------------------- |
| Healthy              | Required installation checks passed          |
| Attention Required   | A maintenance issue needs review             |
| Update Available     | Approved updates are available               |
| Maintenance Required | A maintenance operation is necessary         |
| Degraded             | One or more important services are impaired  |
| Failed               | A critical installation failure exists       |
| Unknown              | The installation health cannot be determined |

## **6.4 Health details**

Selecting the installation health indicator should reveal:

- Affected services.
- Related maintenance events.
- Relevant diagnostics.
- Recommended actions.
- Whether business operations are affected.

# **7. Update Discovery**

## **7.1 Update checking**

Authorised users should be able to initiate an update check.

The backend should inspect approved update sources and return available update metadata.

## **7.2 Update sources**

Potential sources:

- Official DokuAI release services.
- Approved local update repositories.
- Approved organisation-managed update repositories.
- Approved component providers.

The installation must not accept arbitrary update sources without appropriate trust and policy checks.

## **7.3 Update channels**

The centre may display supported release channels.

Potential channels:

| Channel     | Purpose                         |
| ----------- | ------------------------------- |
| Stable      | Recommended production releases |
| Preview     | Pre-release evaluation          |
| Development | Development and testing builds  |

Production businesses should use the approved stable channel by default.

Preview and development channels should be restricted to appropriate environments and authorised administrators.

## **7.4 Update discovery results**

Each available update should display:

- Update identifier.
- Product or component.
- Current version.
- Available version.
- Release date.
- Update category.
- Security relevance.
- Compatibility status.
- Download size where available.
- Installation requirements.
- Restart requirements.

## **7.5 Update availability states**

| State       | Meaning                                                       |
| ----------- | ------------------------------------------------------------- |
| Available   | Update has been discovered                                    |
| Approved    | Update is authorised for installation                         |
| Downloading | Package is being downloaded                                   |
| Downloaded  | Package is locally available                                  |
| Verified    | Package trust and integrity checks passed                     |
| Ready       | Installation prerequisites passed                             |
| Installed   | Update successfully installed                                 |
| Failed      | Installation failed                                           |
| Blocked     | Installation is prohibited by a policy or compatibility issue |
| Superseded  | A newer update replaces this update                           |

# **8. Update Categories**

The interface should distinguish between update categories.

## **8.1 Security updates**

Address security vulnerabilities or security-related defects.

Security updates should be clearly identified and prioritised according to verified severity information.

## **8.2 Application updates**

Update the main Doku application.

These may include:

- Bug fixes.
- Performance improvements.
- Interface improvements.
- New functionality.
- Reliability changes.

## **8.3 Component updates**

Update installed Doku components.

Examples:

- POS component.
- Inventory component.
- Printing component.
- Finance component.
- Creative Studio component.

Component updates must respect runtime compatibility and component dependencies.

## **8.4 Runtime updates**

Update the Doku Component Runtime or other supported execution infrastructure.

These updates may affect multiple installed components.

## **8.5 Database updates**

Update database schemas or data structures.

Database updates require additional safeguards because they may affect existing business records.

## **8.6 Integration updates**

Update supported integration packages and provider connectors.

## **8.7 Documentation updates**

Update local help and knowledge content.

Documentation updates should not require unnecessary application downtime.

# **9. Update Details & Release Information**

## **9.1 Update detail screen**

Selecting an update should display:

- Update name.
- Current version.
- Target version.
- Release date.
- Category.
- Severity where applicable.
- Description.
- Changes introduced.
- Issues resolved.
- Compatibility requirements.
- Dependencies.
- Installation steps.
- Downtime requirements.
- Rollback availability.

## **9.2 Release notes**

Release notes should explain changes in understandable language.

The system may distinguish between:

### **Business summary**

What the update means for the business.

### **Technical details**

Detailed information for administrators.

### **Security information**

Relevant vulnerability and protection information.

### **Developer information**

API, component or integration changes where applicable.

## **9.3 Breaking changes**

Updates containing breaking changes must clearly identify:

- Affected workflows.
- Affected components.
- Required configuration changes.
- Migration requirements.
- Potential business impact.

## **9.4 Release compatibility**

The system must identify whether an update is compatible with:

- Installed Doku version.
- Installed components.
- Runtime.
- Database schema.
- Supported operating system.
- Required dependencies.

# **10. Update Review & Approval**

## **10.1 Review screen**

Before installation, authorised users should review the proposed update plan.

The review should display:

- Selected updates.
- Current versions.
- Target versions.
- Dependencies.
- Conflicts.
- Installation order.
- Backup requirements.
- Downtime estimate where available.
- Restart requirements.
- Rollback options.

## **10.2 Approval requirements**

Update approval should depend on:

- Update category.
- Business policy.
- Installation type.
- Security severity.
- Potential operational impact.
- User authority.

## **10.3 Security update handling**

Security updates may have higher priority than ordinary feature updates.

However, the interface must not silently bypass required approvals.

Any emergency installation process must follow explicit security and deployment policy.

## **10.4 Approval record**

The system should record:

- Update set.
- Authorising user.
- Approval time.
- Approval scope.
- Relevant policy.
- Planned installation window.

# **11. Update Compatibility & Dependency Management**

Compatibility checking is essential before installation.

## **11.1 Compatibility checks**

Doku should check:

- Application version compatibility.
- Runtime compatibility.
- Component compatibility.
- Database compatibility.
- API compatibility.
- Dependency availability.
- Operating system requirements.
- Storage requirements.
- Available memory where relevant.

## **11.2 Dependency graph**

The interface may show dependencies between updates.

Example:

```
DOKU APPLICATION UPDATE
          │
          ▼
RUNTIME UPDATE
          │
          ▼
COMPONENT COMPATIBILITY
          │
          ├── POS Component
          ├── Inventory Component
          └── Printing Component
```

This is an illustrative dependency relationship.

Actual installation order must be determined by the trusted update planner.

## **11.3 Conflicts**

Potential conflicts include:

- Unsupported component version.
- Incompatible runtime.
- Missing dependency.
- Insufficient storage.
- Database migration conflict.
- Unsupported operating system.
- Conflicting package versions.

## **11.4 Conflict resolution**

Doku should explain:

- What conflicts.
- Why the conflict exists.
- Which updates are affected.
- Whether a supported resolution exists.
- Whether installation must be postponed.

The UI must not recommend arbitrary dependency removal.

## **11.5 Update readiness result**

| Result                 | Meaning                                |
| ---------------------- | -------------------------------------- |
| Ready                  | All required checks passed             |
| Ready with Warnings    | Installation may proceed under policy  |
| Blocked                | Required conditions are not met        |
| Check Failed           | Compatibility could not be established |
| Manual Review Required | Administrator intervention is needed   |

# **12. Update Download Management**

## **12.1 Download workflow**

```
SELECT APPROVED UPDATE
        │
        ▼
CHECK SOURCE
        │
        ▼
CHECK STORAGE
        │
        ▼
DOWNLOAD PACKAGE
        │
        ▼
VERIFY PACKAGE SIGNATURE
        │
        ▼
VERIFY PACKAGE INTEGRITY
        │
        ▼
STORE IN APPROVED CACHE
        │
        ▼
MARK UPDATE READY
```

## **12.2 Download information**

Display:

- Package name.
- Download source.
- Package size.
- Download progress.
- Download speed where available.
- Download status.
- Verification status.

## **12.3 Interrupted downloads**

The system should support safe recovery from interrupted downloads where the source and package format permit it.

Incomplete packages must not be eligible for installation.

## **12.4 Local update packages**

Authorised administrators may import approved offline update packages.

The system must verify:

- Package authenticity.
- Digital signature.
- Integrity.
- Version compatibility.
- Dependencies.
- Package provenance.

A package copied from a USB drive must not be trusted merely because it is present on the device.

# **13. Update Installation Centre**

## **13.1 Installation workflow**

```
REVIEW UPDATE PLAN
        │
        ▼
CHECK AUTHORITY
        │
        ▼
CHECK COMPATIBILITY
        │
        ▼
CHECK BACKUP REQUIREMENTS
        │
        ▼
CHECK STORAGE
        │
        ▼
PREPARE MAINTENANCE WINDOW
        │
        ▼
STOP OR QUIESCE AFFECTED SERVICES
        │
        ▼
INSTALL UPDATE
        │
        ▼
APPLY REQUIRED MIGRATIONS
        │
        ▼
VERIFY INSTALLATION
        │
        ▼
RESTART AFFECTED SERVICES
        │
        ▼
COMPLETE MAINTENANCE
```

## **13.2 Pre-installation checks**

The system should verify:

- User authority.
- Package authenticity.
- Package integrity.
- Compatibility.
- Required dependencies.
- Available storage.
- Required backup status.
- Active business operations.
- Maintenance window.
- Required restart conditions.

## **13.3 Active business operations**

Before installation, Doku should identify affected active operations.

Examples:

- POS transactions.
- Printing jobs.
- Financial reconciliation.
- Inventory imports.
- Active restoration.
- Background processing.

Where an operation could be interrupted, Doku should require an appropriate safe state.

## **13.4 Maintenance mode**

Some updates may require a controlled maintenance mode.

The interface should explain:

- Which components will be unavailable.
- Whether sales can continue.
- Whether printing can continue.
- Whether other business functions remain available.
- Expected interruption.
- How users will be notified.

Maintenance mode should affect only the required scope where the architecture permits it.

## **13.5 Installation progress**

The interface should display:

- Current update.
- Current installation stage.
- Completed stages.
- Remaining stages.
- Warnings.
- Errors.
- Recovery state.

## **13.6 Installation completion**

After installation, display:

- Installed version.
- Updated components.
- Database migration status.
- Service verification status.
- Restart status.
- Installation report.
- Outstanding actions.

# **14. Maintenance Scheduling**

## **14.1 Maintenance windows**

Administrators should be able to schedule maintenance around business operating hours.

Configuration may include:

- Preferred date.
- Preferred start time.
- Expected duration.
- Affected components.
- User notification.
- Required downtime.

## **14.2 Maintenance profiles**

Potential profiles:

| Profile               | Purpose                                                 |
| --------------------- | ------------------------------------------------------- |
| Immediate             | Install an authorised update as soon as safely possible |
| After Business Hours  | Schedule outside configured operating hours             |
| Scheduled Maintenance | Use a specific approved maintenance window              |
| Manual                | Require administrator initiation                        |
| Emergency             | Follow a separately authorised emergency process        |

## **14.3 Maintenance preview**

Before scheduling, display:

- Selected updates.
- Proposed window.
- Expected downtime.
- Affected workflows.
- Required backups.
- User notifications.
- Approval requirements.

## **14.4 Business calendar integration**

The centre may integrate with business operating hours and calendars.

For example, a printing business may avoid maintenance during peak customer service hours.

## **14.5 Maintenance cancellation**

Where safe, authorised users may cancel a scheduled maintenance operation.

Once a critical installation stage begins, cancellation may no longer be safe.

The UI must clearly distinguish cancellable from non-cancellable stages.

# **15. Database Migration Management**

Database migrations require additional care.

## **15.1 Migration overview**

The centre should identify updates requiring database schema changes.

Examples:

- New fields.
- Changed relationships.
- New indexes.
- Data transformations.
- Removed obsolete structures.

## **15.2 Migration preview**

Display:

- Current schema version.
- Target schema version.
- Migration identifier.
- Affected services.
- Data transformation summary.
- Estimated storage requirements where available.
- Backup prerequisites.
- Reversibility information.

## **15.3 Migration execution**

Database migrations must be executed through the authoritative backend deployment and migration services.

The UI must not directly modify database schemas.

## **15.4 Migration failure**

If a migration fails:

- Record the failure.
- Preserve diagnostic information.
- Identify the migration stage.
- Prevent the installation from being incorrectly labelled healthy.
- Apply the approved recovery procedure.

## **15.5 Migration rollback**

Not every database migration can be safely reversed.

The system must not display rollback as available unless the migration has a verified and supported reversal procedure.

Where rollback is unsafe, the system should use the approved recovery or forward-repair procedure.

# **16. Component Update Management**

Doku uses a modular component architecture.

The centre should provide component-specific update management.

## **16.1 Component list**

Display installed components and their versions.

Examples:

- POS Terminal.
- Inventory Centre.
- Printing Centre.
- Finance Centre.
- Customer Centre.
- Procurement Centre.
- Creative Studio.
- Business Intelligence Centre.
- Security Centre.

## **16.2 Component status**

| Status           | Meaning                                         |
| ---------------- | ----------------------------------------------- |
| Current          | Installed version is current                    |
| Update Available | A newer compatible release exists               |
| Update Required  | A required update is pending                    |
| Incompatible     | Component has an unresolved compatibility issue |
| Disabled         | Component is not currently active               |
| Failed           | Component update failed                         |

## **16.3 Component update details**

Display:

- Component name.
- Installed version.
- Available version.
- Runtime requirement.
- Dependency information.
- API compatibility.
- Data migration requirements.
- Update status.

## **16.4 Component dependency protection**

The update planner must identify components that depend on the component being updated.

It must prevent unsafe partial updates where component contracts require coordinated deployment.

## **16.5 Third-party components**

Third-party component updates must follow:

- Package signing.
- Publisher identity verification.
- Permission review.
- Dependency verification.
- Security scanning.
- Compatibility checks.
- Component isolation requirements.

A third-party component must not receive unrestricted access merely because an update is available.

# **17. Update Failure & Recovery**

## **17.1 Failure categories**

Examples:

- Download failure.
- Signature verification failure.
- Package corruption.
- Compatibility failure.
- Dependency conflict.
- Insufficient storage.
- Permission failure.
- Database migration failure.
- Installation failure.
- Service startup failure.
- Post-installation verification failure.

## **17.2 Failure details**

Each failure should display:

- Operation identifier.
- Failed update.
- Failed stage.
- Time.
- User-friendly explanation.
- Technical reference.
- Affected services.
- Recovery options.
- Whether business operations are affected.

## **17.3 Recovery options**

Depending on the failure, possible actions include:

- Retry a safe failed download.
- Revalidate the package.
- Resolve a dependency.
- Restore a supported pre-update state.
- Apply an approved repair procedure.
- Contact support.

## **17.4 Rollback**

Rollback must be a controlled operation.

The interface should identify:

- Target version.
- Current version.
- Components affected.
- Database implications.
- Backup availability.
- Compatibility implications.
- Required downtime.

## **17.5 Rollback limitations**

The system must distinguish between:

1. Application binary rollback.
2. Component version rollback.
3. Configuration rollback.
4. Database rollback.
5. Complete installation recovery.

These operations have different risks.

Rolling back application binaries does not automatically reverse database migrations.

## **17.6 Failed update recovery**

Where an update fails after partially changing the installation, Doku must use the approved deployment recovery procedure.

The UI must not assume that reinstalling the previous application package is sufficient.

# **18. System Maintenance Tools**

The centre may expose approved maintenance operations.

## **18.1 Maintenance categories**

- Application health checks.
- Component health checks.
- Dependency checks.
- Storage checks.
- Database health checks.
- Runtime checks.
- Update cache management.
- Supported log maintenance.
- Configuration validation.

## **18.2 Maintenance actions**

Potential actions:

- Run system health check.
- Check installed versions.
- Validate component manifests.
- Check database connectivity.
- Inspect storage capacity.
- Review failed background operations.
- Validate update cache.
- Review pending migrations.

## **18.3 Safe maintenance**

Maintenance operations should be classified.

| Category    | Example                                   |
| ----------- | ----------------------------------------- |
| Read-only   | Inspect installation health               |
| Low-risk    | Clear verified temporary update downloads |
| Controlled  | Restart an approved service               |
| High-risk   | Repair database structures                |
| Destructive | Remove installation data                  |

High-risk and destructive operations require additional authority and safeguards.

## **18.4 No automatic destructive cleanup**

Doku must not automatically delete business records, audit history, user documents or valid backups as part of routine maintenance.

# **19. Maintenance History & Audit**

## **19.1 Maintenance history**

Display:

- Operation identifier.
- Operation type.
- Date.
- User or system process.
- Previous version.
- Resulting version.
- Affected components.
- Outcome.
- Verification result.

## **19.2 History filters**

Users should be able to filter by:

- Date.
- Operation type.
- Component.
- User.
- Result.
- Update category.

## **19.3 Operation details**

Each operation should provide a detailed report.

## **19.4 Audit integration**

Important events should be recorded:

- Update check.
- Update approval.
- Package download.
- Package verification.
- Installation.
- Migration.
- Maintenance mode activation.
- Rollback.
- Repair.
- Update policy change.
- Update source change.

Audit records must follow Doku Trust Service requirements.

# **20. Update Policies & Administration**

## **20.1 Policy management**

Authorised administrators should be able to configure:

- Update channel.
- Approved update sources.
- Update checking frequency.
- Download behaviour.
- Installation approval requirements.
- Maintenance windows.
- Restart policy.
- Component update policy.
- Security update handling.

## **20.2 Automatic update policies**

Potential settings:

- Automatic update checking.
- Automatic package download.
- Manual installation approval.
- Scheduled installation of approved updates.
- Manual-only updates.

The default V1 production policy should favour automatic checking and controlled installation rather than unrestricted automatic installation.

## **20.3 Policy inheritance**

In multi-branch deployments, organisation-level policies may be inherited by branches.

Where permitted, administrators may configure branch-specific maintenance windows.

Mandatory security and compatibility controls must not be weakened through ordinary branch overrides.

## **20.4 Policy history**

Policy changes should be versioned and audited.

# **21. System Health & Maintenance Recommendations**

The centre should identify maintenance needs using trusted system health information.

## **21.1 Health categories**

- Application.
- Runtime.
- Components.
- Database.
- Storage.
- Update service.
- Background workers.
- Dependencies.
- Installation integrity.

## **21.2 Recommendations**

Potential recommendations:

- Install an approved security update.
- Review a failed component update.
- Verify backup readiness.
- Resolve an outdated dependency.
- Schedule maintenance.
- Review storage capacity.
- Investigate a failed migration.

## **21.3 Recommendation evidence**

Each recommendation should identify:

- Supporting system status.
- Affected component.
- Relevant observation.
- Recommended action.
- Priority.
- Required authority.

AI may explain a recommendation but must not invent health findings.

# **22. Doku Assistant Integration**

Doku Assistant should help users understand maintenance.

## **22.1 Conversational examples**

- "Is my Doku installation up to date?"
- "What updates are available?"
- "Explain this security update."
- "Will this update affect printing?"
- "Can I install this after closing?"
- "Why is this component incompatible?"
- "What should I back up before updating?"
- "Why did the last update fail?"
- "Can I safely roll back this update?"

## **22.2 Assistant responsibilities**

The Assistant may:

- Explain release notes.
- Summarise update impact.
- Explain compatibility warnings.
- Recommend maintenance windows.
- Prepare an update plan.
- Explain failure reports.
- Guide troubleshooting.

## **22.3 Assistant restrictions**

The Assistant must not:

- Bypass package verification.
- Install untrusted packages.
- Override required approvals.
- Ignore compatibility failures.
- Promise rollback where unsupported.
- Modify database schemas independently.
- Disable security controls to force installation.

The deployment and authority services remain responsible for execution.

# **23. Notifications & Activity Integration**

Potential notifications:

- New security update available.
- Important application update available.
- Update download completed.
- Package verification failed.
- Update installation scheduled.
- Maintenance starting.
- Maintenance completed.
- Update failed.
- Rollback required.
- System restart required.
- Component compatibility issue detected.

Notifications should identify affected components and relevant operation references.

Critical maintenance warnings should remain visible until resolved or appropriately acknowledged.

# **24. Offline Behaviour**

Doku must support practical maintenance in local-first environments.

## **24.1 Offline capabilities**

Where supported:

- View installed versions.
- Review maintenance history.
- Inspect local update packages.
- Verify signed local packages.
- Install approved offline updates.
- Run local health checks.
- Review local documentation.

## **24.2 Online-dependent operations**

Some operations may require connectivity:

- Discovering remote releases.
- Downloading updates.
- Checking remote provider status.
- Validating remote update repositories.
- Accessing remote support resources.

## **24.3 Offline update packages**

An authorised administrator may transfer an update package through approved external storage.

The system must verify the package before installation.

USB storage must be treated as untrusted until scanned and validated.

## **24.4 Offline status**

The UI should distinguish:

- No internet connection.
- Remote update service unavailable.
- Local package available.
- Package verification pending.
- Package verified.
- Installation ready.

# **25. UI Component Design**

The centre should use the Doku V1 shared design system.

## **25.1 Main components**

| Component                  | Purpose                                        |
| -------------------------- | ---------------------------------------------- |
| Installation Overview      | Displays installed system information          |
| Update Availability Panel  | Displays available updates                     |
| Update Detail Viewer       | Displays release and compatibility information |
| Release Notes Viewer       | Displays release information                   |
| Update Review Panel        | Reviews proposed installation                  |
| Compatibility Checker      | Displays compatibility results                 |
| Dependency Viewer          | Displays update dependencies                   |
| Download Manager           | Manages package downloads                      |
| Package Verification Panel | Displays trust and integrity checks            |
| Installation Wizard        | Guides update installation                     |
| Maintenance Scheduler      | Manages maintenance windows                    |
| Maintenance Mode Panel     | Displays affected services                     |
| Migration Viewer           | Displays database migration information        |
| Component Update Manager   | Manages component updates                      |
| Update Failure Viewer      | Explains failed operations                     |
| Rollback Manager           | Manages supported rollback operations          |
| Maintenance History        | Displays previous maintenance                  |
| Policy Manager             | Manages update policies                        |
| System Health Panel        | Displays installation health                   |

## **25.2 Workspace behaviour**

The centre should support:

- Docked panels.
- Floating panels.
- Detached windows.
- Resizable views.
- Multi-monitor layouts.

Users should be able to monitor an installation while reviewing maintenance information.

Moving a panel must not change user permissions.

# **26. KivyMD Implementation Requirements**

## **26.1 Architectural separation**

KivyMD presents the maintenance environment.

The Django backend and deployment services coordinate authoritative maintenance operations.

The UI must not independently replace application binaries, run database migrations or modify runtime files.

## **26.2 Suggested architecture**

```
Doku Desktop Application
│
├── System Updates & Maintenance Centre
│   ├── Installation Overview
│   ├── Update Discovery
│   ├── Update Details
│   ├── Release Notes
│   ├── Compatibility Review
│   ├── Dependency Management
│   ├── Download Manager
│   ├── Package Verification
│   ├── Update Installation
│   ├── Maintenance Scheduling
│   ├── Database Migration Viewer
│   ├── Component Update Manager
│   ├── Failure Recovery
│   ├── Rollback Manager
│   ├── Maintenance History
│   ├── Policy Manager
│   └── System Health
│
├── Presentation Layer
│   ├── View Models
│   ├── Update State
│   ├── Download State
│   ├── Installation State
│   ├── Maintenance State
│   └── Recovery State
│
├── API Client Layer
│   ├── Update API Client
│   ├── Release API Client
│   ├── Package API Client
│   ├── Compatibility API Client
│   ├── Installation API Client
│   ├── Maintenance API Client
│   └── Health API Client
│
└── Local Django Backend
    ├── Update Orchestration
    ├── Release Management Integration
    ├── Package Verification
    ├── Dependency Resolution
    ├── Compatibility Checking
    ├── Deployment Coordination
    ├── Database Migration Coordination
    ├── Maintenance Scheduling
    ├── Rollback Coordination
    ├── Health Monitoring
    ├── Authority Integration
    └── Audit Integration
```

## **26.3 API endpoint proposals**

These endpoint groups are proposed and must be reconciled with the existing Doku V1 API specification.

```
/api/v1/system/installation/
/api/v1/system/health/

/api/v1/updates/check/
/api/v1/updates/available/
/api/v1/updates/{id}/
/api/v1/updates/{id}/review/
/api/v1/updates/{id}/approve/

/api/v1/update-packages/
/api/v1/update-packages/{id}/
/api/v1/update-packages/{id}/verify/
/api/v1/update-packages/{id}/download/

/api/v1/update-plans/
/api/v1/update-plans/{id}/
/api/v1/update-plans/{id}/compatibility/
/api/v1/update-plans/{id}/execute/

/api/v1/maintenance/schedules/
/api/v1/maintenance/schedules/{id}/
/api/v1/maintenance/operations/
/api/v1/maintenance/operations/{id}/

/api/v1/components/installed/
/api/v1/components/{id}/updates/
/api/v1/components/{id}/compatibility/

/api/v1/migrations/
/api/v1/migrations/{id}/
/api/v1/migrations/{id}/status/

/api/v1/rollback/operations/
/api/v1/rollback/operations/{id}/
/api/v1/rollback/operations/{id}/preview/

/api/v1/update-policies/
/api/v1/update-policies/{id}/
/api/v1/maintenance/history/
```

These are planning proposals, not approved API contracts.

## **26.4 Background execution**

Update and maintenance operations must run outside normal UI request processing.

The backend should support:

- Durable operation records.
- Persistent task state.
- Progress reporting.
- Checkpoints where appropriate.
- Controlled retries.
- Failure handling.
- Safe cancellation.
- Recovery after application restart.

## **26.5 Deployment safety**

The implementation should use the existing Doku deployment architecture.

Where a separate updater process or installation helper is required, it must have:

- A narrowly defined purpose.
- Authenticated instructions.
- Verified package inputs.
- Restricted filesystem access.
- Audit records.
- Safe recovery behaviour.

It must not become an unrestricted privileged command execution interface.

# **27. Suggested Data Concepts**

These are logical concepts, not a final database schema.

| Concept                  | Purpose                                    |
| ------------------------ | ------------------------------------------ |
| InstallationRecord       | Represents a Doku installation             |
| InstalledVersion         | Tracks installed release information       |
| UpdateRelease            | Represents an available release            |
| UpdatePackage            | Represents a downloadable package          |
| PackageVerification      | Records package trust and integrity checks |
| UpdatePlan               | Defines a proposed update set              |
| UpdateDependency         | Records update dependencies                |
| CompatibilityCheck       | Records compatibility results              |
| UpdateApproval           | Records update authorisation               |
| UpdateOperation          | Represents installation activity           |
| MaintenanceWindow        | Defines a maintenance period               |
| MaintenanceOperation     | Records maintenance work                   |
| DatabaseMigration        | Tracks schema changes                      |
| ComponentVersion         | Tracks installed component versions        |
| RollbackOperation        | Records a rollback                         |
| UpdatePolicy             | Defines update configuration               |
| MaintenanceReport        | Records operation results                  |
| InstallationHealthRecord | Records health assessments                 |

## **27.1 Data integrity requirements**

- Every update package must have a unique identifier.
- Package provenance must be recorded.
- Package verification results must be persistent.
- Installed versions must be traceable.
- Update plans must be versioned.
- Approvals must identify the authorised user.
- Installation operations must be auditable.
- Database migration state must be persistent.
- Rollback eligibility must be based on verified capabilities.
- Failed updates must not be represented as successfully installed.

# **28. Performance & Reliability**

## **28.1 Update discovery**

Update checking should not block the main application interface.

## **28.2 Download performance**

Downloads should support:

- Progress reporting.
- Safe interruption.
- Controlled retry.
- Approved caching.
- Integrity verification.

## **28.3 Installation performance**

Installation must run through the trusted deployment process.

The UI must remain responsive where the installation architecture permits it.

## **28.4 Recovery reliability**

The system must preserve enough operation state to identify:

- Which stage completed.
- Which stage failed.
- Whether services were stopped.
- Whether migrations were applied.
- Whether rollback is safe.
- Which recovery procedure is required.

## **28.5 Application restart**

The centre should recover the last known update operation state after an application restart.

# **29. Accessibility & Localisation**

The centre must follow Doku's accessibility and localisation specifications.

Requirements include:

- Keyboard navigation.
- Screen-reader-compatible controls.
- Accessible progress indicators.
- Clear maintenance warnings.
- Text scaling.
- High-contrast support.
- Localised dates and times.
- Understandable release summaries.

Technical information should be available without making ordinary business users interpret raw logs.

# **30. V1 Scope Definition**

V1 should provide reliable, controlled update management for the initial single-computer deployment.

## **30.1 V1 required capabilities**

| Capability                               | Priority |
| ---------------------------------------- | -------- |
| Installation overview                    | Required |
| Installed version display                | Required |
| Manual update check                      | Required |
| Official update source validation        | Required |
| Update availability list                 | Required |
| Release notes                            | Required |
| Package integrity verification           | Required |
| Package signature verification           | Required |
| Compatibility checks                     | Required |
| Update review                            | Required |
| Explicit installation approval           | Required |
| Backup safeguard integration             | Required |
| Controlled update installation           | Required |
| Installation progress                    | Required |
| Update history                           | Required |
| Installation result report               | Required |
| Basic maintenance scheduling             | Required |
| Basic installation health checks         | Required |
| Update failure diagnostics               | Required |
| Supported application rollback procedure | Required |
| Security and audit integration           | Required |

## **30.2 V1 basic capabilities**

| Capability                          | Priority |
| ----------------------------------- | -------- |
| Component update management         | Basic    |
| Offline update package import       | Basic    |
| Maintenance windows                 | Basic    |
| Database migration status           | Basic    |
| Update policy configuration         | Basic    |
| Maintenance reports                 | Basic    |
| Safe update cache management        | Basic    |
| Doku Assistant maintenance guidance | Basic    |

## **30.3 Deferred capabilities**

- Enterprise multi-branch update orchestration.
- Advanced update rings.
- Automated fleet-wide rollout.
- Multi-region deployment coordination.
- Advanced blue-green deployment.
- Complex distributed runtime updates.
- Automated enterprise rollback orchestration.
- Third-party component marketplace update governance.
- Advanced cloud infrastructure maintenance.

The architecture should preserve integration points for future capabilities.

# **31. Acceptance Criteria**

## **31.1 Update discovery**

- Users can view the installed Doku version.
- Users can check for updates.
- Available updates show version information.
- Release notes are accessible.
- Update sources are validated.
- Untrusted packages are rejected.

## **31.2 Compatibility and approval**

- Compatibility checks occur before installation.
- Dependency conflicts are identified.
- Backup prerequisites are enforced.
- Installation requires appropriate authority.
- The update plan is visible before execution.

## **31.3 Installation**

- Updates install through trusted deployment services.
- Installation progress is visible.
- Business operations are protected where possible.
- Database migrations are coordinated safely.
- Installation results are recorded.
- Failed updates are reported accurately.

## **31.4 Maintenance**

- Administrators can review maintenance windows.
- Affected components are identified.
- Maintenance notices are available.
- Safe cancellation rules are enforced.
- Maintenance history is available.

## **31.5 Recovery**

- Failed update recovery options are displayed.
- Rollback is offered only when supported.
- Database rollback limitations are explained.
- Recovery actions are permission-controlled.
- Update failures do not erase valid business data.

## **31.6 Security and audit**

- Package signatures are verified.
- Package integrity is checked.
- Update source trust is enforced.
- Credentials are protected.
- Sensitive operations are audited.
- Update policies cannot bypass mandatory security controls.

# **32. Proposed Design Decisions Register**

The following decisions are proposals introduced by this specification.

| ID       | Proposed decision                             | Recommendation   |
| -------- | --------------------------------------------- | ---------------- |
| SUMC-001 | Dedicated System Updates & Maintenance Centre | Adopt            |
| SUMC-002 | Manual update discovery                       | Adopt            |
| SUMC-003 | Trusted update sources only                   | Adopt            |
| SUMC-004 | Package signature and integrity verification  | Adopt            |
| SUMC-005 | Compatibility checks before installation      | Adopt            |
| SUMC-006 | Explicit update review and approval           | Adopt            |
| SUMC-007 | Backup safeguards for risky updates           | Adopt            |
| SUMC-008 | Controlled maintenance windows                | Adopt            |
| SUMC-009 | Component update management                   | Adopt            |
| SUMC-010 | Database migration visibility                 | Adopt            |
| SUMC-011 | Persistent update operation history           | Adopt            |
| SUMC-012 | Controlled rollback management                | Adopt            |
| SUMC-013 | Installation health monitoring                | Adopt            |
| SUMC-014 | Offline update package support                | Adopt            |
| SUMC-015 | Automatic update checking                     | Adopt            |
| SUMC-016 | Unrestricted automatic installation           | Reject           |
| SUMC-017 | Doku Assistant maintenance guidance           | Adopt            |
| SUMC-018 | Enterprise-wide update orchestration          | Future expansion |
| SUMC-019 | Advanced distributed deployment management    | Future expansion |
| SUMC-020 | Automated fleet-wide rollback                 | Future expansion |

# **33. Final Design Position**

The System Updates & Maintenance Centre is a foundational operational capability.

Doku must remain secure, reliable, compatible and maintainable as the platform evolves.

The centre connects:

- Release management.
- Update discovery.
- Package verification.
- Compatibility checking.
- Dependency management.
- Installation.
- Database migration.
- Maintenance scheduling.
- Failure recovery.
- Rollback.
- Installation health.
- Maintenance history.

Its most important responsibilities are:

1. Keep Doku installations maintainable.
2. Protect business information during updates.
3. Make update changes understandable.
4. Verify packages before installation.
5. Check compatibility before making changes.
6. Minimise business disruption.
7. Support controlled recovery.
8. Preserve a traceable maintenance history.

The centre must not treat an update as a simple file replacement. It is a controlled change to a business-critical software environment.

**Final design principle: Doku must be able to evolve without compromising the stability, security or continuity of the businesses that depend on it.**

**End of Document**

```
```