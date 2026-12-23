
# DOKU V1
# DEVELOPER SETUP AND ENVIRONMENT CONFIGURATION GUIDE

Version: 1.0
Status: Baseline Development Specification
Company: DokuAI
Product: Doku
Release: V1.0

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. Development Environment Objectives
3. Technology Stack
4. Development Hardware and Operating System
5. Required Software
6. Python Environment Management
7. Git and Source Control
8. Repository Setup
9. Project Configuration
10. Dependency Management
11. KivyMD Desktop Environment
12. Django Backend Environment
13. Database Configuration
14. Desktop-to-Backend Communication
15. Environment Variables and Secrets
16. Application Startup and Shutdown
17. Development Tools and Extensions
18. Logging and Debugging
19. Testing Environment
20. Code Quality Standards
21. Development Scripts
22. Local Development Workflow
23. Dependency and Version Management
24. Security Requirements
25. Common Development Problems
26. Development Environment Acceptance Criteria
27. Initial Setup Sequence
28. Future Environment Expansion

---

# 1. INTRODUCTION

Doku is being developed as a modular business operating environment.

The first release will use:

- Python for application development.
- KivyMD for the desktop interface.
- Django for backend services.
- Django REST Framework for API communication.
- SQLite for an initial single-computer prototype.
- PostgreSQL for later multi-user deployments.
- Git for source control.

The initial development environment must be straightforward enough for a small development team or individual developer to maintain.

The architecture must also preserve a path toward more advanced deployments.

## 1.1 Purpose

This guide defines:

1. Software required to develop Doku.
2. Python installation and configuration.
3. Virtual environment management.
4. Repository setup.
5. Desktop development setup.
6. Backend development setup.
7. Database configuration.
8. Environment configuration.
9. Development commands.
10. Testing and debugging.
11. Development workflow.

## 1.2 Important Architecture Principle

Doku V1 is a Python modular monolith with separate desktop and backend applications.

It is not a microservices architecture.

The desktop application and Django backend run as separate application processes, but share one repository and a clearly defined API boundary.

---

# 2. DEVELOPMENT ENVIRONMENT OBJECTIVES

The development environment must satisfy the following objectives.

## 2.1 Reproducibility

A developer should be able to:

- Obtain the Doku source code.
- Install the required Python version.
- Create a virtual environment.
- Install locked dependencies.
- Configure environment variables.
- Initialise the database.
- Run the backend.
- Run the desktop application.
- Execute tests.

## 2.2 Separation

The environment must separate:

- Source code.
- Python dependencies.
- Configuration.
- Application data.
- Database files.
- Logs.
- Temporary files.
- Build outputs.

## 2.3 Maintainability

The development environment must avoid unnecessary infrastructure.

V1 does not initially require:

- Kubernetes.
- Microservices.
- Distributed message brokers.
- Cloud GPU servers.
- Complex deployment orchestration.

These technologies may be introduced when a demonstrated requirement justifies them.

## 2.4 Scalability

The development environment must preserve future compatibility with:

- PostgreSQL.
- Multi-user deployments.
- Local network deployment.
- Cloud services.
- Independent web applications.
- AI service integration.

---

# 3. TECHNOLOGY STACK

## 3.1 Primary Stack

| Area | Technology |
|---|---|
| Programming language | Python |
| V1 client interface | Local browser client (Django templates + HTMX + Tailwind CSS) |
| Desktop/mobile port interface | KivyMD (paused) |
| Desktop/mobile port UI framework | Kivy |
| Backend | Django |
| API | Django REST Framework |
| API format | JSON |
| Initial database | SQLite |
| Multi-user database | PostgreSQL |
| Source control | Git |
| Automated testing | pytest and Django test tools |
| API documentation | OpenAPI-compatible tooling |
| Dependency management | Python packaging and lock files |

## 3.2 Technology Responsibilities

### Python

Used for:

- Desktop application.
- Backend.
- Business services.
- API integration.
- Automation.
- Testing.
- Local system integration.

### Web client (V1)

Used for:

- Local browser interface served by the local Django backend.
- Django templates, HTMX interactions and Tailwind CSS styling.
- Forms, lists, navigation, dialogs and feedback.
- Small vanilla JavaScript enhancements (including Web Animations API motion).

### KivyMD (later desktop/mobile port)

Used for:

- Application shell.
- Navigation.
- Screen rendering.
- Forms.
- Tables and lists.
- Dialogs.
- User interaction.
- Workspace interface.

### Django

Used for:

