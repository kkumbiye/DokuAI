
# DOKU V1
# DESKTOP APPLICATION ARCHITECTURE

Version: 1.0
Company: DokuAI
Product: Doku
Document Type: Desktop Engineering Specification
Status: Foundational Architecture
Target Release: Doku Version 1.0

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first. This document now specifies the **Kivy/KivyMD desktop and mobile port** (paused), not the V1 primary client. The V1 primary client is a local browser client served by Django; see `docs/decisions/ADR-052-web-first-local-browser-client.md` and `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`.

---

# TABLE OF CONTENTS

1. Introduction
2. Architectural Objectives
3. Desktop Application Overview
4. Application Architecture
5. Application Startup and Lifecycle
6. Main Application Shell
7. Navigation Architecture
8. Workspace Management
9. Component Architecture
10. User Interface Design System
11. Screen Architecture
12. API Client Architecture
13. Local Application State
14. Authentication and Session Management
15. Business Context Management
16. Background Task Management
17. Notification Architecture
18. Search Architecture
19. File Management
20. Printing and Peripheral Integration
21. Offline Operation
22. Error Handling and Recovery
23. Configuration Management
24. Logging and Diagnostics
25. Security Architecture
26. Performance and Resource Management
27. Multi-Monitor Support
28. Accessibility and Localisation
29. Desktop Packaging and Installation
30. Application Updates
31. Testing Strategy
32. Implementation Sequence
33. Acceptance Criteria
34. Future Expansion
35. Final Architecture

---

# 1. INTRODUCTION

## 1.1 Purpose

This document defines the internal architecture of the Doku Version 1 desktop application.

It establishes how the KivyMD application will be structured, how its screens and components communicate, and how it connects to the Doku backend.

## 1.2 Scope

This document covers:

- Desktop application structure.
- Main application shell.
- Navigation.
- Workspaces.
- Reusable interface components.
- API communication.
- Local state.
- Background operations.
- Printing and file operations.
- Offline behaviour.
- Application security.
- Packaging and updates.

## 1.3 Architectural Position

Doku is not designed as a collection of disconnected screens.

It is designed as one integrated desktop operating environment.

The desktop application provides the user's main interaction point with Doku.

---

# 2. ARCHITECTURAL OBJECTIVES

DA-001: Modular application structure.

DA-002: Consistent interface architecture.

DA-003: Reusable interface components.

DA-004: Separation of presentation and business logic.

DA-005: Centralised API communication.

DA-006: Workspace flexibility.

DA-007: Local-first operation.

DA-008: Multi-monitor compatibility.

DA-009: Secure user sessions.

DA-010: Recoverable application state.

DA-011: Cross-platform readiness.

DA-012: Future component ecosystem compatibility.

---

# 3. DESKTOP APPLICATION OVERVIEW

## 3.1 Main Architecture

The Doku desktop application consists of the following layers:

1. Application Bootstrap.
2. Application Shell.
3. Navigation System.
4. Workspace Manager.
5. User Interface Components.
6. Screen and Feature Modules.
7. Application Services.
8. API Client.
9. Local State and Cache.
10. Operating System Integration.

## 3.2 Architectural Diagram

DOKU DESKTOP APPLICATION
|
+-- Application Bootstrap
|
+-- Application Shell
|   |
|   +-- Navigation Panel
|   +-- Command Bar
|   +-- Workspace Area
|   +-- Activity Centre
|   +-- Doku Assistant
|
+-- Workspace Manager
|   |
|   +-- Workspace Registry
|   +-- Layout Manager
|   +-- Session Manager
|   +-- Component Manager
|
+-- Feature Modules
|   |
|   +-- Business Dashboard
|   +-- POS
|   +-- Inventory
|   +-- Customers
|   +-- Printing
|   +-- Orders
|   +-- Procurement
|   +-- Finance
|   +-- Reports
|   +-- Administration
|
+-- Application Services
|   |
|   +-- Authentication
|   +-- Business Context
|   +-- Notifications
|   +-- Search
|   +-- File Handling
|   +-- Task Coordination
|
+-- Infrastructure
    |
    +-- API Client
    +-- Local State
    +-- Cache
    +-- Logging
    +-- Configuration
    +-- OS Integration

---

# 4. APPLICATION ARCHITECTURE

