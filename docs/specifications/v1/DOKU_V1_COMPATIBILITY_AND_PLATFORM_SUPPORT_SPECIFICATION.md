
# DOKU V1
# COMPATIBILITY AND PLATFORM SUPPORT SPECIFICATION

Version: 1.0
Status: Baseline Technical Specification
Company: DokuAI
Product: Doku
Release: V1.0

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. Compatibility Vision
3. Compatibility Principles
4. Platform Strategy
5. Supported Operating Systems
6. Windows Compatibility
7. Linux Compatibility
8. macOS Compatibility
9. Mobile Platform Strategy
10. Python Compatibility
11. Framework Compatibility
12. Database Compatibility
13. Hardware Compatibility
14. Display and Workspace Compatibility
15. Printer Compatibility
16. Scanner Compatibility
17. Barcode and Input Device Compatibility
18. External Storage Compatibility
19. Network Compatibility
20. Internet and Offline Compatibility
21. File Format Compatibility
22. Document and Creative Compatibility
23. AI Model Compatibility
24. Component Compatibility
25. API and Integration Compatibility
26. Deployment Compatibility
27. Cross-Platform Architecture
28. Compatibility Testing
29. Version and Dependency Management
30. Unsupported and Legacy Environments
31. Compatibility Diagnostics
32. V1 Platform Support Scope
33. Implementation Roadmap
34. Acceptance Criteria
35. Future Platform Strategy
36. Final Compatibility Principles

---

# 1. INTRODUCTION

## 1.1 Purpose

This document establishes the compatibility requirements for Doku.

Doku is intended to become a universal business operating environment. It must therefore be designed to operate across different computers, operating systems, hardware configurations and deployment environments.

## 1.2 Scope

This specification covers:

- Desktop operating systems.
- Future web and mobile environments.
- Python runtime compatibility.
- KivyMD and Django compatibility.
- Database compatibility.
- Printers and scanners.
- Storage devices.
- Display configurations.
- Network environments.
- File formats.
- AI execution environments.
- Components and integrations.
- Installation and deployment.

## 1.3 Compatibility Objectives

Doku should:

1. Operate reliably on supported platforms.
2. Avoid unnecessary dependence on one operating system.
3. Maintain consistent business behaviour across platforms.
4. Support common business peripherals.
5. Preserve customer data during upgrades.
6. Clearly communicate compatibility limitations.
7. Support future platform expansion.

## 1.4 Relationship to Other Specifications

This specification works alongside:

- Doku V1 Desktop Application Architecture.
- Doku V1 Project Structure and Codebase Architecture.
- Doku V1 Developer Setup and Environment Configuration Guide.
- Doku V1 Build, Packaging and Installer Implementation Specification.
- Doku V1 Performance, Scalability and Capacity Planning Specification.
- Doku V1 Testing and Quality Assurance Plan.

---

# 2. COMPATIBILITY VISION

## 2.1 Vision

Doku should not become permanently tied to one operating system or hardware manufacturer.

The long-term objective is to provide a consistent Doku experience across supported desktop, web and mobile environments.

## 2.2 Universal Business Environment

The same business records and workflows should remain consistent regardless of the supported interface used to access them.

For example, a business should be able to:

- Create a customer record on desktop.
- Review the customer on the web.
- Access permitted information through a mobile companion.
- Continue using the same underlying business data.

## 2.3 Platform Independence

Business logic should not depend unnecessarily on operating-system-specific code.

## 2.4 Practical Compatibility

Doku should prioritise platforms that customers actually use rather than attempting to support every possible environment immediately.

---

# 3. COMPATIBILITY PRINCIPLES

## 3.1 Cross-Platform by Design

Use platform abstraction layers for operating-system-specific functionality.

## 3.2 Consistent Business Logic

Business calculations and workflows must remain consistent across supported platforms.

## 3.3 Platform-Specific Adapters

Use dedicated adapters for:
- Printing.
- Scanning.
- File access.
- Device discovery.
- Notifications.
- Window management.
- Startup and shutdown.
- Hardware integration.

## 3.4 Graceful Capability Differences

