
# DOKU V1
# BUILD, PACKAGING AND INSTALLER IMPLEMENTATION SPECIFICATION

Version: 1.0
Status: Baseline Implementation Specification
Company: DokuAI
Product: Doku
Release: V1.0

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. Objectives
3. Packaging Architecture
4. Application Deployment Model
5. Build Environment
6. Build Outputs
7. Desktop Application Packaging
8. Django Backend Packaging
9. Local Service Management
10. Application Directory Structure
11. Database and Business Data Preservation
12. Installer Design
13. First-Time Installation
14. First-Run Configuration
15. Application Startup
16. Application Shutdown
17. Application Updates
18. Database Migration During Updates
19. Rollback and Recovery
20. Uninstallation
21. Application Security
22. Printing and Peripheral Integration
23. Logging and Diagnostics
24. Release Engineering
25. Build Verification
26. Installation Testing
27. Release Acceptance Criteria
28. Implementation Roadmap

---

# 1. INTRODUCTION

Doku V1 is developed using Python, KivyMD and Django.

During development, these technologies are operated through a Python development environment.

Customers must not need to install Python, Django, KivyMD or development tools manually.

Doku must be distributed as a packaged desktop product.

The installer must prepare the application, establish its local environment and provide a straightforward first-run experience.

## 1.1 Purpose

This document defines:

- Desktop application packaging.
- Backend packaging.
- Local backend execution.
- Installation directories.
- Database storage.
- First-time setup.
- Installer behaviour.
- Application updates.
- Database migrations.
- Rollback.
- Uninstallation.
- Release verification.

## 1.2 Scope

The initial specification targets a single-computer Windows installation.

The architecture must preserve future support for:

- Multi-computer local network deployments.
- PostgreSQL.
- Centralised business installations.
- Hybrid deployments.
- Cloud-connected Doku services.
- Additional operating systems.

## 1.3 Relationship to Other Specifications

This document complements:

- DOKU_V1_PROJECT_STRUCTURE_AND_CODEBASE_ARCHITECTURE.md
- DOKU_V1_DESKTOP_APPLICATION_ARCHITECTURE.md
- DOKU_V1_DATABASE_DESIGN_SPECIFICATION.md
- DOKU_V1_API_SPECIFICATION.md
- DOKU_V1_SECURITY_IMPLEMENTATION_SPECIFICATION.md
- DOKU_V1_DEPLOYMENT_INSTALLATION_AND_RELEASE_SPECIFICATION.md
- DOKU_V1_DEVELOPER_SETUP_AND_ENVIRONMENT_CONFIGURATION_GUIDE.md

---

# 2. OBJECTIVES

The installer and packaging system must satisfy the following objectives.

## 2.1 Simple Installation

A customer should be able to:

1. Obtain the Doku installer.
2. Run the installer.
3. Accept the licence and installation options.
4. Complete installation.
5. Launch Doku.
6. Complete first-time business setup.

## 2.2 Self-Contained Runtime

The installation must include the required runtime dependencies.

Customers should not need to:

- Install Python.
- Create virtual environments.
- Install Django.
- Install KivyMD.
- Run database migrations manually.
- Start Django from a terminal.

## 2.3 Data Preservation

Application updates and uninstallation must not silently delete business records.

The application must distinguish between:

- Application binaries.
- Configuration.
- Business data.
- Database files.
- Backups.
- Logs.
- Temporary files.

## 2.4 Controlled Updates

Updates must be authenticated, validated and recoverable.

## 2.5 Security

The installer must not:

- Expose the local backend unnecessarily.
- Embed private signing keys.
- Disable operating-system security features.
- Execute untrusted packages.
- Overwrite customer business data without explicit authorisation.

---

# 3. PACKAGING ARCHITECTURE

## 3.1 Overall Model

Doku V1 is distributed as one customer-facing desktop product.

Internally, it contains two principal application processes:

1. Doku Desktop.
2. Doku Local Backend.

The desktop is responsible for the user interface.

