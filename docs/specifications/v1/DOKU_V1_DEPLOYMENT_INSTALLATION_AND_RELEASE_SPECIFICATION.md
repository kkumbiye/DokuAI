
# DOKU V1
# DEPLOYMENT, INSTALLATION AND RELEASE SPECIFICATION

Version: 1.0
Company: DokuAI
Product: Doku
Document Type: Deployment and Release Engineering Specification
Status: Foundational Engineering Design
Target Release: Doku Version 1.0

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. Deployment Objectives
3. V1 Deployment Strategy
4. Deployment Architecture
5. Supported Environments
6. Application Packaging
7. Installation Architecture
8. Installation Process
9. First-Time Setup
10. Application Configuration
11. Local Backend Deployment
12. Database Deployment
13. Data Storage Architecture
14. Security During Installation
15. Dependency Management
16. Printer and Peripheral Configuration
17. Application Startup and Shutdown
18. Backup and Restoration
19. Application Updates
20. Database Migration Management
21. Rollback and Recovery
22. Logging and Diagnostics
23. Release Management
24. Build and Distribution Pipeline
25. Pilot Deployment
26. Deployment Testing
27. Operational Maintenance
28. Versioning Strategy
29. Release Acceptance Criteria
30. Deployment Implementation Sequence
31. Future Deployment Expansion
32. Final Deployment Principles

---

# 1. INTRODUCTION

## 1.1 Purpose

This document defines how Doku Version 1 will be packaged, installed, configured, deployed, updated and maintained.

It establishes the deployment process from development to real business use.

## 1.2 Scope

This specification covers:

- Desktop packaging.
- Backend packaging.
- Installation.
- Initial configuration.
- Database creation.
- File storage.
- Security configuration.
- Hardware configuration.
- Backup and restoration.
- Software updates.
- Database migrations.
- Rollback.
- Release management.
- Pilot deployment.
- Operational maintenance.

## 1.3 Deployment Philosophy

Doku should be straightforward to install and operate.

The initial installation must not require the business owner to understand Python, Django, database administration or server management.

Technical complexity should be handled by Doku's installation and administration processes.

---

# 2. DEPLOYMENT OBJECTIVES

DEP-001: Provide a reliable installation process.

DEP-002: Minimise manual technical configuration.

DEP-003: Protect existing business data during updates.

DEP-004: Support local-first operation.

DEP-005: Provide predictable startup and shutdown.

DEP-006: Support secure application updates.

DEP-007: Provide backup and recovery.

DEP-008: Maintain installation diagnostics.

DEP-009: Separate application files from business data.

DEP-010: Provide a repeatable release process.

---

# 3. V1 DEPLOYMENT STRATEGY

## 3.1 Initial Deployment

The first release targets a single-computer business installation.

The computer runs:

- Doku Desktop.
- Local Django backend.
- Local database.
- Local file storage.
- Background services required by V1.

## 3.2 Deployment Stages

Stage 1: Developer installation.

Stage 2: Internal testing installation.

Stage 3: Controlled pilot installation.

Stage 4: Limited production release.

Stage 5: Wider V1 distribution.

## 3.3 Initial Operating System

Windows is the proposed first deployment target.

The exact supported Windows editions and minimum hardware requirements must be verified before release.

## 3.4 Deployment Simplicity

The business owner should be able to install and launch Doku without manually configuring a Python development environment.

---

# 4. DEPLOYMENT ARCHITECTURE

## 4.1 Single-Computer Architecture

User
 |
 v
Doku Desktop Application
 |
 v
Local Django Backend
 |
 v
Business Services
 |
 +------------------+
 |                  |
 v                  v
Database         File Storage
 |
 v
Backup System

## 4.2 Application Separation

The installation must distinguish:

1. Application binaries.
2. Application configuration.
3. Business database.
4. Business documents.
5. Logs.
6. Backups.
7. Temporary files.

These categories must not be mixed unnecessarily.

## 4.3 Local Service

The local Django backend operates as a controlled local service.

It must not be exposed publicly.

---

# 5. SUPPORTED ENVIRONMENTS

## 5.1 Initial Target

Windows desktop computer.

## 5.2 Hardware

Establish minimum and recommended requirements through actual performance testing.

Consider:

- CPU.
- RAM.
- Storage.
- Display resolution.
- Printer connections.
- Scanner connections.
- Available disk space.

## 5.3 Storage

SSD storage is recommended for better responsiveness and reliability.