## 4.1 Separation of Responsibilities

The desktop application must separate presentation, application coordination and backend business logic.

### Presentation Layer

Responsible for:

- Screens.
- Layouts.
- Dialogues.
- Buttons.
- Forms.
- Tables.
- Charts.
- Visual feedback.

### Application Layer

Responsible for:

- Coordinating user actions.
- Calling application services.
- Managing screen state.
- Coordinating background tasks.
- Managing navigation.
- Handling user workflows.

### Infrastructure Layer

Responsible for:

- API communication.
- Local configuration.
- Logging.
- Caching.
- Operating system integration.
- Local file operations.

### Backend Layer

Responsible for:

- Business rules.
- Data validation.
- Permissions.
- Financial calculations.
- Inventory calculations.
- Transaction processing.
- Authoritative record storage.

## 4.2 Architectural Rule

KivyMD screens must not directly execute database queries against the Doku business database.

All authoritative business operations must pass through the backend API.

---

# 5. APPLICATION STARTUP AND LIFECYCLE

## 5.1 Startup Sequence

When Doku starts:

1. Initialise application configuration.
2. Load application logging.
3. Check installation integrity.
4. Initialise local service management.
5. Start or connect to the local Django backend.
6. Verify backend health.
7. Initialise the API client.
8. Load local user session information.
9. Display login or session restoration.
10. Load the authorised business context.
11. Retrieve user permissions.
12. Restore the workspace.
13. Display the main application environment.

## 5.2 Startup Health Checks

Doku should verify:

- Backend availability.
- Database availability.
- Configuration validity.
- Storage availability.
- Application version.
- Required runtime dependencies.

## 5.3 Startup Failure

If the backend cannot start:

- Display a clear diagnostic message.
- Preserve available local application information.
- Provide a recovery option.
- Record diagnostic information.
- Avoid silently entering an inconsistent state.

## 5.4 Shutdown

When Doku closes:

1. Stop accepting new background operations.
2. Save permitted workspace state.
3. Complete or safely suspend supported tasks.
4. Close API sessions.
5. Release peripheral resources.
6. Stop managed local services when appropriate.
7. Flush logs.
8. Close the application.

A critical business transaction must not be silently abandoned during shutdown.

---

# 6. MAIN APPLICATION SHELL

## 6.1 Purpose

The Application Shell is the permanent structural foundation of the Doku desktop environment.

It provides common interface elements across business modules.

## 6.2 Main Regions

The shell contains:

1. Navigation Panel.
2. Command Bar.
3. Main Workspace.
4. Notification and Activity Centre.
5. Doku Assistant.

## 6.3 Navigation Panel

Responsibilities:

- Display main workspaces.
- Display available business functions.
- Provide navigation shortcuts.
- Show selected workspace.
- Support configurable navigation.

## 6.4 Command Bar

Responsibilities:

- Global search.
- Command input.
- Contextual actions.
- Navigation commands.
- User-accessible shortcuts.

## 6.5 Main Workspace

Displays:

- Dashboards.
- Business modules.
- Creative workspaces.
- Reports.
- Tables.
- Forms.
- Operational views.

## 6.6 Activity Centre

Displays:

- Notifications.
- Background task progress.
- Approval requests.
- System alerts.
- Recent activity.

## 6.7 Doku Assistant

Provides access to approved assistant functionality.

The assistant may:

- Explain business information.
- Find records.
- Guide users through workflows.
- Prepare documents.
- Suggest actions.
- Help navigate the application.

Actions that modify important business records must still pass through normal permissions and approval processes.

---

# 7. NAVIGATION ARCHITECTURE

## 7.1 Navigation Hierarchy

Doku Environment
    |
    +-- Workspace
          |
          +-- Business Function
                 |
                 +-- Screen
                        |
                        +-- Component

## 7.2 Main Navigation

Version 1 navigation:

- Command Centre.
- Sales and POS.
- Inventory.
- Customers.
- Orders.
- Printing.
- Procurement.
- Finance.
- Reports.
- Administration.
- Settings.

## 7.3 Navigation Registry

The application should maintain a central registry of available navigation destinations.

Each destination declares:

- Unique identifier.
- Display name.
- Icon.
- Module identifier.
- Required permission.
- Destination screen.
- Availability status.