- Business logic.
- Authentication.
- Permissions.
- Database access.
- Data validation.
- Financial and inventory services.
- API endpoints.
- Background task coordination.

### Django REST Framework

Used for:

- API endpoints.
- Request validation.
- Serialisation.
- Authentication integration.
- Permission enforcement.
- API responses.

### SQLite

Used for the initial single-computer prototype.

### PostgreSQL

Used when Doku requires a multi-user server or network deployment.

SQLite must not be used as a shared database over a network filesystem.

---

# 4. DEVELOPMENT HARDWARE AND OPERATING SYSTEM

## 4.1 Initial Operating System

Windows is the proposed first development and pilot target.

The architecture should avoid unnecessary Windows-specific dependencies.

Operating-system-specific functionality must be isolated behind service adapters.

## 4.2 Development Hardware

Recommended development workstation characteristics:

- 64-bit processor.
- At least 8 GB RAM as a practical starting point.
- 16 GB RAM preferred for comfortable development.
- SSD storage.
- Reliable backup storage.
- Display resolution suitable for desktop UI development.

These are planning recommendations, not verified minimum requirements for every dependency.

## 4.3 Development Storage

Keep source code separate from important application data.

Example:

C:\DokuDevelopment\
    source\
    environments\
    development_data\
    logs\
    backups\
    build_outputs\

The actual application must use configurable data directories rather than assuming that the working directory is the correct location.

---

# 5. REQUIRED SOFTWARE

The developer should install the following software.

## 5.1 Python

Install a currently supported 64-bit Python release compatible with the selected Kivy, KivyMD and Django dependencies.

Do not automatically select the newest Python release without checking framework compatibility.

Verify installation:

python --version

Verify pip:

python -m pip --version

## 5.2 Git

Install Git for Windows.

Verify:

git --version

Configure identity:

git config --global user.name "Developer Name"
git config --global user.email "developer@example.com"

Replace these example values with the developer's own details.

## 5.3 Code Editor

Visual Studio Code is a suitable initial editor.

Useful extensions:

- Python.
- Pylance.
- Django template support.
- Git integration.
- Markdown support.
- YAML support.
- EditorConfig support.

Extensions should be reviewed before installation and kept to a manageable set.

## 5.4 Database Tools

For the initial SQLite prototype:

- SQLite command-line tools are optional.
- A trusted SQLite database viewer may be used.

For PostgreSQL development:

- PostgreSQL server.
- PostgreSQL client tools.
- A database administration interface if needed.

PostgreSQL should not be required merely to run the initial single-computer prototype.

## 5.5 Additional Utilities

Useful development utilities include:

- Windows Terminal.
- PowerShell.
- A PDF viewer.
- Image editing tools for interface assets.
- Browser for API documentation.
- Archive utility for inspecting build packages.

---

# 6. PYTHON ENVIRONMENT MANAGEMENT

## 6.1 Why Virtual Environments Are Required

Doku must not depend on uncontrolled packages installed globally into Python.

A virtual environment isolates project dependencies.

Benefits:

- Prevents dependency conflicts.
- Makes installations reproducible.
- Allows different projects to use different package versions.
- Simplifies testing.
- Reduces development environment contamination.

## 6.2 Create the Project Directory

Example PowerShell commands:

mkdir C:\DokuDevelopment
cd C:\DokuDevelopment

Create the source directory:

mkdir source
cd source

## 6.3 Create the Repository

git init doku

Move into the repository:

cd doku

## 6.4 Create a Virtual Environment

Use:

python -m venv .venv

## 6.5 Activate the Environment

PowerShell:

.\.venv\Scripts\Activate.ps1

Command Prompt:

.venv\Scripts\activate.bat

The terminal should indicate that the environment is active.

## 6.6 Upgrade Packaging Tools

python -m pip install --upgrade pip setuptools wheel

Only upgrade tools when the environment is ready to be tested and locked.

## 6.7 Verify the Environment

python --version
python -m pip --version

Confirm that the Python executable belongs to the project virtual environment.

## 6.8 Virtual Environment Rules

- Never commit `.venv` to Git.
- Never copy the virtual environment between unrelated computers as a deployment method.
- Recreate environments from declared dependencies.
- Keep development and production dependencies distinguishable.
- Record the Python version used for each release.

---

# 7. GIT AND SOURCE CONTROL

## 7.1 Purpose

Git will track the development history of Doku.

It must preserve:

- Source code.
- Documentation.
- Configuration templates.
- Database migration files.
- Tests.
- Build scripts.

## 7.2 Initial Repository Structure