A feature unavailable on one platform should be clearly identified rather than silently failing.

## 3.5 Data Portability

Business records must not become inaccessible merely because a customer changes operating systems.

## 3.6 Controlled Support

DokuAI must publish which platform versions are officially supported.

## 3.7 Compatibility Verification

Do not claim compatibility simply because an application appears to install successfully.

Compatibility requires functional testing.

---

# 4. PLATFORM STRATEGY

## 4.1 Primary Platform

Windows desktop is the proposed first target for Doku V1.

This is a product planning decision, not a claim that Windows is the only suitable platform for Doku.

## 4.2 Secondary Platform

Linux desktop should be evaluated as an important future platform, especially for businesses using dedicated local servers and lower-cost computing environments.

## 4.3 macOS

macOS should remain within the longer-term desktop compatibility strategy.

## 4.4 Web Platform

A separate Django-based web interface should eventually provide access to authorised Doku services.

## 4.5 Mobile Platform

Mobile applications should be introduced after the desktop and web service foundations are stable.

## 4.6 Platform Priorities

| Platform | Priority |
|---|---|
| Windows desktop | V1 primary |
| Linux desktop | Future supported platform |
| macOS desktop | Future supported platform |
| Web | Future interface |
| Android | Future mobile companion |
| iOS | Future mobile companion |

---

# 5. SUPPORTED OPERATING SYSTEMS

## 5.1 Operating System Requirements

Each Doku release must identify:

- Supported operating systems.
- Supported operating-system versions.
- Minimum hardware.
- Required system libraries.
- Supported peripheral drivers.
- Known limitations.

## 5.2 Support Categories

### Officially Supported

Tested and approved by DokuAI.

### Compatible but Not Officially Supported

May operate, but has not passed the complete official test programme.

### Unsupported

Known to be incompatible or outside the defined support policy.

## 5.3 Operating System Lifecycle

DokuAI should periodically review operating-system support based on:
- Security updates.
- Vendor support.
- Framework compatibility.
- Customer demand.
- Hardware availability.

---

# 6. WINDOWS COMPATIBILITY

## 6.1 V1 Target

Windows is the initial desktop deployment target.

## 6.2 Architecture

The Windows installation should package:
- Doku Desktop.
- Required Python runtime.
- Required application dependencies.
- Local backend.
- Required support services.
- Installation and recovery tools.

## 6.3 Windows Integration

Support suitable Windows facilities for:
- Printing.
- Scanning.
- File management.
- Notifications.
- Startup.
- Application installation.
- Device discovery.

## 6.4 File System

Use standard Windows file-system APIs through controlled platform adapters.

## 6.5 Installation

Use an installer that:
- Verifies installation prerequisites.
- Installs required application files.
- Configures application directories.
- Preserves business data.
- Provides a controlled uninstall process.

## 6.6 Windows Services

If the local backend requires background service management, implement it with appropriate Windows service or process-management mechanisms.

Do not unnecessarily expose the backend to external networks.

## 6.7 Windows Compatibility Testing

Test:
- Installation.
- Startup.
- Shutdown.
- Updating.
- Uninstallation.
- Backup and restore.
- Printer integration.
- Scanner integration.
- External drives.
- Multiple display configurations.

---

# 7. LINUX COMPATIBILITY

## 7.1 Objective

Provide Doku desktop and server support on selected Linux distributions in a future release.

## 7.2 Desktop Compatibility

Evaluate:
- Desktop environments.
- Window managers.
- Display servers.
- Graphics drivers.
- Printer systems.
- Scanner systems.

## 7.3 Server Compatibility

Linux may be particularly suitable for:
- Local Doku servers.
- PostgreSQL deployments.
- Background workers.
- AI infrastructure.
- Enterprise hosting.

## 7.4 Distribution Support

Do not claim support for every Linux distribution.

Select a manageable number of distributions and test them officially.

## 7.5 Linux Packaging

Evaluate appropriate packaging approaches, such as:
- Debian packages.
- RPM packages.
- AppImage.
- Other suitable distribution mechanisms.