## 7.4 Permission-Aware Navigation

Navigation entries should only be displayed where appropriate.

However, the backend remains responsible for enforcing access.

## 7.5 Navigation State

Doku should preserve:

- Current workspace.
- Selected module.
- Navigation history.
- Open screens where restoration is supported.

---

# 8. WORKSPACE MANAGEMENT

## 8.1 Purpose

The Workspace Manager controls how users arrange and interact with Doku's interface components.

It is a foundational platform capability, not merely a cosmetic feature.

## 8.2 Workspace Layouts

Version 1 should support:

- Single.
- Split.
- Tabbed.
- Basic grid.

Freeform floating and multi-monitor detachment should be introduced through a validated desktop window architecture rather than assumed to be natively supported by every KivyMD layout.

## 8.3 Workspace Profiles

Examples:

Business Management
POS Operations
Inventory Management
Printing Operations
Finance
Document Production

## 8.4 Workspace Profile Data

A workspace profile may contain:

- Profile identifier.
- Profile name.
- Component arrangement.
- Screen preferences.
- Visible panels.
- Selected business context.
- Display preferences.

## 8.5 Session Restoration

On reopening Doku, the application may restore:

- Previously active workspace.
- Last selected module.
- Open tabs.
- Layout configuration.
- User interface preferences.

Restoration must validate that the required modules and permissions still exist.

## 8.6 Version 1 Scope

Implement a stable workspace foundation first.

Advanced detachable windows and distributed multi-monitor workspace restoration remain later enhancements.

---

# 9. COMPONENT ARCHITECTURE

## 9.1 Definition

A Doku interface component is a reusable unit of functionality presented within a workspace.

Examples:

- Sales Summary.
- Stock Alert Panel.
- Customer Search.
- Printing Queue.
- Cash Summary.
- Recent Orders.

## 9.2 Component Requirements

Each component should declare:

- Component ID.
- Component name.
- Version.
- Description.
- Required permissions.
- Required API services.
- Supported layout types.
- Configuration options.
- Lifecycle behaviour.

## 9.3 Component Lifecycle

Registered
   |
   v
Initialising
   |
   v
Ready
   |
   v
Active
   |
   v
Suspended
   |
   v
Closed

## 9.4 Reusable Components

The desktop architecture should provide reusable controls for:

- Data tables.
- Search fields.
- Forms.
- Dialogues.
- Notification panels.
- Status indicators.
- Currency display.
- Date and time selection.
- Customer selectors.
- Product selectors.
- Confirmation prompts.

## 9.5 Component Isolation

Version 1 internal components may operate within the trusted application process.

Third-party components must not automatically receive unrestricted access to the application process, filesystem or backend.

The future Component Runtime will provide controlled execution and isolation.

---

# 10. USER INTERFACE DESIGN SYSTEM

## 10.1 Purpose

A central design system ensures that Doku maintains consistent presentation across modules.

## 10.2 Design Tokens

Define central tokens for:

- Colours.
- Typography.
- Spacing.
- Borders.
- Corner radii.
- Elevation.
- Icon sizes.
- Control dimensions.

## 10.3 Themes

Initial themes:

- Light.
- Dark.
- System.

## 10.4 Typography

Support configurable font scaling.

Prioritise readability for operational environments.

## 10.5 Responsive Layout

Layouts must adapt to:

- Window size.
- Display resolution.
- Scaling.
- Available workspace area.

## 10.6 Shared Visual Language

A user should recognise common actions and controls across all Doku modules.

For example, save, cancel, search, approve and close should have consistent behaviour and presentation.

---

# 11. SCREEN ARCHITECTURE

## 11.1 Screen Organisation

Each major business function should have its own feature package.

Example:

Sales Module
    |
    +-- Sales Dashboard
    +-- New Sale
    +-- Sales History
    +-- Sale Details
    +-- Refund Processing

## 11.2 Screen Responsibilities

A screen should:

- Present information.
- Collect user input.
- Validate basic presentation requirements.
- Invoke application services.
- Display results.
- Handle loading and error states.

It must not become the location for all business rules.

## 11.3 Screen State

Standard states:

- Initial.
- Loading.
- Loaded.
- Empty.
- Submitting.
- Success.
- Error.
- Offline.
- Permission Denied.