The backend is responsible for business logic, API operations and database access.

## 3.2 Logical Architecture

Doku Installer
      |
      v
Doku Installation
      |
      +-----------------------------+
      |                             |
      v                             v
Doku Desktop                  Doku Local Backend
      |                             |
      |                             v
      +----------------------> Django REST API
                                    |
                                    v
                              Domain Services
                                    |
                                    v
                                Database

The two processes must communicate through the documented local API.

## 3.3 Packaging Principle

The customer receives one coherent application.

The internal architecture remains modular.

The packaging process must not merge desktop presentation logic and backend business logic into one unrestricted application layer.

## 3.4 Initial Deployment

The first deployment target is:

- One Windows computer.
- One local Doku installation.
- Local database.
- Local backend.
- Desktop interface.
- Local backups.

Networked multi-user operation is a later deployment stage.

---

# 4. APPLICATION DEPLOYMENT MODEL

## 4.1 Installation Types

Doku should support these deployment categories over time.

### Type A — Single-Computer Installation

One computer runs:

- Desktop application.
- Local backend.
- Local database.
- Local services.

This is the initial V1 target.

### Type B — Local Network Installation

One computer or server hosts:

- Backend.
- PostgreSQL database.
- Shared business services.

Other computers run desktop clients.

### Type C — Hybrid Installation

Local Doku operates essential business functions.

Approved services connect to DokuAI infrastructure.

Private customer business data remains protected under the established privacy architecture.

### Type D — Cloud Deployment

Future cloud deployment may host selected Doku services and business environments.

This is outside the initial installer scope.

## 4.2 Deployment Independence

The desktop application should not assume that the backend is permanently hosted on the same computer.

The API endpoint must be configurable through controlled deployment configuration.

For the initial installation, it defaults to the local backend.

---

# 5. BUILD ENVIRONMENT

## 5.1 Dedicated Build Environment

Production builds must be generated from a controlled build environment.

The build environment must be separate from everyday development environments.

## 5.2 Build Inputs

A release build requires:

- Approved source code revision.
- Python version specification.
- Locked dependencies.
- Application resources.
- Build configuration.
- Version metadata.
- Package manifest.
- Signing configuration.
- Release notes.

## 5.3 Build Reproducibility

A release must be traceable to:

- Source control commit.
- Build environment.
- Dependency lock file.
- Build date.
- Application version.
- Build identifier.

## 5.4 Candidate Packaging Tools

The packaging system should evaluate established Python packaging tools.

Potential candidates include:

- PyInstaller.
- Briefcase.
- Other maintained Python application packaging solutions.

The final tool must be selected after testing:

- Kivy compatibility.
- KivyMD compatibility.
- Django runtime packaging.
- Native dependencies.
- Windows permissions.
- Antivirus false positives.
- Installer integration.
- Update behaviour.

Do not assume a packaging tool works correctly merely because it can package a simple Python application.

## 5.5 Build Isolation

Builds must run in a clean environment using pinned dependencies.

Do not package directly from an uncontrolled developer computer.

---

# 6. BUILD OUTPUTS

## 6.1 Required Outputs

A release build should produce:

1. Desktop application package.
2. Backend runtime package.
3. Required resources.
4. Installation metadata.
5. Installer.
6. Release manifest.
7. Checksums.
8. Release notes.

## 6.2 Suggested Build Structure

release/
|
+-- Doku-1.0.0-Setup.exe
|
+-- manifests/
|   +-- release-manifest.json
|
+-- checksums/
|   +-- SHA256SUMS.txt
|
+-- documentation/
    +-- RELEASE_NOTES.md

The installer is the primary customer-facing distribution.

Internal packages may be retained for diagnostics and controlled deployment.

## 6.3 Release Manifest

The manifest should record:

- Product name.
- Product version.
- Build identifier.
- Supported operating systems.
- Architecture.
- Minimum requirements.
- Required runtime components.
- Database migration version.
- Package checksums.
- Release signing information.

## 6.4 Versioning