## 5.4 Internet

Internet connectivity is optional for core local business operations.

Some AI capabilities, online integrations and updates may require internet access.

## 5.5 Compatibility Register

Maintain a register of tested operating systems, hardware configurations and supported peripherals.

---

# 6. APPLICATION PACKAGING

## 6.1 Packaging Objectives

The release package must contain everything required for the supported installation.

## 6.2 Packaging Components

- Doku Desktop.
- Local backend.
- Approved Python runtime or packaged executable environment.
- Required dependencies.
- Application resources.
- Configuration templates.
- Database migration files.
- Installation resources.
- Uninstallation resources.

## 6.3 Packaging Technology

Evaluate an appropriate Python desktop packaging solution.

Candidate technologies include PyInstaller and other maintained packaging approaches.

Selection must be based on:

- Kivy compatibility.
- Django backend compatibility.
- Windows support.
- Dependency handling.
- Build reproducibility.
- Update support.

## 6.4 Development Dependencies

Development-only dependencies must not be included in production packages.

## 6.5 Release Integrity

Every release package must have a recorded version and integrity information.

Signed releases should be implemented before general distribution.

---

# 7. INSTALLATION ARCHITECTURE

## 7.1 Installation Responsibilities

The installer must:

- Verify operating system compatibility.
- Check available disk space.
- Install application files.
- Create required directories.
- Configure application permissions.
- Register startup resources where needed.
- Prepare the local backend.
- Prepare the database.
- Create initial configuration.
- Provide installation results.

## 7.2 Installation Location

Application binaries should be installed in an appropriate protected application directory.

Business data must be stored separately in an application data directory.

## 7.3 Data Preservation

Uninstalling or updating Doku must not silently delete business data.

## 7.4 Installation Modes

V1 should provide:

- Standard installation.
- Controlled maintenance or repair installation.

Advanced custom deployment options may be introduced later.

---

# 8. INSTALLATION PROCESS

## 8.1 Installation Workflow

1. User obtains the official installer.
2. Installer verifies package integrity.
3. Installer checks compatibility.
4. User accepts the installation terms.
5. Installer selects or confirms installation location.
6. Application files are installed.
7. Data directories are created.
8. Local backend resources are prepared.
9. Database is initialised.
10. Configuration is created.
11. Installation is verified.
12. Doku is ready for first launch.

## 8.2 Installation Failure

If installation fails:

- Display a useful explanation.
- Preserve existing business data.
- Record diagnostic information.
- Avoid leaving an incomplete installation that appears operational.

## 8.3 Installation Logs

Maintain installation logs without exposing passwords, tokens or other secrets.

---

# 9. FIRST-TIME SETUP

## 9.1 Setup Wizard

The first launch should provide a guided setup process.

## 9.2 Setup Steps

1. Welcome to Doku.
2. Create or initialise the business environment.
3. Enter business information.
4. Select the Business Profile.
5. Create the primary administrator account.
6. Configure regional settings.
7. Configure currency.
8. Configure date and number formats.
9. Configure basic storage.
10. Configure printers where applicable.
11. Review security settings.
12. Complete setup.

## 9.3 Business Profile

The initial pilot should support the Stationery and Printing profile.

The architecture must allow additional profiles without requiring separate application installations.

## 9.4 Regional Configuration

Country-specific financial, tax and regulatory settings must be verified before activation.

Do not hardcode unverified assumptions about Papua New Guinea tax or financial requirements.

## 9.5 Administrator Account

The first administrator account must be securely established.

The installer must not create a publicly known default administrator password.

---

# 10. APPLICATION CONFIGURATION

## 10.1 Configuration Categories

- Application settings.
- Business settings.
- Database settings.
- Backend settings.
- Storage settings.
- Logging settings.
- Hardware settings.
- Integration settings.
- Security settings.

## 10.2 Configuration Storage

Configuration files must not contain plaintext passwords or long-lived secrets.

## 10.3 Configuration Validation

Validate required configuration before starting the backend.

## 10.4 Configuration Changes

Important configuration changes should be validated and audited.

## 10.5 Environment Separation

Development, testing and production configurations must remain separate.

---

# 11. LOCAL BACKEND DEPLOYMENT

## 11.1 Backend Responsibilities

The local backend provides:

- Authentication.
- API endpoints.
- Business logic.
- Data validation.
- Permissions.
- Database access.
- Background task coordination.

## 11.2 Startup

The desktop application should verify that the backend is ready before attempting protected operations.