Doku/
|
+-- apps/
+-- packages/
+-- tests/
+-- scripts/
+-- deployment/
+-- tools/
+-- docs/
+-- .gitignore
+-- README.md
+-- pyproject.toml

## 7.3 Recommended Branch Strategy

main

Stable, reviewed code.

develop

Integrated development work.

feature branches

Individual features or modules.

Example:

feature/product-catalogue
feature/pos-terminal
feature/inventory-receiving
feature/printing-jobs

For a solo developer, a simpler main-plus-feature-branches workflow is sufficient initially.

## 7.4 Commit Standards

Commit messages should describe the change.

Examples:

feat: add product catalogue API
fix: correct stock receiving validation
test: add POS transaction tests
docs: update installation guide
refactor: separate inventory services

## 7.5 Commit Frequency

Commit after completing a coherent and tested unit of work.

Avoid large commits containing unrelated changes.

## 7.6 Git Ignore

The repository must ignore:

- Virtual environments.
- Python cache files.
- Local database files.
- Secret environment files.
- Local logs.
- Temporary files.
- Build outputs.
- Test-generated artifacts.

Example `.gitignore`:

.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
.ruff_cache/

.env
.env.*

!.env.example

*.sqlite3
*.db

logs/
tmp/
temp/

build/
dist/
*.spec.bak

Do not ignore Django migration files. They are part of the application source code.

---

# 8. REPOSITORY SETUP

## 8.1 Canonical Project Structure

The development repository should follow:

doku/
|
+-- apps/
|   |
|   +-- desktop/
|   |   +-- doku_desktop/
|   |   +-- resources/
|   |   +-- tests/
|   |   +-- pyproject.toml
|   |
|   +-- backend/
|   |   +-- config/
|   |   +-- modules/
|   |   +-- manage.py
|   |   +-- tests/
|   |   +-- pyproject.toml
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
|   +-- integration/
|   +-- end_to_end/
|
+-- scripts/
|
+-- deployment/
|
+-- tools/
|
+-- docs/
|
+-- .gitignore
+-- README.md
+-- pyproject.toml

## 8.2 Repository Responsibilities

### apps/web

Contains the V1 local browser client: Django templates, HTMX views and static assets. See `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`.

### apps/desktop

Contains the KivyMD desktop and mobile port (paused).

### apps/backend

Contains the Django backend and business modules.

### apps/local_services

Contains operating-system integrations and local background services.

### packages/doku_core

Contains shared platform abstractions and core logic that is genuinely independent of the desktop and Django application layers.

### packages/doku_sdk

Contains the official Doku component development interfaces.

### packages/doku_ui

Contains reusable interface components and visual standards.

### packages/doku_shared

Contains carefully controlled shared data structures and utilities.

Shared packages must not become a place for arbitrary cross-layer dependencies.

### tests

Contains integration and end-to-end tests.

### scripts

Contains development and maintenance commands.

### deployment

Contains installation and deployment configuration.

### docs

Contains Doku architecture, requirements and development documentation.

---

# 9. PROJECT CONFIGURATION

## 9.1 Python Project Metadata

Use Python project metadata to declare:

- Project name.
- Project version.
- Supported Python versions.
- Runtime dependencies.
- Development dependencies.
- Package configuration.
- Tool configuration.

The repository should have a root pyproject.toml.

Individual applications may also have their own project configuration.

## 9.2 Example Root Configuration

Illustrative starting point:

[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "doku"
version = "0.1.0"
description = "Doku Business Operating Environment"
requires-python = ">=3.11"

The Python requirement above is an example baseline only. The final value must be validated against the selected framework versions.

## 9.3 Application Versioning

Use semantic versioning where appropriate.

Example:

0.1.0

Major.Minor.Patch

During early development, the application may remain in a 0.x development series.

The version must be defined centrally or generated from controlled build metadata.

---

# 10. DEPENDENCY MANAGEMENT

## 10.1 Dependency Categories

Separate dependencies into:

1. Desktop runtime.
2. Backend runtime.
3. Shared packages.
4. Development tools.
5. Testing tools.
6. Build and packaging tools.

## 10.2 Initial Dependency Candidates

Desktop:

- Kivy.
- KivyMD.
- Requests or another suitable HTTP client.
- Pillow where required.

Backend:

- Django.
- Django REST Framework.
- Database driver for the selected database.
- OpenAPI documentation package if selected.

Development:

- pytest.
- pytest-django.
- Ruff.
- Coverage tooling.
- Type-checking tools where adopted.

These are candidates, not an assertion that all must be installed immediately.

## 10.3 Installation Strategy

Install only the dependencies required by the current development phase.

For example, backend dependencies:

python -m pip install django djangorestframework

Desktop dependencies:

python -m pip install kivy kivymd

Before finalising the installation commands:

- Verify supported Python versions.
- Verify operating-system compatibility.
- Check framework compatibility.
- Check package maintenance status.
- Pin tested versions.

## 10.4 Dependency Locking

The project must maintain reproducible dependency versions.

A lock file or equivalent fully pinned dependency record must be generated and committed.

A clean installation should use the committed dependency lock rather than unconstrained package upgrades.

## 10.5 Dependency Updates

Do not update every dependency automatically.

Each update must be:

1. Reviewed.
2. Installed in a controlled environment.
3. Tested.
4. Recorded.
5. Committed.

---

# 11. KIVYMD DESKTOP ENVIRONMENT

## 11.1 Desktop Application Purpose

The desktop application is the primary V1 user interface.

It must communicate with the backend through the documented API.

## 11.2 Desktop Entry Point

Suggested entry point:

apps/desktop/doku_desktop/main.py

Responsibilities:

- Initialise the desktop application.
- Load configuration.
- Initialise the application shell.
- Create the API client.
- Initialise navigation.
- Display the first screen.

## 11.3 Initial Application Structure

doku_desktop/
|
+-- main.py
+-- bootstrap.py
|
+-- application/
|   +-- app.py
|   +-- lifecycle.py
|
+-- shell/
|   +-- main_shell.py
|   +-- navigation_panel.py
|   +-- command_bar.py
|   +-- status_bar.py
|
+-- navigation/
|   +-- router.py
|   +-- registry.py
|
+-- modules/
|
+-- services/
|   +-- api_client.py
|   +-- authentication_service.py
|
+-- state/
|
+-- configuration/
|
+-- resources/

## 11.4 Initial Window

The initial desktop build should provide:

- Application title.
- Window icon.
- Resizable window.
- Appropriate initial dimensions.
- Main application shell.
- Navigation panel.
- Main workspace.
- Status area.

## 11.5 UI Thread

Long-running operations must not block the Kivy UI thread.

Examples:

- API requests.
- Large file operations.
- Report generation.
- Printing operations.
- Backup creation.

Use appropriate asynchronous or background execution patterns.

UI updates must be marshalled safely back to the UI thread.

## 11.6 Desktop Startup Test

The first desktop milestone is successful when:

1. The application starts.
2. The main window appears.
3. The shell loads.
4. Navigation can be opened.
5. A test screen can be displayed.
6. The application closes cleanly.

---

# 12. DJANGO BACKEND ENVIRONMENT

## 12.1 Backend Purpose

The Django backend is the authoritative business application layer.

It owns:

- Business rules.
- Data validation.
- Authentication.
- Permissions.
- Database operations.
- Transaction integrity.
- API responses.

## 12.2 Backend Entry Point

Suggested location:

apps/backend/manage.py

## 12.3 Create the Django Project

From the backend directory, use the installed Django version:

django-admin startproject config .

## 12.4 Initial Backend Structure

backend/
|
+-- manage.py
|
+-- config/
|   +-- settings/
|   |   +-- base.py
|   |   +-- development.py
|   |   +-- test.py
|   |   +-- production.py
|   |
|   +-- urls.py
|   +-- asgi.py
|   +-- wsgi.py
|
+-- modules/
|   +-- identity/
|   +-- organisation/
|   +-- products/
|   +-- inventory/
|   +-- customers/
|   +-- sales/
|   +-- printing/
|   +-- procurement/
|   +-- finance/
|   +-- reporting/
|   +-- administration/
|
+-- tests/

## 12.5 Django Configuration

Development settings may enable:

- Debugging.
- Local development hosts.
- Development logging.
- Local database configuration.
- Development-only tools.

Production settings must use secure settings.

Never copy development security settings blindly into production.

## 12.6 Initial Backend Commands

Create migrations:

python manage.py makemigrations

Apply migrations:

python manage.py migrate

Create an administrative account:

python manage.py createsuperuser

Start the local development server:

python manage.py runserver 127.0.0.1:8000

The loopback address ensures that this initial single-computer development service is not exposed to the local network by default.

The Django development server is for development, not production deployment.

---

# 13. DATABASE CONFIGURATION

## 13.1 Initial Database

SQLite is the proposed database for the initial single-computer prototype.

Advantages:

- Simple setup.
- No separate database server.
- Suitable for early development.
- Supports local application operation.

## 13.2 Database Location

The database must not be stored inside the source repository as a permanent application data location.

Example development location:

C:\DokuDevelopment\development_data\doku_dev.sqlite3

## 13.3 Database Configuration

Use environment-specific configuration.

Example development setting:

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": DATABASE_PATH,
    }
}