## 11.4 Form Handling

Forms should support:

- Required fields.
- Field validation.
- Clear error messages.
- Confirmation for important operations.
- Protection against accidental duplicate submission.

---

# 12. API CLIENT ARCHITECTURE

## 12.1 Purpose

The API Client provides a single controlled communication interface between the desktop application and Django.

## 12.2 Responsibilities

- Build requests.
- Attach authentication.
- Attach business context.
- Handle timeouts.
- Process responses.
- Handle API errors.
- Support idempotency keys.
- Record request correlation IDs.
- Coordinate retries where safe.

## 12.3 API Client Structure

API Client
    |
    +-- Authentication Client
    +-- Business Context Client
    +-- Customer Client
    +-- Product Client
    +-- Inventory Client
    +-- Sales Client
    +-- Printing Client
    +-- Finance Client
    +-- Administration Client

## 12.4 Centralisation

Feature screens must use approved API client interfaces.

They must not independently construct unrestricted network requests.

## 12.5 Timeouts and Retries

Retries are permitted only when operation semantics make them safe.

Use idempotency keys for operations such as payment creation.

Do not blindly retry financial or inventory operations without duplicate protection.

---

# 13. LOCAL APPLICATION STATE

## 13.1 Purpose

Local state stores temporary application information needed for a responsive interface.

Examples:

- Active workspace.
- Current screen.
- Search filters.
- Open tabs.
- UI preferences.
- Temporary form state.
- Cached display information.

## 13.2 Separation

Distinguish:

1. UI state.
2. Session state.
3. Cached business data.
4. Pending local operations.
5. Authoritative backend records.

These categories must not be treated as interchangeable.

## 13.3 Persistence

Workspace preferences and user settings may be stored locally.

Business records must be persisted through the backend.

## 13.4 Cache Management

Cache entries should have:

- Data ownership.
- Expiry or invalidation rules.
- Business context.
- Version information where needed.

Sensitive cached information must be protected.

---

# 14. AUTHENTICATION AND SESSION MANAGEMENT

## 14.1 Login Screen

The login interface should support:

- Username or approved login identifier.
- Password.
- Login submission.
- Error display.
- Session restoration where permitted.

## 14.2 Session Management

The desktop application should:

- Store session credentials securely.
- Respect token or session expiry.
- Refresh credentials securely where supported.
- Clear credentials on logout.
- Revoke sessions through the backend where appropriate.

## 14.3 Credential Storage

Do not store plaintext passwords or long-lived secrets in ordinary configuration files.

Use operating system credential storage where available.

## 14.4 Session Lock

Support locking the application when required by business security policy.

---

# 15. BUSINESS CONTEXT MANAGEMENT

## 15.1 Purpose

A user may belong to multiple businesses, branches or departments.

The desktop application must maintain the currently selected context.

## 15.2 Context Selector

Display the active:

- Business.
- Branch.
- Department where relevant.

## 15.3 Context Changes

When the user changes business context:

1. Validate the selection with the backend.
2. Refresh permissions.
3. Clear or invalidate incompatible cached data.
4. Refresh relevant navigation.
5. Restore an appropriate workspace.

## 15.4 Security

A context selection in the interface is not proof of authority.

The backend must validate every protected operation.

---

# 16. BACKGROUND TASK MANAGEMENT

## 16.1 Purpose

Long-running work must not freeze the interface.

## 16.2 Examples

- Report generation.
- File processing.
- OCR.
- Document conversion.
- Backup.
- Large exports.
- AI-assisted document processing.

## 16.3 Task Manager

The desktop application should maintain a task manager responsible for:

- Submitting tasks.
- Tracking task identifiers.
- Retrieving status.
- Displaying progress.
- Reporting failures.
- Supporting cancellation where available.

## 16.4 UI Responsiveness

Long-running operations must execute outside the main UI thread.

## 16.5 Thread Safety

Kivy interface updates must be scheduled through the appropriate Kivy event-loop mechanisms.

Background workers must not directly modify UI widgets from arbitrary threads.

## 16.6 Task States

Queued
Running
Awaiting Approval
Completed
Failed
Cancelled

---

# 17. NOTIFICATION ARCHITECTURE

## 17.1 Notification Types