Use semantic versioning where suitable.

Example:

1.0.0

- Major: major compatibility or product changes.
- Minor: new functionality.
- Patch: corrections and compatible improvements.

Pre-release versions may use identifiers such as:

1.0.0-alpha.1
1.0.0-beta.1
1.0.0-rc.1

---

# 7. DESKTOP APPLICATION PACKAGING

## 7.1 Purpose

The KivyMD desktop application must be packaged into an executable application.

The customer should launch Doku through a desktop shortcut or Start Menu entry.

## 7.2 Desktop Package Contents

The package must include:

- Python runtime components required by the build.
- Kivy.
- KivyMD.
- Desktop application modules.
- UI resources.
- Icons.
- Fonts where licensed.
- Images and templates.
- Required native libraries.
- Application metadata.

## 7.3 Entry Point

The desktop executable must start the application bootstrap process.

The bootstrap process must:

1. Load application configuration.
2. Locate the installation.
3. Locate the application data directory.
4. Check the local backend.
5. Start or connect to the backend.
6. Wait for readiness.
7. Launch the main application shell.

## 7.4 Desktop Configuration

The desktop application must not contain hard-coded assumptions about:

- Database location.
- Customer business identity.
- User identity.
- Installation directory.
- Backend port.
- Backup location.

These values must be controlled through configuration and validated services.

## 7.5 Resource Management

Application resources must be loaded through a controlled resource manager.

Avoid depending on the current working directory.

Packaged applications often run with a different working directory from the source project.

---

# 8. DJANGO BACKEND PACKAGING

## 8.1 Purpose

The Django backend must operate as a managed local service.

Customers should not need to launch Django manually.

## 8.2 Backend Package Contents

The backend package must include:

- Python runtime dependencies.
- Django.
- Django REST Framework.
- Backend application modules.
- API configuration.
- Database integration.
- Migration files.
- Logging configuration.
- Required static or application resources.

## 8.3 Backend Entry Point

The packaged backend must have a controlled startup entry point.

It should:

1. Load secure configuration.
2. Validate application paths.
3. Initialise logging.
4. Validate database access.
5. Apply approved migration procedures.
6. Start the selected application server.
7. Report readiness.
8. Monitor shutdown signals.

## 8.4 Production Server

Django's development server must not be used as the production service.

The release architecture must select and validate a suitable production-capable WSGI or ASGI server for the Windows deployment model.

The selected server must be tested with the packaged application.

## 8.5 Backend Port

The initial backend should bind to loopback.

Example:

127.0.0.1

The port should be configurable.

The service must detect port conflicts and report a useful error.

It must not silently bind to a public network interface.

---

# 9. LOCAL SERVICE MANAGEMENT

## 9.1 Service Manager

Doku requires a local service management layer.

Its responsibility is to coordinate the backend process and desktop application.

## 9.2 Responsibilities

The service manager must:

- Start the backend.
- Check backend readiness.
- Detect unexpected termination.
- Report service errors.
- Shut down the backend safely.
- Prevent duplicate startup where practical.
- Coordinate application shutdown.

## 9.3 Process Ownership

The service manager must distinguish:

- Backend processes started by Doku.
- Other unrelated processes.
- Another existing Doku instance.

It must never terminate arbitrary processes merely because they use a configured port.

## 9.4 Readiness Check

A backend readiness endpoint should report whether the service can accept requests.

Example:

GET /api/v1/system/health/

The response should distinguish appropriate states, such as:

- Starting.
- Ready.
- Degraded.
- Unavailable.

Do not expose sensitive diagnostic information through a public-facing health endpoint.

## 9.5 Service Recovery

If the backend unexpectedly stops:

1. Detect the failure.
2. Record the event.
3. Notify the desktop application.
4. Attempt a controlled restart if safe.
5. Preserve recoverable operations.
6. Inform the user if manual intervention is required.

Repeated restart failures must not create an infinite restart loop.

---

# 10. APPLICATION DIRECTORY STRUCTURE