DATABASE_PATH must be obtained from validated configuration.

## 13.4 PostgreSQL Transition

When multi-user deployment is introduced:

- Install PostgreSQL.
- Configure a dedicated database.
- Configure a dedicated database account.
- Use restricted database permissions.
- Set connection details through secure configuration.
- Run migrations.
- Test transaction behaviour.
- Test backup and restoration.

## 13.5 Database Integrity

The database must support:

- UUID identifiers where specified.
- Decimal financial values.
- Timezone-aware timestamps.
- Referential integrity.
- Transaction boundaries.
- Migrations.
- Appropriate indexes.

Financial and inventory operations must be tested on every supported database engine.

---

# 14. DESKTOP-TO-BACKEND COMMUNICATION

## 14.1 Communication Model

Doku desktop communicates with Django through HTTP API requests.

Architecture:

KivyMD Desktop
      |
      v
Doku API Client
      |
      v
Local Django REST API
      |
      v
Backend Domain Services
      |
      v
Database

## 14.2 Development API Address

Initial development address:

http://127.0.0.1:8000/api/v1/

This is a local development address.

Production deployment must use an appropriately secured local service configuration.

## 14.3 API Client Responsibilities

The central API client must handle:

- Base URL configuration.
- Request construction.
- Authentication.
- Response parsing.
- Timeouts.
- Error handling.
- Retry policies where safe.
- Request correlation identifiers.

## 14.4 API Client Rules

Screens must not create their own unrelated HTTP clients.

They must use the shared application API service.

## 14.5 Error Handling

The API client must distinguish:

- Connection failure.
- Timeout.
- Authentication failure.
- Permission denial.
- Validation error.
- Server error.
- Unexpected response.

Do not display raw internal exception traces to normal users.

## 14.6 Idempotency

Financial and other consequential requests must use suitable idempotency controls.

A timeout must not cause the desktop application to blindly submit the same sale or payment again.

---

# 15. ENVIRONMENT VARIABLES AND SECRETS

## 15.1 Purpose

Environment variables provide deployment-specific configuration without embedding secrets in source code.

## 15.2 Example Configuration

Example `.env.example`:

DOKU_ENVIRONMENT=development

DOKU_API_HOST=127.0.0.1
DOKU_API_PORT=8000

DOKU_DATABASE_ENGINE=sqlite
DOKU_DATABASE_PATH=

DOKU_LOG_LEVEL=INFO

DJANGO_SECRET_KEY=
DJANGO_DEBUG=true

This file contains placeholders, not usable production secrets.

## 15.3 Secret Handling

Never commit:

- Django secret keys.
- Database passwords.
- API credentials.
- AI provider keys.
- Signing private keys.
- Encryption keys.

## 15.4 Secret Storage

Use an appropriate secure storage mechanism for the deployment environment.

For a Windows installation, evaluate operating-system credential protection and secure key storage.

Do not assume that placing a secret in an environment variable makes it secure against every local attacker.

## 15.5 Configuration Validation

At startup, validate:

- Required settings.
- Database accessibility.
- Port configuration.
- Application directories.
- Security configuration.

Do not silently replace missing security-critical values with weak defaults.

---

# 16. APPLICATION STARTUP AND SHUTDOWN

## 16.1 Development Startup

The initial development process may require two terminals.

Terminal 1: Backend

cd apps/backend

python manage.py runserver 127.0.0.1:8000

Terminal 2: Desktop

cd apps/desktop

python -m doku_desktop.main

The exact import path will depend on the final package installation configuration.

## 16.2 Startup Order

For local development:

1. Load environment configuration.
2. Validate the backend environment.
3. Start Django.
4. Wait for backend readiness.
5. Start the desktop application.
6. Authenticate.
7. Load the application workspace.

## 16.3 Production Startup

The installed application must eventually manage its local backend lifecycle.

The user should not need to open a terminal and manually start Django.

The production startup manager must:

- Start the backend safely.
- Verify readiness.
- Launch the desktop application.
- Monitor unexpected termination.
- Shut down services safely.

## 16.4 Shutdown

On application exit:

- Stop accepting new operations.
- Allow safe completion of permitted in-progress operations.
- Flush appropriate local state.
- Close connections.
- Stop managed services.
- Preserve recoverable data.

A forced shutdown must not silently destroy business records.

---