## 11.3 Service Binding

For single-computer operation, the backend should bind to loopback only.

## 11.4 Production Configuration

Production deployment must use:

- DEBUG disabled.
- Approved host configuration.
- Secure secret management.
- Appropriate logging.
- Restricted local access.

## 11.5 Process Supervision

A controlled process supervisor should manage backend startup, shutdown and failure detection.

## 11.6 Service Recovery

The application should detect unexpected backend termination and provide a controlled recovery process.

---

# 12. DATABASE DEPLOYMENT

## 12.1 V1 Database

SQLite is appropriate for the initial single-computer deployment.

## 12.2 Database Initialisation

The installer or first-run setup should:

1. Create the database location.
2. Apply migrations.
3. Validate schema.
4. Initialise required configuration.
5. Verify database access.

## 12.3 Database Protection

Restrict database file access through operating system permissions.

## 12.4 Database Integrity

Provide integrity checks as part of maintenance and recovery procedures.

## 12.5 Future PostgreSQL

PostgreSQL will be introduced when multi-user or local-server deployment requires it.

The transition must be supported by a tested migration and data-transfer process.

---

# 13. DATA STORAGE ARCHITECTURE

## 13.1 Separation

Store business data independently from application binaries.

## 13.2 Data Categories

- Database.
- Uploaded documents.
- Generated PDFs.
- Images.
- Customer attachments.
- Printing resources.
- Business exports.
- Backups.
- Logs.

## 13.3 Directory Management

Use a consistent application data structure.

Example:

DokuData/
    database/
    documents/
    generated/
    assets/
    exports/
    backups/
    logs/
    temporary/

The actual installation path should be determined by the operating system and application configuration.

## 13.4 Storage Monitoring

Monitor available storage and notify administrators when space becomes limited.

## 13.5 Data Portability

Provide authorised export of business records and documents.

---

# 14. SECURITY DURING INSTALLATION

## 14.1 Installer Authenticity

Users should be able to obtain installers from trusted official distribution channels.

## 14.2 Package Integrity

Verify the release package before installation.

## 14.3 Permissions

Do not request administrator privileges unless required for a specific installation operation.

## 14.4 Credentials

Never include default production credentials in installer packages.

## 14.5 Local Network

Do not expose the backend to the local network by default.

## 14.6 Existing Data

Do not overwrite existing business databases during a normal installation or repair operation.

---

# 15. DEPENDENCY MANAGEMENT

## 15.1 Dependency Control

Production dependencies must be explicitly declared and pinned to tested versions.

## 15.2 Dependency Sources

Use trusted package repositories and controlled build environments.

## 15.3 Dependency Review

Review:

- Compatibility.
- Licence.
- Security advisories.
- Maintenance status.
- Transitive dependencies.

## 15.4 Reproducible Builds

Maintain build instructions and dependency lockfiles.

## 15.5 Build Records

Record the dependency versions used for every official release.

---

# 16. PRINTER AND PERIPHERAL CONFIGURATION

## 16.1 Device Discovery

Doku should discover available supported printers and scanners through operating system interfaces.

## 16.2 User Configuration

Users should be able to select:

- Default printer.
- Receipt printer.
- Document printer.
- Scanner.
- Relevant device settings.

## 16.3 Device Availability

Doku must handle unavailable devices gracefully.

## 16.4 Driver Management

Use supported operating system drivers.

Do not attempt to replace the operating system's complete printer and scanner driver infrastructure in V1.

## 16.5 Device Compatibility

Maintain tested device configurations.

---

# 17. APPLICATION STARTUP AND SHUTDOWN

## 17.1 Startup Sequence

1. Load application configuration.
2. Validate installation resources.
3. Start or connect to the local backend.
4. Verify backend health.
5. Initialise desktop services.
6. Load user session.
7. Display the application workspace.

## 17.2 Startup Failure

Display a useful diagnostic message and avoid leaving the application in a misleading partially operational state.

## 17.3 Shutdown Sequence

1. Stop accepting new operations.
2. Allow active transactions to finish where possible.
3. Save appropriate application state.
4. Stop background operations safely.
5. Close backend connections.
6. Shut down the local backend.
7. Close the desktop application.

## 17.4 Forced Shutdown

Interrupted operations must be recoverable or identifiable.

---

# 18. BACKUP AND RESTORATION

## 18.1 Backup Scope

Backups should include:

- Business database.
- Business documents.
- Important application configuration.
- Required supporting metadata.