- Business notifications.
- Inventory alerts.
- Printing updates.
- Payment notifications.
- Approval requests.
- System notifications.
- Background task notifications.

## 17.2 Notification Centre

The notification centre should provide:

- Notification list.
- Read/unread status.
- Priority.
- Related business record.
- Timestamp.
- Available action.

## 17.3 Notification Actions

Where a notification provides an action, the backend must still enforce normal permissions.

---

# 18. SEARCH ARCHITECTURE

## 18.1 Global Search

Doku should provide one search entry point.

Version 1 search categories:

- Customers.
- Products.
- Services.
- Sales.
- Orders.
- Printing jobs.
- Suppliers.

## 18.2 Search Responsibilities

The desktop application manages search input and presentation.

The backend performs authorised record searches.

## 18.3 Search Results

Results should identify:

- Record type.
- Reference.
- Name or description.
- Relevant status.
- Navigation destination.

## 18.4 Permissions

Search must never reveal records the user is not authorised to access.

---

# 19. FILE MANAGEMENT

## 19.1 Desktop File Integration

Doku must interact with the operating system's file system through controlled application services.

## 19.2 Version 1 Capabilities

- Select files.
- Upload documents.
- Download authorised documents.
- Attach files to printing jobs.
- Open supported files through approved operating system associations.
- Export reports.
- Manage application-generated documents.

## 19.3 Safety

File operations must:

- Validate paths.
- Handle permissions.
- Avoid unsafe execution.
- Protect against path traversal.
- Confirm destructive actions.

## 19.4 Document Storage

The backend manages business document records and their ownership.

The desktop application handles authorised file selection and transfer.

---

# 20. PRINTING AND PERIPHERAL INTEGRATION

## 20.1 Purpose

Doku's initial market includes stationery and printing businesses.

Printing integration is therefore an important Version 1 capability.

## 20.2 Printing Architecture

Doku Printing Interface
       |
       v
Printing Service Adapter
       |
       v
Operating System Print Subsystem
       |
       v
Installed Printer Driver
       |
       v
Physical Printer

## 20.3 Responsibilities

- Identify available printers.
- Display printer status where available.
- Submit print jobs.
- Select paper size.
- Select orientation.
- Select colour mode.
- Set copy count.
- Report submission errors.

## 20.4 Scanner Integration

Scanner support should be introduced through tested operating system interfaces and compatible drivers.

## 20.5 Peripheral Abstraction

The application should use adapters so that printer and scanner integration can evolve without redesigning the business modules.

## 20.6 Version 1 Limitation

Printer and scanner capabilities vary by device, driver and operating system.

The implementation must validate actual hardware compatibility.

---

# 21. OFFLINE OPERATION

## 21.1 Local Backend

Doku V1 operates with a local Django backend.

The desktop application communicates with that local backend.

## 21.2 Internet Independence

Core business operations should continue without internet access.

## 21.3 Offline Indicators

Display clear connection states:

- Local backend connected.
- Local backend unavailable.
- Internet unavailable.
- Remote services unavailable.

## 21.4 Offline Business Operations

The application must not confuse internet connectivity with local backend availability.

## 21.5 Future Network Synchronisation

Future multi-computer and cloud deployments will introduce synchronisation services.

The desktop architecture should preserve the distinction between local pending operations and confirmed server records.

---

# 22. ERROR HANDLING AND RECOVERY

## 22.1 Error Categories

- Authentication errors.
- Permission errors.
- Validation errors.
- Backend errors.
- Database errors.
- Network errors.
- File errors.
- Peripheral errors.
- Unexpected application errors.

## 22.2 User Experience

Error messages should explain:

- What happened.
- Whether the operation succeeded.
- Whether the data was saved.
- What the user can safely do next.

## 22.3 Recovery

Where possible:

- Preserve form input.
- Allow safe retry.
- Restore the last workspace.
- Recover application state.
- Provide diagnostic identifiers.

## 22.4 Financial Operations

If a payment or financial operation times out, the interface must check the authoritative operation status before allowing a potentially duplicate submission.

---

# 23. CONFIGURATION MANAGEMENT

## 23.1 Configuration Categories

Application configuration:
- Application paths.
- Logging.
- Runtime settings.

User configuration:
- Theme.
- Font size.
- Workspace preferences.