## 10.1 Directory Separation

Doku must separate program files from business data.

This is essential for safe updates and uninstallation.

## 10.2 Suggested Windows Directories

Application binaries:

C:\Program Files\DokuAI\Doku\

Application-wide data:

C:\ProgramData\DokuAI\Doku\

User-specific data:

%LOCALAPPDATA%\DokuAI\Doku\

User configuration:

%APPDATA%\DokuAI\Doku\

The exact arrangement must be validated against Windows permissions and the final installation model.

## 10.3 Application Directory

Contains:

- Executables.
- Runtime libraries.
- Application modules.
- Shared resources.
- Version metadata.

Normal users should not need write permission to application binaries.

## 10.4 Business Data Directory

Contains:

- Database.
- Business records.
- Uploaded documents.
- Business configuration.
- Generated files.
- Local operational state.

The database must be stored in an appropriate protected data directory.

## 10.5 Backup Directory

Backups should be stored separately from the primary database.

Where possible, support a user-selected external backup destination.

A backup stored only beside the database does not adequately protect against computer failure or storage-device loss.

## 10.6 Log Directory

Application and backend logs must be stored in controlled locations.

Logs must not expose sensitive business information.

---

# 11. DATABASE AND BUSINESS DATA PRESERVATION

## 11.1 Data Ownership

Business data belongs to the business operating Doku.

The installer must not treat business data as disposable application files.

## 11.2 Data Preservation Rules

An update must not:

- Delete the database.
- Replace the database with a blank database.
- Remove customer records.
- Reset stock balances.
- Delete financial history.
- Remove printing job history.
- Overwrite uploaded customer documents.

## 11.3 Database Initialisation

A new installation may create an empty database.

An existing installation must detect its current database and preserve it.

## 11.4 Database Backups

Before a database migration:

1. Stop conflicting database operations.
2. Create a consistent backup.
3. Verify the backup file exists.
4. Record the backup identifier.
5. Perform the migration.
6. Verify database integrity.
7. Record migration completion.

## 11.5 SQLite Backup

SQLite backup procedures must use a method that produces a consistent backup.

Do not rely on copying a live database file without considering active transactions and journal or WAL files.

## 11.6 Recovery

If an update fails:

- Preserve the original database.
- Retain the pre-update backup.
- Record the failure.
- Prevent further unsafe writes.
- Provide a controlled recovery process.

## 11.7 Data Migration

Database migrations must be versioned and tested.

Do not use installer scripts to make undocumented direct database modifications.

---

# 12. INSTALLER DESIGN

## 12.1 Installer Responsibilities

The installer must:

1. Check system compatibility.
2. Display installation information.
3. Present the licence.
4. Allow an installation location to be selected where supported.
5. Install application files.
6. Establish required directories.
7. Configure shortcuts.
8. Register application metadata.
9. Prepare first-run configuration.
10. Complete installation.

## 12.2 Installer Technology

Select a maintained Windows installer technology after testing the packaging workflow.

Candidates may include:

- Inno Setup.
- WiX Toolset.
- Other maintained Windows installer solutions.

The selected tool must support the required installation, upgrade, signing and uninstallation behaviour.

## 12.3 Installation Permissions

The installer should request elevated privileges only when required.

It must not require unnecessary administrator access for normal Doku operations.

## 12.4 Installation Options

Potential options:

- Installation directory.
- Desktop shortcut.
- Start Menu shortcut.
- Launch Doku after installation.

Avoid overwhelming customers with advanced technical settings.

## 12.5 Installation Failure

If installation fails:

- Report the failed stage.
- Preserve existing business data.
- Avoid leaving partially configured services running.
- Provide diagnostic logs.
- Allow safe retry.

---

# 13. FIRST-TIME INSTALLATION

## 13.1 Installation Experience

The customer should see a simple guided installation.

Suggested sequence:

Welcome
   |
   v
Licence Agreement
   |
   v
Installation Location
   |
   v
Installation Progress
   |
   v
Installation Complete
   |
   v