The final packaging method must be selected after testing.

## 7.6 Permissions

Use appropriate Linux user and group permissions.

Avoid requiring unnecessary root privileges.

## 7.7 Linux Testing

Test installation, updates, peripherals, file access, services and recovery.

---

# 8. MACOS COMPATIBILITY

## 8.1 Objective

Provide a future macOS desktop experience.

## 8.2 Requirements

Evaluate:
- Supported macOS versions.
- Apple Silicon compatibility.
- Intel compatibility where commercially justified.
- Kivy and graphics support.
- Python packaging.
- Printing.
- Scanning.
- File-system permissions.
- Application signing and notarisation requirements.

## 8.3 Architecture

Keep macOS-specific functionality within platform adapters.

## 8.4 Validation

Do not announce official macOS support until installation and workflow testing have been completed.

---

# 9. MOBILE PLATFORM STRATEGY

## 9.1 Objective

Extend Doku to mobile devices without forcing the entire desktop environment onto small screens.

## 9.2 Mobile Use Cases

Potential mobile capabilities include:
- Sales monitoring.
- Business notifications.
- Customer lookup.
- Inventory lookup.
- Stocktaking.
- Delivery management.
- Task management.
- Approval workflows.
- Business performance summaries.

## 9.3 Android

Evaluate Android as a future mobile platform.

## 9.4 iOS

Evaluate iOS as a future mobile platform.

## 9.5 Mobile Architecture

Mobile clients should use authorised Doku APIs.

They must not access the business database directly.

## 9.6 Offline Operation

Define which mobile workflows may operate offline and how their data synchronises.

## 9.7 Mobile Security

Support:
- Secure authentication.
- Device registration.
- Session management.
- Permission enforcement.
- Secure local storage.
- Remote session revocation.

---

# 10. PYTHON COMPATIBILITY

## 10.1 Purpose

Python is the primary development language for Doku V1.

## 10.2 Runtime Selection

Select a supported Python version after validating compatibility across:
- Kivy.
- KivyMD.
- Django.
- Django REST Framework.
- Database drivers.
- Packaging tools.
- Required third-party libraries.

## 10.3 Version Policy

Do not automatically upgrade the Python runtime whenever a new version becomes available.

Test framework and dependency compatibility first.

## 10.4 Version Locking

Use controlled dependency versions.

Maintain:
- Dependency manifests.
- Lock files.
- Build records.
- Known-good environments.

## 10.5 Runtime Bundling

The production installer should include or install a validated runtime.

Customers should not be required to manage Python manually.

## 10.6 Python Environment Isolation

Use separate controlled environments for development and production.

Do not allow third-party components to modify the main application's Python environment.

## 10.7 Python Upgrades

Test upgrades against:
- Database migrations.
- Component compatibility.
- Packaging.
- Performance.
- Security.
- Existing business data.

---

# 11. FRAMEWORK COMPATIBILITY

## 11.1 Primary Frameworks

Doku V1 uses:

- KivyMD for the desktop user interface.
- Kivy as the underlying UI framework.
- Django for backend services.
- Django REST Framework for APIs.

## 11.2 Framework Version Policy

Select framework versions through compatibility testing.

Do not assume that the latest version of each framework is automatically compatible with the others.

## 11.3 KivyMD

Verify:
- Widget behaviour.
- Layout rendering.
- Display scaling.
- Input handling.
- Graphics compatibility.
- Packaging.

## 11.4 Django

Verify:
- Python compatibility.
- Database support.
- Security updates.
- API behaviour.
- Migration reliability.

## 11.5 Django REST Framework

Verify:
- Serializer behaviour.
- Authentication.
- Permissions.
- Pagination.
- API documentation.
- Compatibility with the selected Django release.

## 11.6 Framework Updates

All upgrades must pass automated and manual regression testing.

---

# 12. DATABASE COMPATIBILITY

## 12.1 V1 Database

SQLite is suitable for the initial single-computer prototype.

## 12.2 Multi-User Database

PostgreSQL is the intended database for appropriate multi-user and server deployments.

## 12.3 Database Abstraction