Business configuration:
- Currency.
- Tax settings.
- Receipt preferences.
- Printing defaults.

## 23.2 Separation

Business configuration must be managed by the backend.

User interface preferences may be stored locally.

## 23.3 Environment Configuration

Development, testing and production settings must be separated.

Secrets must not be included in source-controlled configuration.

---

# 24. LOGGING AND DIAGNOSTICS

## 24.1 Logging Categories

- Application startup.
- Authentication.
- API communication.
- Background tasks.
- Peripheral operations.
- Application failures.
- Security-relevant events.

## 24.2 Privacy

Logs must not contain:

- Plaintext passwords.
- Authentication tokens.
- Private customer documents.
- Unnecessary sensitive business information.

## 24.3 Diagnostic Reports

An authorised user should be able to generate a diagnostic report containing safe technical information.

Business data should be excluded unless explicitly required and authorised.

---

# 25. SECURITY ARCHITECTURE

## 25.1 General Principle

The desktop application is not a trusted authority simply because it runs locally.

The backend must enforce important business and security rules.

## 25.2 Requirements

- Secure authentication.
- Protected credential storage.
- Controlled file access.
- Input validation.
- Permission-aware navigation.
- Secure API communication.
- Session management.
- Safe update process.
- Diagnostic privacy.
- Audit support.

## 25.3 Local Device Security

The application should detect relevant installation and service integrity problems.

Device registration and trust decisions remain under the platform security architecture.

## 25.4 Administrative Controls

Administrative actions must be authorised and audited.

---

# 26. PERFORMANCE AND RESOURCE MANAGEMENT

## 26.1 UI Responsiveness

The interface must remain responsive during:

- API communication.
- Report generation.
- File processing.
- Search.
- Background tasks.

## 26.2 Lazy Loading

Load large data sets and screens only when required.

## 26.3 Resource Cleanup

Close unused resources and release:

- File handles.
- Database-independent local connections.
- Printer handles.
- Worker processes.
- Temporary files.

## 26.4 Large Data

Use pagination and controlled loading.

Do not load entire business histories into memory unnecessarily.

---

# 27. MULTI-MONITOR SUPPORT

## 27.1 Long-Term Direction

Doku is intended to support movable components and multiple displays.

## 27.2 Version 1

The initial release should prioritise:

- Resizable application window.
- Resolution-aware layouts.
- Responsive workspace.
- Stable window restoration.

## 27.3 Future Capabilities

- Detached component windows.
- Multi-monitor workspace layouts.
- Cross-display movement.
- Display-specific profiles.
- Session restoration across display configurations.

## 27.4 Architectural Requirement

The component and workspace architecture must avoid assuming that every component permanently belongs to one fixed screen.

---

# 28. ACCESSIBILITY AND LOCALISATION

## 28.1 Accessibility

Support:

- Readable typography.
- Keyboard navigation.
- Clear visual states.
- Accessible contrast.
- Configurable scaling.
- Clear validation feedback.

## 28.2 Localisation

The application must support configurable:

- Language.
- Date format.
- Number format.
- Currency.
- Time zone.

## 28.3 Papua New Guinea

The initial business profile must be suitable for PNG business operations.

Currency and tax configuration must be verified against applicable requirements rather than hardcoded throughout the interface.

---

# 29. DESKTOP PACKAGING AND INSTALLATION

## 29.1 Packaging Objective

The Doku desktop application must be installable without requiring the user to manually configure a Python development environment.

## 29.2 Packaging Requirements

The installation package should include:

- Desktop application.
- Required Python runtime dependencies.
- Application assets.
- Configuration templates.
- Local service startup mechanism.
- Version information.
- Installation metadata.

## 29.3 Backend Deployment

The local Django backend must be installed and managed as part of the Doku deployment.

It must not require the user to manually start a development server.

## 29.4 Database Setup

The installer or first-run process should initialise the database and apply migrations safely.

## 29.5 Packaging Technology

PyInstaller may be evaluated for packaging.

Packaging must be tested with Kivy, KivyMD, Django and all required native dependencies.

---

# 30. APPLICATION UPDATES

## 30.1 Update Requirements

Doku must support controlled application updates.

## 30.2 Update Process