# 17. DEVELOPMENT TOOLS AND EXTENSIONS

## 17.1 Code Editor Configuration

Use a consistent editor configuration.

Suggested repository files:

.editorconfig
.vscode/settings.json
.vscode/extensions.json

## 17.2 EditorConfig

Example:

root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
indent_style = space
indent_size = 4

[*.md]
trim_trailing_whitespace = false

## 17.3 Python Formatting

Use a consistent formatter and linter.

Ruff is a suitable candidate for linting and formatting.

## 17.4 Type Checking

Introduce type checking progressively.

The project should prioritise clear interfaces and useful annotations.

Do not make strict typing rules a barrier to building the first prototype.

## 17.5 API Inspection

Use the browser or a trusted API client to inspect development endpoints.

Do not store production credentials in API testing collections committed to Git.

---

# 18. LOGGING AND DEBUGGING

## 18.1 Logging Requirements

Doku should use structured application logging.

Separate logs where appropriate:

- Desktop application.
- Backend application.
- Background operations.
- Integration services.
- Security and audit records.

## 18.2 Development Logs

Development logs may include detailed diagnostic information.

However, passwords, authentication tokens, private customer data and sensitive financial details must not be logged.

## 18.3 Production Logs

Production logging must be controlled.

Use:

- Appropriate log levels.
- Log rotation.
- Retention policies.
- Restricted access.
- Redaction of sensitive information.

## 18.4 Debugging

Developers should be able to:

- Set breakpoints.
- Inspect variables.
- Trace API requests.
- Examine backend exceptions.
- Review database operations.
- Run individual tests.

## 18.5 Error Correlation

Where practical, assign request or correlation identifiers.

This helps trace an operation across the desktop and backend without unnecessarily exposing private data.

---

# 19. TESTING ENVIRONMENT

## 19.1 Test Separation

Development data and test data must be separate.

Automated tests must not run against the user's real business database.

## 19.2 Testing Dependencies

Initial candidates:

pytest
pytest-django
coverage tooling

## 19.3 Test Categories

Unit tests:

- Calculations.
- Validation.
- Domain services.
- Utility functions.

Backend tests:

- Models.
- API endpoints.
- Permissions.
- Transactions.

Desktop tests:

- Screen loading.
- Navigation.
- Input validation.
- API error handling.

Integration tests:

- Desktop API client.
- Backend services.
- Database behaviour.

End-to-end tests:

- Product creation.
- Stock receiving.
- POS sale.
- Printing job workflow.
- Expense recording.

## 19.4 Test Database

Use a separate test database created and managed by the test framework.

Tests must be repeatable and safe to execute multiple times.

## 19.5 Financial Testing

Financial calculations must use deterministic logic.

Test:

- Decimal precision.
- Rounding rules.
- Journal balancing.
- Payment allocation.
- Refunds.
- Reversals.
- Cash reconciliation.

---

# 20. CODE QUALITY STANDARDS

## 20.1 General Rules

- Use clear names.
- Keep functions focused.
- Avoid unnecessary complexity.
- Document important architecture decisions.
- Handle errors explicitly.
- Avoid duplicated business rules.
- Keep UI and business logic separate.

## 20.2 Python Style

Follow a consistent Python style.

Use:

- Descriptive variable names.
- Type annotations where useful.
- Small, understandable functions.
- Clear module boundaries.
- Consistent imports.

## 20.3 Django Standards

Use Django's established patterns.

Keep:

- Models responsible for data structure.
- Serializers responsible for API input/output validation.
- Views responsible for HTTP coordination.
- Domain services responsible for business operations.
- Selectors responsible for reusable data retrieval patterns.

Do not put all business logic inside views or model signals.

## 20.4 KivyMD Standards

Keep:

- Screens focused on presentation.
- Widgets reusable.
- API communication centralised.
- Navigation independent of individual business modules.
- Long-running work outside the UI thread.

## 20.5 Documentation

Document:

- Public interfaces.
- Important service contracts.
- Complex business rules.
- Configuration requirements.
- Database migration decisions.
- Security-sensitive behaviour.

---

# 21. DEVELOPMENT SCRIPTS

## 21.1 Purpose

Common operations should eventually be available through consistent scripts.

## 21.2 Proposed Scripts

scripts/
    setup_dev.ps1
    run_backend.ps1
    run_desktop.ps1
    run_tests.ps1
    check_code.ps1
    build_desktop.ps1

## 21.3 Setup Script

The setup script should:

1. Check Python availability.
2. Create the virtual environment if missing.
3. Install locked dependencies.
4. Validate configuration.
5. Prepare development directories.