Use Django ORM and controlled database access patterns.

## 12.4 Compatibility

Avoid unnecessary dependence on database-specific SQL where portability is important.

## 12.5 Database Differences

Where database-specific behaviour is unavoidable, isolate it and test it.

## 12.6 Migration Compatibility

Database migrations must be tested against supported database engines.

## 12.7 Data Portability

Customers must be able to export their business records using documented formats.

## 12.8 Database Upgrade

Do not perform destructive database upgrades without appropriate backups and recovery procedures.

---

# 13. HARDWARE COMPATIBILITY

## 13.1 Purpose

Doku should work with practical business computers and peripherals.

## 13.2 Computer Hardware

Test:
- CPU architectures.
- RAM configurations.
- SSD and HDD storage.
- Graphics adapters.
- Display configurations.
- Network adapters.

## 13.3 Hardware Profiles

Define:
- Minimum supported profile.
- Recommended business profile.
- Advanced workstation profile.
- Local server profile.

## 13.4 Resource Requirements

Hardware compatibility must be considered alongside the performance specification.

## 13.5 Hardware Changes

Replacing a computer should not require abandoning existing business records.

---

# 14. DISPLAY AND WORKSPACE COMPATIBILITY

## 14.1 Display Support

Support common desktop resolutions.

## 14.2 Scaling

Test:
- High DPI.
- Operating-system scaling.
- Font scaling.
- Window resizing.
- Different aspect ratios.

## 14.3 Multiple Displays

Future workspace functionality should support:
- Multiple monitors.
- Different resolutions.
- Different scaling levels.
- Monitor disconnection.
- Window restoration.

## 14.4 Accessibility

Support readable fonts, suitable contrast and keyboard navigation.

## 14.5 V1

Prioritise a stable resizable window and reliable layouts before advanced multi-monitor features.

---

# 15. PRINTER COMPATIBILITY

## 15.1 Purpose

Printing is a critical Doku business capability.

## 15.2 Printer Categories

Support evaluation of:
- Inkjet printers.
- Laser printers.
- Multifunction printers.
- Receipt printers.
- Label printers.
- Large-format printers.

## 15.3 Operating System Integration

Use appropriate operating-system printing interfaces.

## 15.4 Printer Drivers

Doku should generally rely on compatible vendor or operating-system drivers.

## 15.5 Printer Discovery

Identify available printers and their reported capabilities where supported.

## 15.6 Print Settings

Support appropriate settings:
- Paper size.
- Orientation.
- Colour.
- Copies.
- Duplex.
- Quality.
- Page range.

Available settings depend on the printer and driver.

## 15.7 Compatibility Register

Maintain a tested-printer register.

## 15.8 Unsupported Devices

Clearly identify unsupported features rather than claiming universal printer compatibility.

---

# 16. SCANNER COMPATIBILITY

## 16.1 Purpose

Support document scanning and digital business workflows.

## 16.2 Scanner Categories

Evaluate:
- Flatbed scanners.
- Document scanners.
- Multifunction scanners.
- Network scanners.

## 16.3 Integration

Use suitable operating-system or vendor scanning interfaces.

## 16.4 Scanner Features

Where supported:
- Resolution.
- Colour mode.
- Page size.
- Duplex scanning.
- Multi-page scanning.
- Output format.

## 16.5 Scanning Workflow

Scanned files may proceed through:
1. Capture.
2. File validation.
3. OCR.
4. Document classification.
5. Suggested filename.
6. Suggested storage location.
7. User review.
8. Approved storage.

## 16.6 Compatibility Testing

Test each supported scanner model and its driver configuration.

---

# 17. BARCODE AND INPUT DEVICE COMPATIBILITY

## 17.1 Barcode Readers

Support common USB barcode readers.

## 17.2 Input Methods

Where practical, support devices that operate as keyboard input.

## 17.3 Barcode Standards

Evaluate commonly used barcode formats based on customer requirements.

## 17.4 Keyboard Compatibility

Support common keyboard layouts and input languages.

## 17.5 Touchscreens

Evaluate touchscreen operation for POS and other business workflows.