Launch Doku

## 13.2 First Installation Checks

The installer should check:

- Operating system compatibility.
- Available storage.
- Required permissions.
- Existing Doku installation.
- Required runtime files.
- Installation directory accessibility.

## 13.3 Existing Installation Detection

If Doku is already installed:

- Identify the installed version.
- Determine whether the new installer is an upgrade.
- Check compatibility.
- Preserve existing configuration.
- Protect the business database.

A downgrade must not be performed automatically.

## 13.4 Interrupted Installation

If installation is interrupted:

- Do not delete business data.
- Record incomplete installation state.
- Allow safe recovery or retry.
- Avoid launching an incomplete application.

---

# 14. FIRST-RUN CONFIGURATION

## 14.1 Purpose

The first-run experience prepares Doku for actual business use.

## 14.2 Initial Sequence

1. Start Doku.
2. Start local backend.
3. Initialise database.
4. Display welcome screen.
5. Create initial business owner account.
6. Establish business identity.
7. Select business profile.
8. Configure initial business settings.
9. Configure local printing options where applicable.
10. Complete setup.
11. Open Command Centre.

## 14.3 Business Profile

The first V1 profile should support Stationery and Printing businesses.

The profile determines the initial modules and workflows.

It must not permanently restrict future configuration.

## 14.4 Initial Owner Account

The first owner account must be securely established.

The setup process must not use a universal default administrator password.

## 14.5 Setup Completion

The system should record:

- Setup completion status.
- Initial business configuration.
- Initial owner identity.
- Application version.
- Database schema version.

---

# 15. APPLICATION STARTUP

## 15.1 Startup Sequence

Doku startup should follow:

User launches Doku
        |
        v
Desktop bootstrap
        |
        v
Load configuration
        |
        v
Check local backend
        |
        +---- Backend unavailable
        |          |
        |          v
        |     Start backend
        |          |
        |          v
        |     Wait for readiness
        |
        v
Authenticate
        |
        v
Load business context
        |
        v
Load Command Centre

## 15.2 Startup Failure

If the backend cannot start:

- Display a clear error.
- Provide a diagnostic reference.
- Preserve the database.
- Offer a safe retry.
- Avoid displaying a blank or misleading workspace.

## 15.3 Multiple Instances

Doku should prevent accidental duplicate application instances where appropriate.

The backend should also protect against conflicting startup attempts.

---

# 16. APPLICATION SHUTDOWN

## 16.1 Normal Shutdown

The desktop application should:

1. Stop accepting new user actions.
2. Save permitted local UI state.
3. Finish or safely cancel background UI operations.
4. Close API connections.
5. Request backend shutdown if it owns that process.
6. Close the application.

## 16.2 Backend Shutdown

The backend must:

- Stop accepting new requests.
- Finish safe in-progress operations.
- Commit or roll back transactions correctly.
- Close database connections.
- Flush logs.
- Exit cleanly.

## 16.3 Unexpected Shutdown

The system must support recovery from:

- Power loss.
- Application crash.
- Backend crash.
- Operating-system restart.
- Forced termination.

Financial and inventory operations must rely on database transaction integrity, not assumptions about a clean shutdown.

---

# 17. APPLICATION UPDATES

## 17.1 Update Objectives

Doku updates must be:

- Authenticated.
- Integrity-checked.
- Versioned.
- Compatible.
- Recoverable.
- Data-preserving.

## 17.2 Update Types

### Patch Update

Corrects defects and security problems.

### Minor Update

Introduces compatible functionality.

### Major Update

May introduce substantial changes and migration requirements.

## 17.3 Update Sources

Future update delivery may use:

- DokuAI-managed distribution.
- Approved offline installation packages.
- Controlled enterprise distribution.

The initial V1 release may use manually distributed signed installers.

## 17.4 Update Verification

Before installation, verify:

- Package authenticity.
- Digital signature where available.
- Checksum.
- Product identity.
- Version.
- Supported upgrade path.