It must not overwrite existing user data.

## 21.4 Backend Script

The backend script should:

- Activate or use the project environment.
- Validate configuration.
- Check database availability.
- Start the development backend.

## 21.5 Desktop Script

The desktop script should:

- Use the project environment.
- Load desktop configuration.
- Start the application.

## 21.6 Test Script

The test script should:

- Run the appropriate automated tests.
- Return a meaningful exit code.
- Report failures.
- Avoid using production databases.

---

# 22. LOCAL DEVELOPMENT WORKFLOW

## 22.1 Standard Workflow

The recommended development cycle is:

1. Review the relevant specification.
2. Identify the feature and dependencies.
3. Create a feature branch.
4. Implement the backend service or API contract.
5. Implement the desktop interface.
6. Write automated tests.
7. Run tests.
8. Review errors.
9. Update documentation.
10. Commit the completed work.

## 22.2 Backend-First Development

For most business operations, backend contracts and business rules should be defined before connecting the UI.

Example: Add Product.

Step 1: Define product data requirements.

Step 2: Define validation rules.

Step 3: Implement the backend service.

Step 4: Implement the API endpoint.

Step 5: Write tests.

Step 6: Build the KivyMD form.

Step 7: Connect the form to the API.

Step 8: Test the complete workflow.

## 22.3 Vertical Feature Delivery

Prefer completing a small feature from database through to UI rather than building every backend module before any interface work.

Example:

Product Creation
    |
    +-- Database Model
    |
    +-- Domain Service
    |
    +-- API Endpoint
    |
    +-- Backend Tests
    |
    +-- Desktop Form
    |
    +-- API Integration
    |
    +-- End-to-End Test

This provides working increments and exposes integration problems earlier.

## 22.4 Specification Compliance

Before implementing a feature, consult the relevant documents:

- Database Design Specification.
- API Specification.
- Desktop Application Architecture.
- Project Structure Specification.
- Security Implementation Specification.
- Testing and Quality Assurance Plan.
- UI Component Library.
- UI Screen Specifications.

When specifications conflict, document the conflict and resolve it before implementing the affected behaviour.

---

# 23. DEPENDENCY AND VERSION MANAGEMENT

## 23.1 Version Records

Maintain a dependency record containing:

- Package name.
- Selected version.
- Supported Python version.
- Purpose.
- Licence.
- Compatibility notes.
- Last reviewed date.

## 23.2 Version Compatibility

The selected versions of Kivy, KivyMD, Django, Django REST Framework and Python must be tested together.

Do not assume that the newest release of each package is mutually compatible.

## 23.3 Updates

Dependency updates must be controlled.

The development team should:

1. Identify the reason for an update.
2. Review release notes.
3. Check licence and security implications.
4. Test compatibility.
5. Run the regression suite.
6. Update dependency records.

## 23.4 Reproducible Builds

The project must be able to recreate a working development environment from:

- Source code.
- Python version specification.
- Dependency lock file.
- Configuration template.
- Setup documentation.

---

# 24. SECURITY REQUIREMENTS

## 24.1 Development Secrets

Never commit secrets.

## 24.2 Local Backend

During single-computer development, bind the local backend to loopback unless network access is explicitly required.

## 24.3 Debug Mode

Django debug mode is permitted only in controlled development environments.

It must be disabled in production.

## 24.4 Test Data

Use synthetic or properly authorised test data.

Do not casually copy real customer business databases into development environments.

## 24.5 Dependencies

Review third-party packages before adding them.

Consider:

- Maintenance status.
- Known vulnerabilities.
- Licence.
- Package provenance.
- Transitive dependencies.

## 24.6 Database Protection

Protect local databases and backups.

The fact that a database is stored on the user's computer does not automatically make it secure.

## 24.7 Production Separation

Development configuration must never be reused as production configuration without explicit review.

---

# 25. COMMON DEVELOPMENT PROBLEMS

## 25.1 Python Not Found

Possible causes:

- Python not installed.
- PATH not configured.
- Multiple Python installations.

Check:

python --version
py --list

Use the intended Python installation.

## 25.2 Virtual Environment Not Activating

Possible causes:

- Incorrect terminal.
- Incorrect environment path.
- PowerShell execution policy.

Use the appropriate activation command for the terminal.

Do not weaken machine-wide security settings merely to activate a development environment.

## 25.3 KivyMD Installation Failure

Possible causes:

- Unsupported Python version.
- Incompatible dependency versions.
- Missing system requirements.
- Package installation conflict.