## 17.6 Receipt Printers

Test common connection methods and supported printing protocols.

---

# 18. EXTERNAL STORAGE COMPATIBILITY

## 18.1 Purpose

Support business file transfer and backup using external storage.

## 18.2 Devices

Evaluate:
- USB flash drives.
- External HDDs.
- External SSDs.
- Memory cards where supported.

## 18.3 File Systems

Support appropriate file systems according to operating-system capabilities.

## 18.4 Safe Device Handling

Use safe removal and eject procedures.

## 18.5 Security

Treat removable storage as untrusted.

Do not automatically execute programs from external devices.

## 18.6 Backup

External drives may be used as backup destinations.

A backup must be verified and should not be considered successful merely because a file-copy operation completed.

---

# 19. NETWORK COMPATIBILITY

## 19.1 Purpose

Support local business networks and future cloud connections.

## 19.2 Network Types

Evaluate:
- Ethernet.
- Wi-Fi.
- Local network servers.
- Internet connections.
- VPN environments where appropriate.

## 19.3 Local Backend

The single-computer local backend should bind to loopback interfaces rather than being exposed unnecessarily.

## 19.4 Multi-Computer Deployment

Networked deployments should use controlled server access and appropriate transport security.

## 19.5 Network Changes

Doku should handle temporary disconnection and reconnection.

## 19.6 Security

Network communication must use authentication, authorisation and encryption appropriate to the deployment.

---

# 20. INTERNET AND OFFLINE COMPATIBILITY

## 20.1 Local Operation

Essential local business operations should continue without an internet connection.

## 20.2 Offline Capabilities

V1 should support appropriate local workflows, including:
- POS.
- Inventory.
- Customer records.
- Printing job management.
- Cashbook operations.
- Local reports.
- Local file management.

## 20.3 Cloud Dependencies

Cloud-dependent features should identify their requirements.

## 20.4 AI Availability

Local AI capabilities may operate without internet where suitable models and resources are available.

Cloud AI requires connectivity.

## 20.5 Synchronisation

Synchronisation should resume when connectivity returns.

## 20.6 User Feedback

Clearly distinguish:
- Offline.
- Connecting.
- Synchronising.
- Synced.
- Synchronisation failed.

---

# 21. FILE FORMAT COMPATIBILITY

## 21.1 Purpose

Doku must work with common business files.

## 21.2 Initial Formats

Evaluate support for:

Documents:
- PDF.
- DOCX.
- TXT.
- RTF.

Spreadsheets:
- XLSX.
- CSV.

Images:
- PNG.
- JPEG.
- WebP where appropriate.

Data:
- JSON.

## 21.3 Import and Export

File support must be defined separately for:
- Import.
- Export.
- Preview.
- Editing.
- Conversion.

A format being viewable does not mean it is fully editable.

## 21.4 Data Integrity

Import operations must validate content and provide previews before committing important records.

## 21.5 Future Formats

Additional formats may be introduced according to customer demand.

---

# 22. DOCUMENT AND CREATIVE COMPATIBILITY

## 22.1 Purpose

Doku Creative Studio should support practical business document and creative workflows.

## 22.2 Document Creation

Support structured document creation and PDF export in V1.

## 22.3 Office Compatibility

Evaluate interoperability with commonly used office document formats.

## 22.4 Fonts

Use fonts with appropriate language coverage and licensing.

## 22.5 Layout Preservation

Test:
- Page size.
- Margins.
- Tables.
- Images.
- Headers.
- Footers.
- Page breaks.

## 22.6 PDF

PDF export should preserve layout as reliably as possible.

## 22.7 Creative Assets

Support appropriate image formats and controlled asset handling.

## 22.8 Future Creative Capabilities

Advanced vector, photo, video and presentation workflows may be introduced incrementally.

---

# 23. AI MODEL COMPATIBILITY

## 23.1 Purpose

Doku should support multiple AI model providers and execution environments.

## 23.2 Local Models

Evaluate local models based on:
- Operating-system compatibility.
- CPU architecture.
- RAM requirements.
- GPU requirements.
- Inference speed.
- Licensing.
- Security.