## 18.2 Backup Process

1. Validate backup destination.
2. Prepare a consistent data snapshot.
3. Copy required records and documents.
4. Encrypt where configured.
5. Verify backup integrity.
6. Record backup completion.

## 18.3 Backup Destinations

Support appropriate local storage.

External storage and offsite backups may be supported as deployment capabilities mature.

## 18.4 Backup Schedule

Allow administrators to configure backup frequency.

## 18.5 Restore

Provide a controlled restoration procedure.

Restoration must not silently overwrite an active business environment.

## 18.6 Recovery Verification

Validate the restored database and important business records.

---

# 19. APPLICATION UPDATES

## 19.1 Update Objectives

Updates must improve Doku without putting business data at unnecessary risk.

## 19.2 Update Types

- Bug fixes.
- Security updates.
- Minor feature releases.
- Major releases.

## 19.3 Update Process

1. Detect available update.
2. Display release information.
3. Verify package authenticity.
4. Check compatibility.
5. Confirm sufficient storage.
6. Back up business data.
7. Apply application update.
8. Run required migrations.
9. Verify startup.
10. Record update result.

## 19.4 User Control

Updates should provide clear information about changes.

Automatic installation of significant updates should not occur without appropriate business controls.

## 19.5 Failed Update

Preserve the previous usable application state or provide a documented recovery procedure.

---

# 20. DATABASE MIGRATION MANAGEMENT

## 20.1 Migration Ownership

Django migrations manage schema evolution.

## 20.2 Migration Rules

- Review migrations.
- Test migrations against representative data.
- Preserve existing records.
- Avoid unnecessary destructive changes.
- Back up before risky migrations.

## 20.3 Migration Compatibility

The application must verify whether the database schema is compatible with the installed release.

## 20.4 Failed Migration

Stop the upgrade safely.

Do not continue operating with an unknown or partially migrated schema.

## 20.5 Data Migration

Data transformation must be tested independently from ordinary schema migration where appropriate.

---

# 21. ROLLBACK AND RECOVERY

## 21.1 Rollback Objectives

Recover from:

- Failed installation.
- Failed update.
- Failed migration.
- Corrupted application files.
- Database failure.

## 21.2 Application Rollback

Where practical, retain a previous application package until the new release is verified.

## 21.3 Database Rollback

Database rollback must use a tested backup or explicit reverse migration where safe.

Do not assume every database migration can be reversed.

## 21.4 Recovery Verification

After rollback, verify:

- Application startup.
- Database access.
- User authentication.
- Business records.
- Financial records.
- Inventory balances.
- File access.

---

# 22. LOGGING AND DIAGNOSTICS

## 22.1 Log Categories

- Installation.
- Application.
- Backend.
- Database.
- API.
- Background tasks.
- Update.
- Security.

## 22.2 Diagnostic Collection

Provide an authorised diagnostic export for troubleshooting.

## 22.3 Sensitive Information

Never include passwords, tokens or unnecessary private business data in diagnostic packages.

## 22.4 Log Rotation

Apply log rotation and retention limits.

## 22.5 User Visibility

Display meaningful errors to users without exposing internal technical details.

---

# 23. RELEASE MANAGEMENT

## 23.1 Release Types

Development release.

Internal testing release.

Pilot release.

Production release.

## 23.2 Release Requirements

Every release must have:

- Version identifier.
- Release notes.
- Build record.
- Dependency record.
- Test results.
- Known defect list.
- Installation instructions.
- Update instructions.
- Recovery instructions.

## 23.3 Release Approval

A production release must pass the established quality gates.

## 23.4 Release Distribution

Use controlled official distribution channels.

---

# 24. BUILD AND DISTRIBUTION PIPELINE

## 24.1 Build Stages

1. Source validation.
2. Dependency resolution.
3. Automated tests.
4. Security checks.
5. Production packaging.
6. Package verification.
7. Release signing.
8. Release archive.
9. Distribution preparation.

## 24.2 Build Environment

Builds should occur in controlled environments.

## 24.3 Build Reproducibility

Keep build instructions and relevant environment information.

## 24.4 Release Artifacts

Retain:

- Installer.
- Checksums.
- Signature information.
- Release notes.
- Build metadata.
- Test reports.

---

# 25. PILOT DEPLOYMENT

## 25.1 Pilot Objective

Validate the complete installation and operation of Doku in a real stationery and printing business.

## 25.2 Pilot Preparation