Check the official package compatibility information before changing Python or dependency versions.

## 25.4 Django Cannot Find Database

Check:

- Database path.
- Directory permissions.
- Environment configuration.
- Database migrations.

## 25.5 Desktop Cannot Reach Backend

Check:

- Backend process is running.
- API address is correct.
- Port is available.
- Backend logs.
- Desktop API client configuration.

## 25.6 Migration Problems

Never delete migration files casually to resolve database problems.

Investigate the migration history and database state first.

Use a disposable development database when testing destructive migration recovery procedures.

## 25.7 Dependency Conflicts

Check installed packages:

python -m pip check

Review the lock file and selected package compatibility.

Do not randomly upgrade or downgrade multiple packages without identifying the conflict.

---

# 26. DEVELOPMENT ENVIRONMENT ACCEPTANCE CRITERIA

The development environment is considered ready when:

## Python

- Python is installed.
- The supported version is recorded.
- Virtual environment creation works.
- Dependencies install successfully.

## Repository

- Git repository is created.
- Project structure exists.
- `.gitignore` is configured.
- Documentation is available.

## Desktop

- KivyMD application starts.
- Main window renders.
- Basic navigation works.
- Application exits cleanly.

## Backend

- Django starts.
- Database connection works.
- Migrations apply successfully.
- API endpoint responds.

## Integration

- Desktop can communicate with backend.
- API errors are handled.
- Backend shutdown does not corrupt local data.

## Testing

- Test environment is isolated.
- Automated tests can run.
- Test results are reproducible.

## Security

- Secrets are excluded from Git.
- Debug configuration is separated.
- Local backend is not unintentionally exposed.

---

# 27. INITIAL SETUP SEQUENCE

The first complete environment setup should follow this order.

PHASE 1 — WORKSTATION

1. Prepare development computer.
2. Install Python.
3. Install Git.
4. Install code editor.
5. Prepare development directories.

PHASE 2 — REPOSITORY

6. Create Doku repository.
7. Create initial directory structure.
8. Add README.
9. Add .gitignore.
10. Add project metadata.

PHASE 3 — PYTHON

11. Create virtual environment.
12. Activate environment.
13. Install packaging tools.
14. Install validated dependencies.
15. Generate dependency lock.

PHASE 4 — BACKEND

16. Initialise Django project.
17. Configure settings.
18. Configure SQLite.
19. Create initial API structure.
20. Apply migrations.
21. Start backend.

PHASE 5 — DESKTOP

22. Initialise KivyMD application.
23. Create desktop entry point.
24. Build main window.
25. Build application shell.
26. Add API client.
27. Connect desktop to backend.

PHASE 6 — QUALITY

28. Configure testing.
29. Add initial automated tests.
30. Configure logging.
31. Run complete development checks.
32. Commit the baseline environment.

---

# 28. FUTURE ENVIRONMENT EXPANSION

The development environment must allow future additions without requiring the entire architecture to be rebuilt.

## 28.1 PostgreSQL Development

Introduce a PostgreSQL development profile when multi-user and database compatibility testing begins.

## 28.2 Background Task Processing

Introduce a dedicated background processing system when persistent background workloads justify it.

Durable task state must remain independent of the lifetime of an individual worker process.

## 28.3 AI Development

AI integrations should use controlled provider configuration.

API keys must not be embedded in source code.

AI development environments must use synthetic or authorised data.

## 28.4 Packaging

Introduce a Windows packaging pipeline when the desktop application is sufficiently stable.

Packaging must include:

- Desktop dependencies.
- Backend runtime.
- Required resources.
- Application configuration templates.
- Startup and shutdown management.

## 28.5 Multi-Platform Development

Linux and macOS compatibility should be validated through dedicated test environments before being declared supported.

## 28.6 Continuous Integration

Introduce automated repository checks as the project matures.

Potential checks:

- Dependency installation.
- Linting.
- Unit tests.
- Backend tests.
- API tests.
- Build checks.
- Security dependency scanning.

---

# FINAL DEVELOPMENT ENVIRONMENT PRINCIPLES

The Doku development environment must remain:

1. Reproducible.
2. Secure.
3. Understandable.
4. Modular.
5. Maintainable.
6. Testable.
7. Compatible with the approved architecture.
8. Practical for a small development team.

The first objective is not to build a complicated infrastructure platform.

The first objective is to establish a reliable development environment in which Doku V1 can be built, tested and improved systematically.

END OF DOCUMENT

DOKUAI
DOKU V1 DEVELOPER SETUP AND ENVIRONMENT CONFIGURATION GUIDE