## 23.3 Cloud Models

Support approved cloud model providers through controlled adapters.

## 23.4 Model Abstraction

DIP should provide model-independent interfaces.

## 23.5 Model Replacement

Changing a model provider should not require redesigning the entire Doku application.

## 23.6 Model Licensing

Verify:
- Commercial use rights.
- Redistribution rights.
- Modification rights.
- Attribution requirements.
- Usage restrictions.

## 23.7 Hardware Compatibility

Do not assume that every computer can run every model.

## 23.8 Fallback

Provide suitable alternatives when a model is unavailable.

## 23.9 Privacy

Model compatibility must not override customer privacy controls.

---

# 24. COMPONENT COMPATIBILITY

## 24.1 Purpose

Doku components should operate under a controlled compatibility framework.

## 24.2 Component Manifest

Every component should declare:
- Component identifier.
- Version.
- Required Doku platform version.
- SDK version.
- Supported operating systems.
- Dependencies.
- Execution model.
- Required permissions.
- Hardware requirements where relevant.

## 24.3 Compatibility Validation

The component manager should verify compatibility before activation.

## 24.4 Dependency Conflicts

Components must not freely modify shared application dependencies.

## 24.5 SDK Compatibility

Maintain explicit SDK compatibility rules.

## 24.6 Component Updates

Updates must be validated before installation.

## 24.7 Failure Handling

An incompatible component must not be allowed to destabilise the entire platform.

---

# 25. API AND INTEGRATION COMPATIBILITY

## 25.1 Purpose

Provide stable interfaces between Doku and external systems.

## 25.2 API Versioning

Use versioned APIs.

## 25.3 Integration Standards

Prefer documented interfaces and standard data formats.

## 25.4 Provider Independence

Use replaceable adapters for:
- Payment services.
- Maps.
- Email.
- Messaging.
- Hosting.
- AI providers.
- Storage providers.

## 25.5 Integration Compatibility

External integrations must declare supported versions and requirements.

## 25.6 API Deprecation

Provide a controlled deprecation process.

## 25.7 Security

Compatibility must never bypass authentication, authorisation or privacy controls.

---

# 26. DEPLOYMENT COMPATIBILITY

## 26.1 Purpose

Support different deployment environments without changing the fundamental business logic.

## 26.2 Deployment Types

- Single-computer local deployment.
- Local network server deployment.
- Cloud deployment.
- Hybrid deployment.

## 26.3 Application Packaging

Use deployment-specific packaging and configuration.

## 26.4 Data Directories

Separate:
- Application binaries.
- Business database.
- Documents.
- Backups.
- Logs.
- Configuration.
- Temporary files.

## 26.5 Installation Compatibility

Verify installation permissions and system prerequisites.

## 26.6 Updates

Updates must preserve customer data.

## 26.7 Rollback

Provide tested recovery procedures for failed upgrades.

---

# 27. CROSS-PLATFORM ARCHITECTURE

## 27.1 Objective

Avoid embedding platform-specific logic throughout the application.

## 27.2 Platform Abstraction Layer

Introduce a platform abstraction package.

Proposed location:

packages/doku_core/platform/

## 27.3 Responsibilities

The platform layer may provide interfaces for:

- Operating system identification.
- File system operations.
- Printing.
- Scanning.
- Notifications.
- Device discovery.
- Window management.
- Startup and shutdown.
- Secure storage.
- System information.

## 27.4 Platform Adapters

Proposed structure:

platform/
    base/
        filesystem.py
        printing.py
        scanning.py
        notifications.py
        devices.py
        windowing.py
    windows/
        filesystem.py
        printing.py
        scanning.py
        notifications.py
        devices.py
        windowing.py
    linux/
        ...
    macos/
        ...

Only implement adapters for platforms currently being supported.

## 27.5 Business Logic

Business rules should remain outside platform adapters.

## 27.6 Testing

Platform adapters should have independent tests.

## 27.7 Portability

The same business service should be usable by different supported desktop clients.

---