- Verify computer compatibility.
- Verify printer and scanner compatibility.
- Confirm available storage.
- Prepare installation package.
- Prepare backup destination.
- Prepare user training.
- Prepare recovery instructions.

## 25.3 Installation

Record:

- Installation date.
- Doku version.
- Operating system.
- Hardware configuration.
- Database configuration.
- Peripheral configuration.
- Initial setup results.

## 25.4 Pilot Operation

Observe real business workflows.

Record problems and improvement opportunities.

## 25.5 Pilot Recovery

Test backup and restoration in a controlled manner without risking active business data.

## 25.6 Pilot Completion

Prepare a deployment assessment before wider distribution.

---

# 26. DEPLOYMENT TESTING

Test the following:

- Fresh installation.
- Installation with existing data.
- Repair installation.
- First-time setup.
- Application startup.
- Backend startup.
- Database initialisation.
- Printer configuration.
- Backup.
- Restoration.
- Application update.
- Database migration.
- Failed update recovery.
- Uninstallation.
- Data preservation.

---

# 27. OPERATIONAL MAINTENANCE

## 27.1 Maintenance Activities

- Review application updates.
- Check available storage.
- Verify backups.
- Review important errors.
- Check database integrity.
- Review security alerts.
- Verify peripheral operation.

## 27.2 Maintenance Centre

Future Doku releases should provide a central maintenance interface for these activities.

## 27.3 Maintenance Records

Important maintenance operations should be recorded.

## 27.4 Support

Provide a practical support process for installation and operational issues.

---

# 28. VERSIONING STRATEGY

## 28.1 Semantic Versioning

Use:

MAJOR.MINOR.PATCH

Example:

1.0.0

## 28.2 Version Meaning

MAJOR:
Significant architectural or compatibility changes.

MINOR:
New functionality that maintains intended compatibility.

PATCH:
Bug fixes and compatible improvements.

## 28.3 Component Versions

Future independently versioned components must declare compatible Doku platform and SDK versions.

## 28.4 Database Schema Version

Maintain explicit database migration history.

---

# 29. RELEASE ACCEPTANCE CRITERIA

Doku V1 deployment is acceptable when:

1. The application can be installed on a supported clean computer.
2. Installation does not require a development environment.
3. First-time setup completes successfully.
4. The local backend starts reliably.
5. The database initialises correctly.
6. Business data is stored separately from application binaries.
7. The backend is not publicly exposed.
8. User credentials are not stored in plaintext.
9. Printing workflows work with supported devices.
10. Backups can be created.
11. Backups can be restored.
12. Updates preserve business data.
13. Migration procedures are tested.
14. Failed updates have a recovery procedure.
15. Release records are maintained.
16. Pilot deployment results are documented.

---

# 30. DEPLOYMENT IMPLEMENTATION SEQUENCE

Phase 1:
Establish development and test environments.

Phase 2:
Create the desktop and backend packaging strategy.

Phase 3:
Implement application data directories.

Phase 4:
Implement local backend startup and shutdown.

Phase 5:
Implement database initialisation.

Phase 6:
Create the installation and first-run setup process.

Phase 7:
Implement backup and restoration.

Phase 8:
Implement update and migration procedures.

Phase 9:
Create release build automation.

Phase 10:
Conduct controlled pilot deployment.

---

# 31. FUTURE DEPLOYMENT EXPANSION

Future deployment models may include:

## Local Business Server

A dedicated computer hosts Doku services for multiple computers within a business.

## Doku Cloud

Businesses use hosted Doku infrastructure.

## Hybrid Deployment

Local operations continue while approved services communicate with cloud infrastructure.

## Multi-Branch Deployment

Multiple business locations operate through controlled synchronisation.

## Enterprise Deployment

Larger organisations receive advanced administration, deployment and maintenance capabilities.

These models must build on the same security and deployment foundations.

---

# 32. FINAL DEPLOYMENT PRINCIPLES

Doku must be easy to install, safe to update and practical to maintain.

Business data must remain protected throughout installation, operation, upgrades and recovery.

Application files and business records must remain separate.

No update should casually put business continuity at risk.

A deployment is successful only when the business can reliably operate Doku and recover from foreseeable failures.

**Doku must be engineered for the realities of business operations, not only the convenience of developers.**

---

END OF DOCUMENT

DOKUAI
DOKU V1 DEPLOYMENT, INSTALLATION AND RELEASE SPECIFICATION
