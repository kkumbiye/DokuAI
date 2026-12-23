
# DOKU V1
# PROJECT STRUCTURE AND CODEBASE ARCHITECTURE

Version: 1.0
Company: DokuAI
Product: Doku
Document Type: Software Engineering Specification
Status: Foundational Codebase Design
Target Release: Doku Version 1.0

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is `apps/web` (local browser client served by Django; Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. `apps/desktop` is the Kivy/KivyMD desktop and mobile port, paused. The repository now includes `docs/specifications/`, `docs/agents/`, `docs/design/mockups/` and `docs/archive/`; see `docs/architecture/FOLDER_STRUCTURE_BLUEPRINT.md`.

---

# TABLE OF CONTENTS

1. Introduction
2. Codebase Design Objectives
3. Architectural Decisions
4. Repository Structure
5. Root Directory
6. Desktop Application Structure
7. Backend Application Structure
8. Django Project Structure
9. Business Module Architecture
10. Shared Application Services
11. API Architecture
12. Database and Model Organisation
13. Component Architecture
14. User Interface Architecture
15. Configuration Management
16. Dependency Management
17. Naming Conventions
18. Coding Standards
19. Import and Dependency Rules
20. Testing Structure
21. Documentation Structure
22. Asset Management
23. Logging and Diagnostics
24. Security and Secrets
25. Build and Release Structure
26. Development Environments
27. Git and Version Control
28. Code Quality
29. Implementation Sequence
30. Acceptance Criteria
31. Future Expansion
32. Final Codebase Architecture

---

# 1. INTRODUCTION

## 1.1 Purpose

This document defines the physical and logical organisation of the Doku Version 1 software project.

It establishes:

- Repository organisation.
- Python package structure.
- Desktop application organisation.
- Django backend organisation.
- Business module boundaries.
- Shared services.
- Naming conventions.
- Dependency rules.
- Testing organisation.
- Documentation organisation.

## 1.2 Why This Document Matters

Doku is intended to become a large software platform.

Without a defined codebase architecture, development can become disorganised.

Typical problems include:

- Very large Python files.
- Duplicate business logic.
- Circular imports.
- Uncontrolled dependencies.
- Database logic inside interface screens.
- Modules becoming tightly coupled.
- Difficult testing.
- Difficult maintenance.

The codebase must be designed to prevent these problems.

## 1.3 Architectural Principle

Every part of Doku must have a clearly defined responsibility.

The desktop application, backend, business modules and shared services must be separated logically.

---

# 2. CODEBASE DESIGN OBJECTIVES

CB-001: Clear project organisation.

CB-002: Modular Python packages.

CB-003: Separation of frontend and backend.

CB-004: Reusable application services.

CB-005: Independent business module boundaries.

CB-006: Consistent naming conventions.

CB-007: Testable business operations.

CB-008: Controlled dependencies.

CB-009: Maintainable database models.

CB-010: Documentation alongside development.

CB-011: Future component compatibility.

CB-012: Scalable development structure.

---

# 3. ARCHITECTURAL DECISIONS

## 3.1 Language

Python is the primary implementation language for Version 1.

## 3.2 Desktop

Kivy and KivyMD.

## 3.3 Backend

Django and Django REST Framework.

## 3.4 Architecture

Modular monolith.

The initial system will run as one coordinated product with logically separated modules.

It will not begin as dozens of independently deployed microservices.

## 3.5 Database

SQLite for the initial single-computer prototype.

PostgreSQL for multi-user and server deployments.

## 3.6 API

REST and JSON.

## 3.7 Testing

Pytest may be evaluated alongside Django's testing facilities.

## 3.8 Dependency Management

Use a controlled dependency declaration and lockfile.

The exact packaging tool should be selected and validated before implementation.

---

# 4. REPOSITORY STRUCTURE

## 4.1 Repository Name

doku

## 4.2 Proposed Root Structure

doku/
|
+-- README.md
+-- LICENSE
+-- pyproject.toml
+-- .gitignore
+-- .env.example
|
+-- docs/
|
+-- apps/
|   |
|   +-- web/                  (V1 local browser client)
|   |
|   +-- desktop/              (Kivy desktop/mobile port, paused)
|   |
|   +-- backend/
|   |
|   +-- local_services/
|
+-- packages/
|   |
|   +-- doku_core/
|   +-- doku_sdk/
|   +-- doku_ui/
|   +-- doku_shared/
|
+-- tests/
|
+-- scripts/
|
+-- deployment/
|
+-- tools/

This structure separates executable applications from reusable Python packages.

## 4.3 Root Responsibilities

README.md:
Project overview and development instructions.

pyproject.toml:
Project metadata and dependency/tool configuration.

.env.example:
Example environment configuration without real secrets.

docs/:
Architecture and product documentation.

apps/:
Executable applications.

packages/:
Reusable internal Python packages.

tests/:
Cross-package and system-level tests.

scripts/:
Development and maintenance scripts.

deployment/:
Installation and deployment resources.

tools/:
Developer utilities.

---

# 5. ROOT DIRECTORY

## 5.1 Documentation

docs/
|
+-- architecture/
+-- engineering/
+-- database/
+-- api/
+-- security/
+-- user_guides/
+-- decisions/
+-- release_notes/

## 5.2 Development Scripts

scripts/
|
+-- setup/
+-- database/
+-- development/
+-- testing/
+-- packaging/
+-- maintenance/

## 5.3 Deployment

deployment/
|
+-- desktop/
+-- backend/
+-- database/
+-- installers/
+-- configuration/

Deployment files must not contain production secrets.

---

# 6. DESKTOP APPLICATION STRUCTURE

## 6.1 Purpose

The desktop port (`apps/desktop`) contains the KivyMD interface and desktop-specific coordination logic. It is paused while the web-first V1 client (`apps/web`) is built. The web client contains Django templates, HTMX views, static assets and presentation-only logic; see `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`.

## 6.2 Proposed Structure

apps/desktop/
|
+-- main.py
|
+-- doku_desktop/
    |
    +-- __init__.py
    |
    +-- bootstrap/
    |   +-- startup.py
    |   +-- shutdown.py
    |   +-- health_check.py
    |
    +-- application/
    |   +-- app.py
    |   +-- application_state.py
    |   +-- lifecycle.py
    |
    +-- shell/
    |   +-- main_shell.py
    |   +-- navigation.py
    |   +-- command_bar.py
    |   +-- activity_centre.py
    |   +-- assistant_panel.py
    |
    +-- workspaces/
    |   +-- workspace_manager.py
    |   +-- workspace_registry.py
    |   +-- workspace_layout.py
    |   +-- workspace_profiles.py
    |   +-- session_manager.py
    |
    +-- modules/
    |   |
    |   +-- dashboard/
    |   +-- pos/
    |   +-- customers/
    |   +-- products/
    |   +-- inventory/
    |   +-- suppliers/
    |   +-- orders/
    |   +-- printing/
    |   +-- procurement/
    |   +-- finance/
    |   +-- reports/
    |   +-- administration/
    |
    +-- services/
    |   +-- authentication_service.py
    |   +-- business_context_service.py
    |   +-- notification_service.py
    |   +-- search_service.py
    |   +-- task_service.py
    |   +-- file_service.py
    |   +-- printing_service.py
    |
    +-- api/
    |   +-- api_client.py
    |   +-- api_configuration.py
    |   +-- authentication_client.py
    |   +-- error_handler.py
    |   +-- request_manager.py
    |   +-- endpoints/
    |
    +-- state/
    |   +-- session_state.py
    |   +-- workspace_state.py
    |   +-- user_preferences.py
    |   +-- cache_manager.py
    |
    +-- ui/
    |   +-- components/
    |   +-- layouts/
    |   +-- dialogs/
    |   +-- forms/
    |   +-- tables/
    |   +-- navigation/
    |   +-- themes/
    |
    +-- integrations/
    |   +-- operating_system/
    |   +-- printers/
    |   +-- scanners/
    |   +-- files/
    |
    +-- resources/
    |   +-- icons/
    |   +-- images/
    |   +-- fonts/
    |   +-- translations/
    |
    +-- configuration/
    |
    +-- logging/

## 6.3 Desktop Module Structure

Each feature module should follow a consistent structure.

Example:

modules/pos/
|
+-- __init__.py
+-- screens/
|   +-- pos_screen.py
|   +-- sales_history_screen.py
|   +-- sale_details_screen.py
|
+-- components/
|   +-- product_search.py
|   +-- cart_panel.py
|   +-- payment_panel.py
|
+-- services/
|   +-- pos_ui_service.py
|
+-- state/
|   +-- pos_state.py
|
+-- viewmodels/
|   +-- pos_viewmodel.py
|
+-- resources/

A module should contain only the interface and coordination logic needed by that feature.

Authoritative sales calculations and transaction rules remain in the backend.

---

# 7. BACKEND APPLICATION STRUCTURE

## 7.1 Purpose

The backend owns business operations, data validation, permissions and authoritative records.

## 7.2 Proposed Structure

apps/backend/
|
+-- manage.py
|
+-- doku_backend/
|   |
|   +-- __init__.py
|   +-- settings/
|   +-- urls.py
|   +-- asgi.py
|   +-- wsgi.py
|
+-- modules/
|   |
|   +-- identity/
|   +-- organisation/
|   +-- authority/
|   +-- customers/
|   +-- products/
|   +-- services_catalogue/
|   +-- suppliers/
|   +-- inventory/
|   +-- sales/
|   +-- payments/
|   +-- orders/
|   +-- printing/
|   +-- procurement/
|   +-- finance/
|   +-- administration/
|   +-- notifications/
|   +-- documents/
|   +-- reporting/
|   +-- audit/
|   +-- configuration/
|
+-- platform/
|   |
|   +-- api/
|   +-- authentication/
|   +-- business_context/
|   +-- database/
|   +-- events/
|   +-- tasks/
|   +-- security/
|   +-- monitoring/
|
+-- tests/

## 7.3 Backend Module Responsibilities

Each module owns its domain logic.

For example:

Inventory:
- Stock records.
- Stock movements.
- Stock adjustments.
- Stocktake.
- Reorder rules.

Sales:
- Sales transactions.
- Sale items.
- Discounts.
- Returns.
- Sales lifecycle.

Finance:
- Accounts.
- Journal entries.
- Financial posting.
- Expenses.
- Financial reporting foundations.

Modules communicate through defined service interfaces rather than accessing each other's internal implementation.

---

# 8. DJANGO PROJECT STRUCTURE

## 8.1 Django Configuration

doku_backend/settings/
|
+-- __init__.py
+-- base.py
+-- development.py
+-- testing.py
+-- production.py

## 8.2 Settings Responsibilities

base.py:
Common settings.

development.py:
Local development configuration.

testing.py:
Test environment configuration.

production.py:
Production security and deployment settings.

## 8.3 URL Configuration

The root URL configuration should include versioned API routes.

Example:

/api/v1/auth/
/api/v1/customers/
/api/v1/products/
/api/v1/inventory/
/api/v1/sales/
/api/v1/printing/
/api/v1/finance/

The URL configuration should remain readable and should not contain business logic.

---

# 9. BUSINESS MODULE ARCHITECTURE

## 9.1 Standard Module Structure

Each backend business module should follow a consistent internal structure.

Example:

modules/customers/
|
+-- __init__.py
+-- apps.py
+-- models.py
+-- admin.py
|
+-- api/
|   +-- serializers.py
|   +-- views.py
|   +-- urls.py
|   +-- permissions.py
|
+-- services/
|   +-- customer_service.py
|   +-- customer_account_service.py
|
+-- selectors/
|   +-- customer_selectors.py
|
+-- events/
|   +-- event_handlers.py
|
+-- tests/
    +-- test_models.py
    +-- test_api.py
    +-- test_services.py

## 9.2 Models

Define persistent domain entities and database relationships.

## 9.3 Serializers

Validate and transform API input and output.

## 9.4 Views

Receive requests and coordinate the appropriate service or selector.

## 9.5 Services

Contain business operations and transaction coordination.

## 9.6 Selectors

Contain reusable read and query logic.

## 9.7 Permissions

Contain domain-specific access checks where needed.

## 9.8 Events

Publish or handle domain events through approved infrastructure.

## 9.9 Tests

Verify models, API contracts, permissions and business services.

---

# 10. SHARED APPLICATION SERVICES

## 10.1 Purpose

Some capabilities are shared across multiple modules.

They must not be duplicated independently.

## 10.2 Initial Shared Services

Identity Service:
Authenticated user identity.

Organisation Service:
Businesses, branches and organisational structures.

Authority Service:
Permissions and approvals.

Business Context Service:
Active business and branch resolution.

Audit Service:
Records significant operations.

Event Service:
Coordinates internal event publication.

Task Service:
Tracks background work.

Document Service:
Manages document metadata and access.

Configuration Service:
Manages platform and business configuration.

## 10.3 Ownership

Each service must have a defined owner.

Business modules use approved service interfaces rather than modifying another service's records directly.

---

# 11. API ARCHITECTURE

## 11.1 Structure

Each business module owns its API endpoints.

Example:

customers/api/
products/api/
inventory/api/
sales/api/

## 11.2 API Rules

- All endpoints use the versioned API namespace.
- Serializers validate request data.
- Views remain thin.
- Services perform business operations.
- Permissions are enforced server-side.
- Responses follow the API specification.

## 11.3 API Documentation

OpenAPI schema generation must be part of the backend development process.

---

# 12. DATABASE AND MODEL ORGANISATION

## 12.1 Ownership

Database models belong to their owning domain modules.

## 12.2 Cross-Module Relationships

Modules may reference entities owned by other modules.

They must not duplicate the same entity model.

## 12.3 Migrations

Each Django application manages its migrations.

Migration files must be version controlled.

## 12.4 Financial Data

Financial records must use controlled posting services.

Posted financial transactions are immutable under ordinary operations.

## 12.5 Inventory Data

Inventory movements must be recorded through inventory services.

Stock balances must not be directly overwritten by unrelated modules.

---

# 13. COMPONENT ARCHITECTURE

## 13.1 Version 1

Internal modules are trusted first-party application modules.

They use established desktop and backend interfaces.

## 13.2 Future Doku Components

Future components will use the Doku Component Standard and SDK.

## 13.3 Component Metadata

A future component manifest should identify:

- Component ID.
- Name.
- Version.
- Developer.
- Dependencies.
- Required permissions.
- Supported execution model.
- API compatibility.

## 13.4 Third-Party Isolation

Third-party components must not receive unrestricted access to the trusted desktop or backend process.

The future runtime must provide appropriate OS-level isolation.

---

# 14. USER INTERFACE ARCHITECTURE

## 14.1 UI Package

Reusable controls belong in the shared UI package.

## 14.2 Module Screens

Feature-specific screens belong in their respective desktop module.

## 14.3 ViewModels

ViewModels coordinate screen state and application services.

They must not become a second location for authoritative backend business rules.

## 14.4 UI Resource Files

KV files may be used for layouts where they improve separation of presentation and Python logic.

Do not force every screen into KV or every screen into Python.

Use a consistent convention within each feature.

---

# 15. CONFIGURATION MANAGEMENT

## 15.1 Configuration Categories

- Application configuration.
- Environment configuration.
- User preferences.
- Business configuration.
- Runtime configuration.

## 15.2 Environment Separation

Development, testing and production configurations must remain separate.

## 15.3 Secrets

Credentials and secrets must not be committed to source control.

## 15.4 Configuration Validation

The application should validate essential configuration during startup and provide understandable diagnostic errors.

---

# 16. DEPENDENCY MANAGEMENT

## 16.1 Principle

Every external dependency must have a clear purpose.

## 16.2 Requirements

- Declare dependencies centrally where practical.
- Pin and lock tested versions.
- Review security advisories.
- Avoid unnecessary libraries.
- Separate development dependencies from runtime dependencies.
- Test packaging with native dependencies.

## 16.3 Candidate Tools

Potential tools include:

- Django.
- Django REST Framework.
- Kivy.
- KivyMD.
- PostgreSQL driver.
- Pytest.
- HTTP client library.
- Logging utilities.
- Packaging tools.

Specific versions must be validated before implementation.

## 16.4 Dependency Review

A new dependency should be evaluated for:

- Maintenance.
- Licence.
- Security.
- Compatibility.
- Package size.
- Long-term suitability.

---

# 17. NAMING CONVENTIONS

## 17.1 Python Files

Use lowercase snake_case.

Examples:

customer_service.py
inventory_manager.py
printing_job_service.py

## 17.2 Classes

Use PascalCase.

Examples:

CustomerService
InventoryManager
PrintingJobService

## 17.3 Functions

Use snake_case.

Examples:

create_customer()
calculate_stock_balance()
complete_printing_job()

## 17.4 Constants

Use uppercase snake_case.

Examples:

DEFAULT_PAGE_SIZE
MAX_UPLOAD_SIZE
API_VERSION

## 17.5 Variables

Use descriptive snake_case names.

Avoid unexplained abbreviations.

## 17.6 Django Models

Use singular PascalCase class names.

Examples:

Customer
Product
StockMovement
PrintingJob

## 17.7 API Resources

Use plural lowercase names.

Examples:

/customers/
/products/
/printing/jobs/

---

# 18. CODING STANDARDS

## 18.1 General

- Follow PEP 8 conventions.
- Use descriptive names.
- Prefer small focused functions.
- Avoid unnecessary duplication.
- Add type hints where practical.
- Document complex behaviour.
- Keep modules focused.

## 18.2 Functions

A function should have one clear responsibility.

## 18.3 Classes

Classes should represent meaningful responsibilities rather than merely grouping unrelated functions.

## 18.4 Error Handling

Handle expected failures explicitly.

Do not silently suppress important exceptions.

## 18.5 Financial Logic

Use Decimal for monetary calculations.

Never use binary floating-point arithmetic as the authoritative financial representation.

## 18.6 Time

Use timezone-aware timestamps.

## 18.7 Database Operations

Use transactions where business operations require atomicity.

---

# 19. IMPORT AND DEPENDENCY RULES

## 19.1 General Direction

Desktop:
    UI -> Application Services -> API Client

Backend:
    API -> Domain Services -> Models / Database

## 19.2 Restrictions

- Client modules (web or desktop) must not import backend Django models.
- UI screens and web views must call backend services/selectors and must not write business tables directly.
- Backend business services must not depend on KivyMD, web templates or any client.
- Domain modules must not create circular dependencies.
- Shared packages must not depend on application-specific screens.
- Third-party components must use approved interfaces.

## 19.3 Cross-Module Communication

Prefer explicit service interfaces and events.

Avoid importing another module's private implementation.

## 19.4 Shared Package Rule

Shared packages should contain genuinely reusable functionality.

Do not turn them into miscellaneous folders for unrelated code.

---

# 20. TESTING STRUCTURE

## 20.1 Test Organisation

Each module maintains its own tests.

Cross-module tests belong in the project-level integration suite.

## 20.2 Backend Tests

Test:

- Models.
- Serializers.
- API endpoints.
- Permissions.
- Business services.
- Transactions.
- Events.

## 20.3 Desktop Tests

Test:

- Navigation.
- State management.
- API client.
- ViewModels.
- User interaction.
- Error handling.

## 20.4 Integration Tests

Test:

- Desktop-to-backend communication.
- Sales transactions.
- Inventory changes.
- Printing workflows.
- Payment operations.
- Authentication and permissions.

## 20.5 Test Data

Use controlled test fixtures and factories.

Never use production business data in ordinary development tests.

---

# 21. DOCUMENTATION STRUCTURE

## 21.1 Documentation Categories

docs/
|
+-- README.md
+-- specifications/
|   +-- v1/
|   +-- v0/
|   +-- design/
+-- agents/
+-- architecture/
+-- engineering/
|   +-- plans/
+-- database/
+-- api/
+-- security/
+-- development/
+-- deployment/
+-- testing/
+-- user_guides/
+-- decisions/
+-- design/
|   +-- mockups/
+-- archive/

## 21.2 Architecture Decision Records

Significant technical decisions should be recorded.

Each decision should include:

- Decision ID.
- Title.
- Date.
- Status.
- Context.
- Decision.
- Alternatives.
- Consequences.

## 21.3 Documentation Versioning

Engineering documents should have:

- Filename.
- Version.
- Status.
- Date.
- Change history.

---

# 22. ASSET MANAGEMENT

## 22.1 Desktop Assets

Store interface assets in the desktop resource structure.

## 22.2 Asset Categories

- Icons.
- Images.
- Fonts.
- Illustrations.
- Translations.
- Templates.

## 22.3 Naming

Use descriptive filenames.

Avoid generic names such as image1.png.

## 22.4 Licensing

Third-party assets must have documented licence and usage rights.

---

# 23. LOGGING AND DIAGNOSTICS

## 23.1 Logging

Use Python's standard logging facilities as the initial logging foundation.

## 23.2 Categories

- Desktop.
- Backend.
- API.
- Database.
- Authentication.
- Printing.
- Background tasks.
- Security.

## 23.3 Privacy

Logs must not expose passwords, tokens or unnecessary private business information.

## 23.4 Diagnostics

Provide structured diagnostic information for support and development.

---

# 24. SECURITY AND SECRETS

## 24.1 Source Control

Never commit:

- Production credentials.
- Private keys.
- Access tokens.
- Real customer exports.
- Production database files.
- Private backup archives.

## 24.2 Environment Files

Use .env.example for documentation.

Keep actual secret-bearing environment files outside source control.

## 24.3 Package Security

Review dependencies and scan release packages.

## 24.4 Database Security

Protect database files and backups through appropriate operating system permissions and encryption where required.

---

# 25. BUILD AND RELEASE STRUCTURE

## 25.1 Build Process

The build process should:

1. Validate dependencies.
2. Run tests.
3. Validate configuration.
4. Build the desktop package.
5. Prepare backend resources.
6. Validate application startup.
7. Generate release metadata.
8. Package the installer.

## 25.2 Release Channels

Initial development channels:

- Development.
- Testing.
- Stable.

## 25.3 Release Metadata

Each release should record:

- Version.
- Build identifier.
- Build date.
- Supported database version.
- API compatibility.
- Dependency information.

---

# 26. DEVELOPMENT ENVIRONMENTS

## 26.1 Development

Local source code and development configuration.

## 26.2 Testing

Controlled test database and test configuration.

## 26.3 Pilot

A realistic deployment environment for the initial business pilot.

## 26.4 Production

A properly secured installation for business use.

## 26.5 Separation

Development and testing must not accidentally connect to production business data.

---

# 27. GIT AND VERSION CONTROL

## 27.1 Repository

Use Git for source code version control.

## 27.2 Main Branches

main:
Stable reviewed code.

develop:
Integration of ongoing development.

Feature branches:
Individual features or changes.

## 27.3 Commit Messages

Use descriptive commit messages.

Examples:

feat(pos): add sale creation workflow
fix(inventory): correct stock adjustment validation
docs(api): update payment endpoint contract
test(finance): add journal balancing tests

## 27.4 Releases

Use version tags for stable releases.

## 27.5 Protected Files

Do not commit generated build outputs, temporary files or secrets.

---

# 28. CODE QUALITY

## 28.1 Quality Checks

The project should introduce automated checks for:

- Formatting.
- Linting.
- Type checking where practical.
- Unit tests.
- Integration tests.
- Dependency security.
- Build validation.

## 28.2 Candidate Tools

Potential tools:

- Ruff.
- Pytest.
- MyPy or another type checker.
- Dependency vulnerability scanner.

Tool versions and compatibility must be validated.

## 28.3 Quality Gate

A change should not be accepted into the stable branch if critical tests fail.

---

# 29. IMPLEMENTATION SEQUENCE

Phase 1:
Create the repository and root structure.

Phase 2:
Establish Python project configuration.

Phase 3:
Create reusable shared packages.

Phase 4:
Create the Django backend project.

Phase 5:
Implement identity and organisation modules.

Phase 6:
Create the local browser client shell (Django templates + HTMX + Tailwind CSS).

Phase 7:
Wire the web client to backend services. Keep `/api/v1/` for the later Kivy desktop/mobile port.

Phase 8:
Implement the first business modules.

Phase 9:
Introduce automated testing and quality checks.

Phase 10:
Prepare packaging and deployment.

The exact module order should follow the Doku V1 development plan and its dependencies.

---

# 30. ACCEPTANCE CRITERIA

The codebase architecture is accepted when:

1. Repository structure is established.
2. Desktop and backend are separated.
3. Reusable packages are defined.
4. Business modules have consistent structures.
5. API boundaries are established.
6. Database ownership is clear.
7. Naming conventions are documented.
8. Dependency rules are documented.
9. Testing structure exists.
10. Documentation structure exists.
11. Secrets are excluded from source control.
12. Build and release organisation is established.

---

# 31. FUTURE EXPANSION

The codebase must be able to accommodate:

- Doku Component SDK.
- Component Runtime.
- Creative Studio.
- Doku Intelligence Platform.
- Doku Agent Studio.
- Doku Autonomous Intelligence System.
- Workspace Manager.
- Marketing.
- Fleet and Logistics.
- Security Centre.
- Multi-branch deployment.
- Cloud and hybrid deployment.

These future capabilities should be introduced through deliberate architectural extensions.

They should not be implemented prematurely inside Version 1.

---

# 32. FINAL CODEBASE ARCHITECTURE

Doku Version 1 will use a structured Python repository containing a separate desktop application, Django backend, reusable internal packages, testing infrastructure and documentation.

The desktop application will own presentation and desktop interaction.

The backend will own business operations and authoritative data.

Business modules will follow consistent internal structures and communicate through defined service and API boundaries.

Shared functionality will be placed in reusable packages only where appropriate.

The architecture will prioritise clarity, testability, maintainability and incremental development.

**The Doku codebase must be organised to support both a practical first release and the long-term evolution of Doku into a universal intelligent business operating environment.**

---

END OF DOCUMENT

DOKUAI
DOKU V1 PROJECT STRUCTURE AND CODEBASE ARCHITECTURE