# 28. COMPATIBILITY TESTING

## 28.1 Purpose

Verify that Doku works correctly across officially supported environments.

## 28.2 Test Categories

- Installation tests.
- Startup tests.
- UI rendering tests.
- Database tests.
- API tests.
- Peripheral tests.
- File format tests.
- Network tests.
- Offline tests.
- AI compatibility tests.
- Upgrade tests.
- Recovery tests.

## 28.3 Test Matrix

Maintain a compatibility matrix containing:

- Operating system.
- Version.
- Hardware profile.
- Python runtime.
- Framework versions.
- Database engine.
- Printer model.
- Scanner model.
- Test result.
- Known limitations.

## 28.4 Regression Testing

Repeat essential tests after significant platform or dependency changes.

## 28.5 Pilot Testing

Use real business environments before declaring official compatibility.

---

# 29. VERSION AND DEPENDENCY MANAGEMENT

## 29.1 Purpose

Maintain a reliable and reproducible software environment.

## 29.2 Dependency Inventory

Maintain a record of:
- Direct dependencies.
- Transitive dependencies.
- Runtime requirements.
- Native libraries.
- External tools.

## 29.3 Dependency Locking

Use lock files for reproducible builds.

## 29.4 Security

Monitor dependency vulnerabilities.

## 29.5 Software Bill of Materials

Generate an SBOM for production releases where practical.

## 29.6 Version Upgrades

Evaluate upgrades before adoption.

## 29.7 Compatibility Policy

A dependency upgrade must not be approved solely because it is newer.

## 29.8 Release Records

Record the tested dependency set used to build each release.

---

# 30. UNSUPPORTED AND LEGACY ENVIRONMENTS

## 30.1 Purpose

Avoid promising support for environments that cannot be maintained securely.

## 30.2 Legacy Operating Systems

Unsupported operating systems should not be treated as safe merely because Doku can be made to launch.

## 30.3 Unsupported Hardware

Explain hardware limitations.

## 30.4 Unsupported Peripherals

Provide known alternatives where practical.

## 30.5 Data Access

Even when a platform becomes unsupported, customers should retain a practical path to export their business records.

## 30.6 End of Support

Publish:
- End-of-support dates.
- Upgrade guidance.
- Migration guidance.
- Data export options.

---

# 31. COMPATIBILITY DIAGNOSTICS

## 31.1 Purpose

Help users identify compatibility problems.

## 31.2 System Information

The Diagnostics Centre should display:
- Operating system.
- Application version.
- Python runtime version.
- Database type.
- Hardware profile.
- Available memory.
- Storage availability.
- Display configuration.

## 31.3 Peripheral Information

Display detected and supported devices where appropriate.

## 31.4 Compatibility Warnings

Examples:
- Unsupported operating system.
- Outdated driver.
- Insufficient memory.
- Unsupported printer feature.
- Incompatible component.
- Missing system dependency.

## 31.5 Diagnostic Reports

Allow authorised users to export compatibility information for DokuAI support.

## 31.6 Privacy

Diagnostic reports must not silently include customer business records, passwords or sensitive personal information.

---

# 32. V1 PLATFORM SUPPORT SCOPE

## 32.1 Official V1 Target

Windows desktop is the proposed initial supported platform.

The exact supported Windows releases must be established after validation.

## 32.2 V1 Requirements

- KivyMD desktop.
- Local Django backend.
- SQLite prototype support.
- PostgreSQL-ready architecture.
- Standard Windows file handling.
- OS printing integration.
- Supported scanner integration.
- USB storage handling.
- Standard document and spreadsheet import/export.
- PDF export.
- Controlled Python runtime.
- Reproducible dependency environment.

## 32.3 Deferred Platforms

Linux and macOS desktop support should follow a dedicated validation programme.

Web, Android and iOS should be introduced through separate platform roadmaps.

## 32.4 V1 Non-Goals

Do not promise:
- Universal printer compatibility.
- Universal scanner compatibility.
- Every Linux distribution.
- Every macOS release.
- Every Android device.
- Every AI model.
- Every third-party component.