A checksum alone does not prove who produced a package. Authenticity must be established through a trusted signing or distribution mechanism.

## 17.5 Update Process

1. Detect available update.
2. Display release information.
3. Obtain appropriate approval.
4. Verify the package.
5. Check compatibility.
6. Prepare backup.
7. Stop conflicting processes.
8. Install application files.
9. Apply approved migrations.
10. Verify installation.
11. Restart Doku.
12. Record update completion.

## 17.6 User Control

Updates must not silently perform destructive database changes.

Major updates should provide clear information about:

- Changes.
- Compatibility.
- Backup requirements.
- Expected interruption.
- Recovery options.

---

# 18. DATABASE MIGRATION DURING UPDATES

## 18.1 Migration Authority

Database migrations must be performed by the backend's controlled migration system.

The installer must not independently modify business tables.

## 18.2 Migration Sequence

Before migration:

- Verify database accessibility.
- Check application compatibility.
- Create backup.
- Verify available storage.
- Record current schema version.

During migration:

- Execute approved migrations.
- Record progress.
- Handle failure safely.

After migration:

- Verify schema state.
- Run integrity checks.
- Confirm backend startup.
- Confirm critical workflows.

## 18.3 Migration Compatibility

For complex changes, consider an expand-and-contract approach.

Example:

1. Add a new compatible database field.
2. Update application logic.
3. Migrate existing records.
4. Verify results.
5. Remove obsolete structures only in a later approved release.

## 18.4 Failed Migration

A failed migration must not be treated as a successful update.

The system must stop unsafe operation and follow the documented recovery procedure.

## 18.5 Rollback Limitations

Application binary rollback does not automatically reverse database changes.

A database restore may be necessary.

Before restoring, determine whether new business transactions were recorded after the backup. Never silently discard those transactions.

---

# 19. ROLLBACK AND RECOVERY

## 19.1 Rollback Objectives

Provide a safe route to recover from failed upgrades.

## 19.2 Recovery Components

- Previous application package.
- Pre-update database backup.
- Configuration backup.
- Migration history.
- Update logs.
- Recovery instructions.

## 19.3 Recovery Procedure

1. Stop Doku.
2. Preserve the current database and logs.
3. Identify the failed update stage.
4. Determine whether the schema changed.
5. Validate the pre-update backup.
6. Select the appropriate recovery strategy.
7. Restore or repair data under controlled conditions.
8. Reinstall a compatible application version.
9. Verify core workflows.
10. Record the recovery event.

## 19.4 Important Rule

Do not automatically restore an old backup if the business has already created new transactions after the backup.

That could destroy legitimate business records.

Recovery must account for the actual transaction history.

---

# 20. UNINSTALLATION

## 20.1 Uninstallation Objectives

Uninstalling Doku must remove application software without silently deleting business records.

## 20.2 Default Behaviour

The uninstaller should remove:

- Application binaries.
- Shortcuts.
- Installer-created registrations.
- No-longer-required runtime files.

It should preserve:

- Business database.
- Customer records.
- Sales history.
- Financial records.
- Inventory history.
- Printing job records.
- Uploaded documents.
- Backups.

## 20.3 Data Removal

Business data removal must be a separate, explicit and clearly explained operation.

It must require deliberate user confirmation.

Where appropriate, provide an export or backup opportunity first.

## 20.4 Shared Data

If multiple user accounts or services depend on shared application data, the uninstaller must not remove it without verifying ownership and impact.

---

# 21. APPLICATION SECURITY

## 21.1 Package Integrity

Release packages should be digitally signed using an appropriately protected code-signing identity.

Private signing keys must not be included in the repository or installer.

## 21.2 Installation Permissions

Use least privilege.

Do not run the entire application with administrator privileges simply because the installer needed elevation.

## 21.3 Local Backend Security

The backend must:

- Bind to loopback for single-computer deployment.
- Enforce authentication.
- Enforce permissions.
- Validate requests.
- Protect secrets.
- Restrict administrative endpoints.
- Avoid exposing debug information.