1. Identify available update.
2. Verify update authenticity.
3. Check compatibility.
4. Back up required data.
5. Apply database migrations.
6. Install application update.
7. Verify successful startup.
8. Provide recovery or rollback where supported.

## 30.3 Database Compatibility

An application update must not silently destroy business records.

Database migration and rollback procedures must be tested.

## 30.4 Future Update Infrastructure

Centralised Doku update distribution may be introduced as the platform matures.

---

# 31. TESTING STRATEGY

## 31.1 Unit Testing

Test:

- Application services.
- State management.
- Navigation logic.
- Validation presentation.
- API client behaviour.

## 31.2 Integration Testing

Test:

- Desktop to local Django API.
- Authentication.
- Business context switching.
- Printing submission.
- File upload and download.
- Background tasks.

## 31.3 UI Testing

Test:

- Screen navigation.
- Form workflows.
- Dialogues.
- Workspace restoration.
- Error presentation.
- Responsive layouts.

## 31.4 Hardware Testing

Test actual supported:

- Printers.
- Scanners.
- Display configurations.

## 31.5 Reliability Testing

Test:

- Application shutdown.
- Backend interruption.
- Database unavailability.
- Interrupted file transfer.
- Failed print submission.
- Application update failure.

---

# 32. IMPLEMENTATION SEQUENCE

Phase 1: Application Foundation
- Python project structure.
- KivyMD startup.
- Configuration.
- Logging.
- Main window.

Phase 2: Backend Connection
- Local Django service.
- API client.
- Health checks.
- Error handling.

Phase 3: Authentication
- Login screen.
- Session handling.
- User identity.
- Business context.

Phase 4: Application Shell
- Navigation.
- Command bar.
- Workspace area.
- Activity centre.

Phase 5: Core Business Screens
- Dashboard.
- Customers.
- Products.
- Inventory.
- POS.

Phase 6: Printing and Orders
- Printing jobs.
- Order screens.
- File attachments.
- Printer integration.

Phase 7: Finance and Reports
- Expenses.
- Cash summary.
- Financial reports.
- Sales reports.

Phase 8: Workspace and User Experience
- Workspace profiles.
- Saved layouts.
- Preferences.
- Improved navigation.

Phase 9: Packaging
- Installer.
- Backend management.
- Database initialisation.
- Application updates.

Phase 10: Validation
- Integration tests.
- Security tests.
- Hardware tests.
- Pilot deployment.

---

# 33. ACCEPTANCE CRITERIA

The Version 1 desktop architecture is acceptable when:

1. Doku launches reliably.
2. The local backend starts and is reachable.
3. Login and logout work.
4. Business context is validated.
5. Permissions control access.
6. Navigation works consistently.
7. The API client is centralised.
8. Core screens are modular.
9. Long-running tasks do not freeze the UI.
10. Errors are handled clearly.
11. Core business operations work offline.
12. Printing integration works on supported hardware.
13. Workspace state can be restored.
14. Application settings are stored appropriately.
15. The application can be packaged and installed.
16. Business records remain protected during updates.

---

# 34. FUTURE EXPANSION

The architecture should support future additions:

- Full Doku Workspace Manager.
- Detachable components.
- Multi-monitor operation.
- Creative Studio.
- AI-assisted interfaces.
- Agent Studio.
- Component Runtime.
- Third-party component ecosystem.
- Mobile companion.
- Independent web application.
- Advanced file management.
- Doku System Guardian.
- Doku Intelligence Platform.

Future capabilities should integrate through established application services and APIs rather than introducing uncontrolled dependencies into the desktop shell.

---

# 35. FINAL ARCHITECTURE

The Doku desktop port (after the web-first V1 client) will use a modular Python desktop application built with KivyMD.

The application will be organised around a central shell, navigation system, workspace manager and modular business screens.

A dedicated API client will communicate with the local Django REST backend.

Presentation logic will remain separate from authoritative business rules.

The application will support local-first operation, controlled background tasks, secure sessions, printing integration, reusable components and recoverable workspace state.

The architecture will provide a foundation for Doku's longer-term vision as a universal business operating environment.

**The Doku desktop application is the user's operational gateway to the entire Doku ecosystem.**

---

END OF DOCUMENT

DOKUAI
DOKU V1 DESKTOP APPLICATION ARCHITECTURE