## 32.5 Compatibility Register

DokuAI should maintain an internal compatibility register from the beginning of development.

---

# 33. IMPLEMENTATION ROADMAP

## PHASE 1 — PLATFORM FOUNDATION

Implement:
- Platform identification.
- Platform abstraction interfaces.
- Controlled runtime configuration.
- Dependency inventory.

Deliverable:
Portable application foundation.

## PHASE 2 — WINDOWS SUPPORT

Implement and test:
- Installation.
- File handling.
- Printing.
- Scanning.
- Notifications.
- Startup and shutdown.

Deliverable:
Validated Windows desktop release.

## PHASE 3 — HARDWARE COMPATIBILITY

Test:
- Business computers.
- Printers.
- Scanners.
- Barcode readers.
- External drives.
- Displays.

Deliverable:
Initial hardware compatibility register.

## PHASE 4 — DOCUMENT COMPATIBILITY

Implement and test:
- PDF.
- CSV.
- XLSX.
- DOCX.
- Images.
- JSON.

Deliverable:
Document and data interoperability baseline.

## PHASE 5 — LINUX EVALUATION

Evaluate desktop and server environments.

Deliverable:
Linux compatibility assessment.

## PHASE 6 — MACOS EVALUATION

Evaluate desktop and hardware compatibility.

Deliverable:
macOS compatibility assessment.

## PHASE 7 — WEB AND MOBILE

Develop separate interface strategies using shared APIs.

Deliverable:
Expanded Doku platform ecosystem.

---

# 34. ACCEPTANCE CRITERIA

The compatibility architecture is acceptable when:

1. Doku has a defined official V1 operating-system target.
2. The Python and framework versions are validated together.
3. Dependencies are controlled and reproducible.
4. Business logic is separated from platform-specific code.
5. The Windows installer operates reliably on supported systems.
6. Business data remains separate from application binaries.
7. Supported printers and scanners are documented.
8. External storage handling is controlled.
9. Core local workflows do not require permanent internet access.
10. Database migration and portability procedures are documented.
11. File import and export formats are defined.
12. Component compatibility can be checked before activation.
13. Platform-specific failures produce useful diagnostics.
14. Unsupported environments are clearly identified.
15. Compatibility tests are part of release quality assurance.
16. The architecture can support future operating systems without redesigning core business logic.

---

# 35. FUTURE PLATFORM STRATEGY

## 35.1 Universal Doku Experience

The long-term objective is a unified Doku ecosystem accessible through supported desktop, web and mobile interfaces.

## 35.2 Shared Business Services

Different clients should use common business APIs and domain services.

## 35.3 Device Flexibility

Businesses should not be permanently locked to one hardware configuration.

## 35.4 Local and Cloud Deployment

Support local, cloud and hybrid environments.

## 35.5 Component Ecosystem

The Doku Component Standard should support controlled cross-platform component development.

## 35.6 Platform Expansion

Introduce additional platforms according to:
- Customer demand.
- Engineering feasibility.
- Support capacity.
- Security.
- Maintenance cost.

## 35.7 Long-Term Objective

Doku should become a platform that can accompany a business as it changes computers, expands locations and adopts new technology.

---

# 36. FINAL COMPATIBILITY PRINCIPLES

1. Windows first for the proposed V1 desktop release.
2. Cross-platform architecture from the beginning.
3. Shared business logic across supported platforms.
4. Platform-specific functionality isolated behind adapters.
5. Controlled Python and framework versions.
6. Tested dependencies and reproducible builds.
7. Practical peripheral compatibility.
8. Local-first operation.
9. Portable customer business data.
10. Clear compatibility declarations.
11. Continuous compatibility testing.
12. Secure and controlled upgrades.
13. No unsupported universal compatibility claims.
14. Expand platforms according to customer demand.
15. Preserve the Doku experience across supported devices.

Doku should be built for the platforms customers use today while retaining the architectural flexibility to support the platforms they may use tomorrow.

END OF DOCUMENT

DOKUAI
DOKU V1 COMPATIBILITY AND PLATFORM SUPPORT SPECIFICATION