## 21.4 File Permissions

Business data directories must have suitable access controls.

Application binaries should not be writable by ordinary users where unnecessary.

## 21.5 Update Security

Updates must be verified before execution.

Do not download and execute arbitrary update files.

## 21.6 Supply Chain

Maintain:

- Dependency inventory.
- Package provenance.
- Licence records.
- Vulnerability review.
- Build provenance.
- Release signatures.

---

# 22. PRINTING AND PERIPHERAL INTEGRATION

## 22.1 Printer Support

Doku V1 must integrate with printers through supported operating-system interfaces.

The installer should not assume that every printer model is compatible.

## 22.2 Printer Discovery

Printer configuration should occur through Doku's device and printing interfaces.

The installer may provide initial diagnostic checks but should not automatically install unknown printer drivers.

## 22.3 Scanner Support

Scanner integration should be tested against supported Windows scanning interfaces and devices.

## 22.4 Peripheral Failure

If a printer or scanner is unavailable:

- Doku should still start.
- Business records must remain accessible.
- The user should receive a useful diagnostic message.
- Printing and scanning features should report their unavailable state.

## 22.5 Hardware Compatibility Record

Maintain a tested hardware compatibility list.

Record:

- Device model.
- Connection type.
- Driver version.
- Windows version.
- Supported operations.
- Known limitations.

---

# 23. LOGGING AND DIAGNOSTICS

## 23.1 Installation Logs

The installer should record:

- Installation start.
- Selected directory.
- Compatibility checks.
- Installation stages.
- Failure details.
- Completion status.

## 23.2 Application Logs

Doku should record appropriate application and backend diagnostics.

## 23.3 Diagnostic Package

A future support function may prepare a diagnostic package containing:

- Application version.
- Operating-system version.
- Backend status.
- Database schema version.
- Relevant error logs.
- Hardware compatibility information.

The user must be informed about the contents before sharing the package.

Private business records, passwords and tokens must not be included.

---

# 24. RELEASE ENGINEERING

## 24.1 Release Stages

The release process should use:

Development
    |
    v
Internal Build
    |
    v
Automated Testing
    |
    v
Installation Testing
    |
    v
Release Candidate
    |
    v
Pilot Deployment
    |
    v
Approved Release
    |
    v
Distribution

## 24.2 Release Candidate

A release candidate must:

- Pass required automated tests.
- Pass installation tests.
- Pass update tests.
- Pass recovery tests.
- Pass security checks.
- Have approved release notes.

## 24.3 Release Notes

Each release should document:

- Version.
- Release date.
- New functionality.
- Defect corrections.
- Security changes.
- Database changes.
- Known limitations.
- Upgrade requirements.

## 24.4 Release Archive

DokuAI should retain approved release artifacts and their associated build records.

---

# 25. BUILD VERIFICATION

## 25.1 Clean Build Test

A release must be tested in a clean environment.

It must not depend on packages accidentally installed on the developer's computer.

## 25.2 Runtime Verification

Verify:

- Desktop launches.
- Backend starts.
- API responds.
- Database opens.
- Authentication works.
- Business modules load.
- Application shuts down safely.

## 25.3 File Verification

Check:

- Required resources exist.
- Configuration templates exist.
- Migration files are included.
- Package versions are correct.
- No development secrets are present.

## 25.4 Performance Verification

Measure:

- Installation time.
- Startup time.
- Backend readiness time.
- Memory usage.
- Disk usage.
- Shutdown time.

Set numerical release targets only after baseline measurements on representative hardware.

---

# 26. INSTALLATION TESTING

## 26.1 Required Test Scenarios

Test at least:

1. Fresh installation.
2. Existing installation detection.
3. Installation to a custom directory.
4. First-run setup.
5. Application startup.
6. Backend startup failure.
7. Port conflict.
8. Normal shutdown.
9. Forced application termination.
10. Computer restart.
11. Patch update.
12. Minor update.
13. Failed update.
14. Database migration failure.
15. Recovery from backup.
16. Uninstallation.
17. Reinstallation with preserved business data.
18. Peripheral unavailable.
19. Insufficient disk space.
20. Restricted user permissions.

## 26.2 Data Preservation Tests

Create test business data before an update.

Verify after updating:

- Products remain.
- Customers remain.
- Sales remain.
- Financial history remains.
- Stock records remain.
- Printing jobs remain.
- Uploaded documents remain.

Repeat the verification after uninstallation and reinstallation.

## 26.3 Security Tests

Verify:

- No exposed backend network listener.
- No embedded secrets.
- No unsigned or tampered package accepted.
- No unauthorised database modification.
- No unintended privilege escalation.
- No destructive default uninstallation.

---

# 27. RELEASE ACCEPTANCE CRITERIA

Doku V1 packaging is acceptable when:

## Installation

- Installer executes successfully.
- Application files are installed correctly.
- Required directories are created.
- Shortcuts work.
- First-run setup launches.

## Runtime

- Desktop launches.
- Backend starts automatically.
- Backend readiness is verified.
- API communication works.
- Application closes safely.

## Data

- Database is created correctly.
- Business data is stored separately from binaries.
- Backups can be created and restored.
- Updates preserve existing data.
- Uninstallation preserves business data by default.

## Security

- Packages are verified.
- Secrets are protected.
- Backend is not unintentionally exposed.
- Normal application operation does not require administrator privileges.

## Recovery

- Failed updates are detected.
- Recovery instructions exist.
- Database backup procedures are tested.
- Application and schema compatibility are checked.

## Support

- Logs are available.
- Version information is visible.
- Diagnostic information can be collected safely.

---

# 28. IMPLEMENTATION ROADMAP

The packaging implementation should proceed in stages.

## STAGE 1 — DEVELOPMENT BUILD

Objectives:

- Package the KivyMD application.
- Package the Django backend.
- Run both without a developer virtual environment.
- Verify local API communication.

Deliverable:

A working packaged development build.

## STAGE 2 — LOCAL RUNTIME MANAGEMENT

Objectives:

- Create backend startup manager.
- Add readiness checks.
- Add process monitoring.
- Add controlled shutdown.
- Handle port conflicts.

Deliverable:

Doku starts and manages its local backend automatically.

## STAGE 3 — DIRECTORY AND DATA MANAGEMENT

Objectives:

- Establish application directories.
- Separate binaries and business data.
- Configure database storage.
- Configure logs and backups.

Deliverable:

A stable local installation layout.

## STAGE 4 — INSTALLER

Objectives:

- Select installer technology.
- Create installation package.
- Add installation checks.
- Create shortcuts.
- Add first-run launch.

Deliverable:

A working Doku installer.

## STAGE 5 — UPDATE AND RECOVERY

Objectives:

- Version detection.
- Package verification.
- Backup before migration.
- Controlled update.
- Recovery procedures.

Deliverable:

A safe update and recovery mechanism.

## STAGE 6 — RELEASE VALIDATION

Objectives:

- Clean installation tests.
- Upgrade tests.
- Data preservation tests.
- Security tests.
- Peripheral tests.
- Pilot installation.

Deliverable:

A release-ready Doku V1 installation package.

---

# FINAL PACKAGING PRINCIPLES

1. Doku must be simple to install.
2. Python development tools must not be required by customers.
3. Desktop and backend processes must remain architecturally separated.
4. Application binaries must be separated from business data.
5. Business data must survive normal updates.
6. Uninstallation must preserve business data by default.
7. Database migrations must be controlled and recoverable.
8. Release packages must be authenticated and verified.
9. The local backend must not be unnecessarily exposed.
10. Every release must be tested through installation, operation, update and recovery.

The installer is not merely a mechanism for copying files.

It is part of Doku's reliability, security, data ownership and customer experience.

END OF DOCUMENT

DOKUAI
DOKU V1 BUILD, PACKAGING AND INSTALLER IMPLEMENTATION SPECIFICATION
