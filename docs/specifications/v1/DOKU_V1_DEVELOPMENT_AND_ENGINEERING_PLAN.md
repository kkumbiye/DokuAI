# DOKU VERSION 1
# DEVELOPMENT AND ENGINEERING PLAN

**Version:** 1.0
**Company:** DokuAI
**Product:** Doku
**Status:** Foundational Engineering Plan
**Target Market:** Small and medium-sized businesses
**Initial Business Profile:** Stationery and Printing
**Initial Market:** Papua New Guinea

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first. The primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS + small vanilla JS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Kivy/KivyMD is the later desktop and mobile port target; the Kivy/KivyMD statements below describe that port unless this document has been updated.

---

# TABLE OF CONTENTS

1. Purpose of This Document
2. Version 1 Development Objective
3. Product Scope
4. Engineering Principles
5. Version 1 Architecture
6. Technology Stack
7. Development Environment
8. Repository and Project Structure
9. Application Architecture
10. Backend Architecture
11. Database and Data Architecture
12. Platform Core Implementation
13. Business Module Implementation
14. User Interface Implementation
15. Doku Intelligence Implementation
16. Component Architecture Implementation
17. Security Engineering
18. Deployment Architecture
19. Development Phases
20. Detailed Development Milestones
21. Module Dependencies
22. Development Workflow
23. Testing and Quality Assurance
24. Data Migration and Backup
25. Packaging and Installation
26. Version Control and Release Management
27. Documentation Requirements
28. Development Team and Responsibilities
29. Engineering Risk Register
30. Version 1 Acceptance Criteria
31. Version 1 Release Strategy
32. Post-Version 1 Development
33. Final Engineering Direction

---

# 1. PURPOSE OF THIS DOCUMENT

This document establishes the practical engineering direction for Doku Version 1.

It converts the DokuAI Master Plan into:

- Development phases.
- Technical implementation priorities.
- Software architecture.
- Module dependencies.
- Engineering tasks.
- Testing requirements.
- Deployment requirements.
- Release criteria.

It is intended to guide the actual construction of Doku.

The document also prevents unnecessary architectural expansion during early development.

Future capabilities must remain possible, but they should not delay the delivery of Version 1.

---

# 2. VERSION 1 DEVELOPMENT OBJECTIVE

The primary objective is to develop a reliable local-first business operating application for stationery and printing businesses.

A business using Doku Version 1 should be able to:

1. Register and configure its business.
2. Create employee accounts.
3. Assign employee roles.
4. Register customers.
5. Manage products and services.
6. Receive and manage inventory.
7. Process sales.
8. Generate receipts.
9. Manage customer orders.
10. Register printing jobs.
11. Prepare quotations.
12. Track printing production.
13. Record business expenses.
14. Manage basic financial records.
15. Track customer debts.
16. Manage suppliers.
17. Generate business reports.
18. Create and export business documents.
19. Manage files.
20. Back up and restore business data.

Essential business operations must continue when internet connectivity is unavailable.

AI assistance may improve productivity, but essential operations must not depend on AI availability.

---

# 3. PRODUCT SCOPE

## 3.1 Included in Version 1

### Platform Foundation

- Application shell.
- Local backend.
- Database.
- Identity management.
- Organisation configuration.
- Role and permission management.
- Business configuration.
- API foundation.
- Audit records.
- Backup and restoration.
- Basic system monitoring.

### Business Modules

- Customer Management.
- Product and Service Catalogue.
- Inventory Management.
- Point of Sale.
- Order Management.
- Printing Job Management.
- Supplier Management.
- Procurement Foundations.
- Finance and Accounting Foundations.
- Business Administration.
- Business Reporting.

### Productivity

- Document templates.
- Quotation generation.
- Receipt generation.
- PDF export.
- Basic file management.
- Basic Creative Studio foundations.

### Intelligence

- Doku Assistant foundations.
- AI-assisted document creation.
- Basic document understanding.
- Business information explanations.
- Controlled external AI integration.

## 3.2 Deferred Capabilities

The following are not required for the initial release:

- Full enterprise management.
- Advanced multi-branch consolidation.
- Full DAIS autonomous workforce.
- Public component marketplace.
- Advanced distributed component execution.
- Complete graphic design suite.
- Professional video editing.
- Advanced image generation infrastructure.
- Live CCTV monitoring.
- Live video conferencing.
- Advanced fleet tracking.
- Full e-commerce platform.
- Advanced payroll and statutory automation.
- Advanced predictive business intelligence.

These remain part of the longer-term Doku roadmap.

---

# 4. ENGINEERING PRINCIPLES

## 4.1 Modular Monolith First

Doku Version 1 will begin as a modular monolith.

This means the application will have clearly separated internal modules operating within one primary backend application.

We will not introduce microservices simply because the architecture may eventually support them.

## 4.2 API-First Business Logic

Business logic must not be trapped inside the desktop interface.

The backend exposes APIs that the desktop application uses.

Future web and mobile applications should be able to reuse the same business services.

## 4.3 Separation of Responsibilities

The architecture separates:

- User interface.
- Business logic.
- Data access.
- Platform services.
- Component execution.
- AI services.
- External integrations.

## 4.4 Local-First

Core business functionality must operate locally.

Internet connectivity is required only for capabilities that genuinely depend on external services.

## 4.5 Security by Design

Authentication, permissions, data ownership and audit must be implemented as foundational services.

They must not be added as an afterthought.

## 4.6 Incremental Delivery

Every development milestone should produce a working and testable result.

## 4.7 Documentation

Architecture and implementation decisions must be documented as the software evolves.

---

# 5. VERSION 1 ARCHITECTURE

Doku Version 1 follows this architecture:

                  DOKU DESKTOP APPLICATION
                           |
                           |
                  DOKU APPLICATION SHELL
                           |
                           |
                    API COMMUNICATION
                           |
                           |
                    DJANGO BACKEND
                           |
           +---------------+---------------+
           |               |               |
      PLATFORM         BUSINESS        INTEGRATION
      SERVICES         SERVICES         SERVICES
           |               |               |
      Identity           POS             Printing
      Organisation       Inventory       Scanner
      Authority          Customers       File Storage
      Configuration      Orders          External APIs
      Trust              Finance
      Data               Procurement
           |               |
           +-------+-------+
                   |
              DATA LAYER
                   |
          +--------+--------+
          |                 |
       DATABASE         FILE STORAGE
          |                 |
       SQLite /          Documents
       PostgreSQL        Images
                         PDFs
                         Creative Assets

                   |
              BACKGROUND
               WORKERS
                   |
              TASK QUEUES
                   |
          DOKU LOCAL INTELLIGENCE
		  


# DOKU VERSION 1 — DEVELOPMENT AND ENGINEERING PLAN

**Filename:** `DOKU_V1_DEVELOPMENT_AND_ENGINEERING_PLAN.md`  
**Version:** 1.0  
**Company:** DokuAI  
**Product:** Doku  
**Document Type:** Product Development and Engineering Blueprint  
**Status:** Foundational implementation plan  
**Scope:** Doku Version 1.0

This document translates the DokuAI Master Plan into an engineering programme. It defines what we will build, how we will build it, the order of implementation, the technologies, the development milestones, the testing requirements and the conditions for releasing Doku Version 1.

The most important principle is:

**We will build Doku as a complete architectural foundation, but deliver its capabilities incrementally.**

We will not attempt to build the entire Doku ecosystem before releasing a useful product.

---

# `DOKU_V1_DEVELOPMENT_AND_ENGINEERING_PLAN.md`

```markdown
# DOKU VERSION 1
# DEVELOPMENT AND ENGINEERING PLAN

**Version:** 1.0
**Company:** DokuAI
**Product:** Doku
**Status:** Foundational Engineering Plan
**Target Market:** Small and medium-sized businesses
**Initial Business Profile:** Stationery and Printing
**Initial Market:** Papua New Guinea

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first. The primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS + small vanilla JS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Kivy/KivyMD is the later desktop and mobile port target; the Kivy/KivyMD statements below describe that port unless this document has been updated.

---

# TABLE OF CONTENTS

1. Purpose of This Document
2. Version 1 Development Objective
3. Product Scope
4. Engineering Principles
5. Version 1 Architecture
6. Technology Stack
7. Development Environment
8. Repository and Project Structure
9. Application Architecture
10. Backend Architecture
11. Database and Data Architecture
12. Platform Core Implementation
13. Business Module Implementation
14. User Interface Implementation
15. Doku Intelligence Implementation
16. Component Architecture Implementation
17. Security Engineering
18. Deployment Architecture
19. Development Phases
20. Detailed Development Milestones
21. Module Dependencies
22. Development Workflow
23. Testing and Quality Assurance
24. Data Migration and Backup
25. Packaging and Installation
26. Version Control and Release Management
27. Documentation Requirements
28. Development Team and Responsibilities
29. Engineering Risk Register
30. Version 1 Acceptance Criteria
31. Version 1 Release Strategy
32. Post-Version 1 Development
33. Final Engineering Direction

---

# 1. PURPOSE OF THIS DOCUMENT

This document establishes the practical engineering direction for Doku Version 1.

It converts the DokuAI Master Plan into:

- Development phases.
- Technical implementation priorities.
- Software architecture.
- Module dependencies.
- Engineering tasks.
- Testing requirements.
- Deployment requirements.
- Release criteria.

It is intended to guide the actual construction of Doku.

The document also prevents unnecessary architectural expansion during early development.

Future capabilities must remain possible, but they should not delay the delivery of Version 1.

---

# 2. VERSION 1 DEVELOPMENT OBJECTIVE

The primary objective is to develop a reliable local-first business operating application for stationery and printing businesses.

A business using Doku Version 1 should be able to:

1. Register and configure its business.
2. Create employee accounts.
3. Assign employee roles.
4. Register customers.
5. Manage products and services.
6. Receive and manage inventory.
7. Process sales.
8. Generate receipts.
9. Manage customer orders.
10. Register printing jobs.
11. Prepare quotations.
12. Track printing production.
13. Record business expenses.
14. Manage basic financial records.
15. Track customer debts.
16. Manage suppliers.
17. Generate business reports.
18. Create and export business documents.
19. Manage files.
20. Back up and restore business data.

Essential business operations must continue when internet connectivity is unavailable.

AI assistance may improve productivity, but essential operations must not depend on AI availability.

---

# 3. PRODUCT SCOPE

## 3.1 Included in Version 1

### Platform Foundation

- Application shell.
- Local backend.
- Database.
- Identity management.
- Organisation configuration.
- Role and permission management.
- Business configuration.
- API foundation.
- Audit records.
- Backup and restoration.
- Basic system monitoring.

### Business Modules

- Customer Management.
- Product and Service Catalogue.
- Inventory Management.
- Point of Sale.
- Order Management.
- Printing Job Management.
- Supplier Management.
- Procurement Foundations.
- Finance and Accounting Foundations.
- Business Administration.
- Business Reporting.

### Productivity

- Document templates.
- Quotation generation.
- Receipt generation.
- PDF export.
- Basic file management.
- Basic Creative Studio foundations.

### Intelligence

- Doku Assistant foundations.
- AI-assisted document creation.
- Basic document understanding.
- Business information explanations.
- Controlled external AI integration.

## 3.2 Deferred Capabilities

The following are not required for the initial release:

- Full enterprise management.
- Advanced multi-branch consolidation.
- Full DAIS autonomous workforce.
- Public component marketplace.
- Advanced distributed component execution.
- Complete graphic design suite.
- Professional video editing.
- Advanced image generation infrastructure.
- Live CCTV monitoring.
- Live video conferencing.
- Advanced fleet tracking.
- Full e-commerce platform.
- Advanced payroll and statutory automation.
- Advanced predictive business intelligence.

These remain part of the longer-term Doku roadmap.

---

# 4. ENGINEERING PRINCIPLES

## 4.1 Modular Monolith First

Doku Version 1 will begin as a modular monolith.

This means the application will have clearly separated internal modules operating within one primary backend application.

We will not introduce microservices simply because the architecture may eventually support them.

## 4.2 API-First Business Logic

Business logic must not be trapped inside the desktop interface.

The backend exposes APIs that the desktop application uses.

Future web and mobile applications should be able to reuse the same business services.

## 4.3 Separation of Responsibilities

The architecture separates:

- User interface.
- Business logic.
- Data access.
- Platform services.
- Component execution.
- AI services.
- External integrations.

## 4.4 Local-First

Core business functionality must operate locally.

Internet connectivity is required only for capabilities that genuinely depend on external services.

## 4.5 Security by Design

Authentication, permissions, data ownership and audit must be implemented as foundational services.

They must not be added as an afterthought.

## 4.6 Incremental Delivery

Every development milestone should produce a working and testable result.

## 4.7 Documentation

Architecture and implementation decisions must be documented as the software evolves.

---

# 5. VERSION 1 ARCHITECTURE

Doku Version 1 follows this architecture:

                  DOKU DESKTOP APPLICATION
                           |
                           |
                  DOKU APPLICATION SHELL
                           |
                           |
                    API COMMUNICATION
                           |
                           |
                    DJANGO BACKEND
                           |
           +---------------+---------------+
           |               |               |
      PLATFORM         BUSINESS        INTEGRATION
      SERVICES         SERVICES         SERVICES
           |               |               |
      Identity           POS             Printing
      Organisation       Inventory       Scanner
      Authority          Customers       File Storage
      Configuration      Orders          External APIs
      Trust              Finance
      Data               Procurement
           |               |
           +-------+-------+
                   |
              DATA LAYER
                   |
          +--------+--------+
          |                 |
       DATABASE         FILE STORAGE
          |                 |
       SQLite /          Documents
       PostgreSQL        Images
                         PDFs
                         Creative Assets

                   |
              BACKGROUND
               WORKERS
                   |
              TASK QUEUES
                   |
          DOKU LOCAL INTELLIGENCE
```

This is a logical architecture.

The initial implementation may combine some services within one Django deployment, provided their boundaries remain clear.

---

# 6. TECHNOLOGY STACK

The following is the recommended initial technology stack.

Exact library versions must be validated when implementation begins.

| Area | Recommended Technology |
|---|---|
| Programming language | Python |
| V1 client | Local browser client (Django templates + HTMX + Tailwind CSS + small vanilla JS) |
| Desktop/mobile port | Kivy |
| Desktop/mobile port UI framework | KivyMD (paused) |
| Backend | Django |
| API framework | Django REST Framework |
| Database prototype | SQLite |
| Production multi-user database | PostgreSQL |
| API documentation | OpenAPI |
| Background processing | Database-backed task queue initially |
| Later task processing | Celery with a suitable broker |
| Real-time communication | Django Channels or another validated solution |
| File generation | Python document/PDF libraries |
| Image processing | Pillow |
| OCR | Pluggable OCR engine |
| Testing | pytest and Django testing tools |
| Version control | Git |
| Source hosting | GitHub or another suitable Git provider |
| Packaging | Platform-specific application packaging |
| Deployment | Local installation initially |

## 6.1 Important Technology Rules

1. The local browser client is responsible for V1 presentation. KivyMD is the presentation framework for the later desktop and mobile port.
2. Django is responsible for authoritative business logic.
3. Django REST Framework exposes business APIs; the web client also uses same-origin Django views and services.
4. No client application may directly manipulate business database tables.
5. Components must use approved APIs.
6. Background work must not block the user interface.
7. External AI providers must be replaceable.
8. Database access must be controlled by backend services.

## 6.2 Database Selection

SQLite is suitable for the initial single-computer prototype if concurrency and recovery requirements are validated.

PostgreSQL is the recommended database for multi-user local network deployments.

SQLite database files must not be placed on a shared network drive and used concurrently by multiple computers.

The migration path from SQLite to PostgreSQL must be tested early.

---

# 7. DEVELOPMENT ENVIRONMENT

The initial development environment should remain simple and reproducible.

## 7.1 Required Tools

- Python.
- Git.
- Code editor or IDE.
- Django.
- Django REST Framework.
- Web browser (V1 local browser client).
- Tailwind CSS tooling (web client).
- Kivy.
- KivyMD (later desktop/mobile port).
- Database tools.
- API testing tool.
- Automated testing tools.

## 7.2 Development Environments

Maintain separate environments for:

1. Development.
2. Testing.
3. Pilot deployment.
4. Production release.

Development credentials and test data must never be reused as production credentials.

## 7.3 Python Environments

Use isolated Python environments.

Each project should declare its dependencies.

Dependency versions should be locked and reproducible.

## 7.4 Configuration

Environment-specific configuration must not be hardcoded into application source files.

Sensitive credentials must be stored securely.

---

# 8. REPOSITORY AND PROJECT STRUCTURE

The initial repository should be organised for long-term growth.

Recommended structure:

doku/
│
├── README.md
├── LICENSE
├── pyproject.toml
├── requirements/
│
├── docs/
│   ├── architecture/
│   ├── requirements/
│   ├── decisions/
│   ├── engineering/
│   └── user_guides/
│
├── apps/
│   ├── desktop/
│   │   ├── main.py
│   │   ├── app/
│   │   ├── navigation/
│   │   ├── workspace/
│   │   ├── components/
│   │   ├── themes/
│   │   └── assets/
│   │
│   └── backend/
│       ├── manage.py
│       ├── config/
│       ├── api/
│       └── modules/
│
├── platform/
│   ├── identity/
│   ├── organisation/
│   ├── authority/
│   ├── configuration/
│   ├── trust/
│   ├── data/
│   ├── synchronisation/
│   └── deployment/
│
├── business/
│   ├── customers/
│   ├── products/
│   ├── inventory/
│   ├── suppliers/
│   ├── procurement/
│   ├── sales/
│   ├── orders/
│   ├── printing/
│   ├── finance/
│   ├── administration/
│   └── reporting/
│
├── intelligence/
│   ├── assistant/
│   ├── orchestration/
│   ├── providers/
│   └── privacy/
│
├── components/
│   ├── internal/
│   ├── sdk/
│   └── runtime/
│
├── integrations/
│   ├── printers/
│   ├── scanners/
│   ├── documents/
│   ├── storage/
│   └── external_services/
│
├── infrastructure/
│   ├── packaging/
│   ├── deployment/
│   ├── backup/
│   └── monitoring/
│
└── tests/
    ├── unit/
    ├── integration/
    ├── api/
    ├── security/
    └── workflows/

This is the proposed logical structure.

The actual Django project may use Django applications within its own project directory.

The important requirement is clear separation of responsibilities, not rigid adherence to folder names.

---

# 9. APPLICATION ARCHITECTURE

## 9.1 Desktop Application

The desktop application provides:

- Application shell.
- Navigation.
- Command bar.
- Main workspace.
- Notifications.
- Doku Assistant.
- User dashboards.
- Business modules.
- Workspace management.

## 9.2 Desktop Responsibilities

The desktop application is responsible for:

- Displaying information.
- Collecting user input.
- Presenting validation errors.
- Managing workspace layouts.
- Invoking APIs.
- Presenting workflow status.
- Managing local presentation preferences.

It is not the authority for business permissions or financial calculations.

## 9.3 UI Architecture

Use reusable interface components.

Examples:

- Navigation components.
- Data tables.
- Search panels.
- Forms.
- Dialogues.
- Notification panels.
- Approval panels.
- Dashboard cards.
- Charts.
- Workspace windows.

## 9.4 Background Operations

Long-running tasks must execute outside the main UI thread.

Examples:

- PDF generation.
- Document scanning.
- OCR.
- Large report generation.
- Backup.
- Synchronisation.
- AI requests.

## 9.5 Workspace Architecture

The first release should establish:

- Component display areas.
- Docking foundations.
- Floating panels where practical.
- Resizing.
- Basic saved layouts.
- Reusable workspace profiles.

Advanced multi-monitor detachment can be expanded after the core interface is stable.

---

# 10. BACKEND ARCHITECTURE

Django provides the authoritative application backend.

## 10.1 Backend Responsibilities

- Authentication.
- Permissions.
- Business rules.
- Data validation.
- Financial calculations.
- Workflow execution.
- API services.
- Audit records.
- Reporting.
- Integration management.

## 10.2 Django Application Boundaries

Each business domain should have a clear internal boundary.

For example:

Inventory must own inventory rules.

Finance must own financial posting rules.

Orders must own order lifecycle rules.

Other modules must interact through defined service interfaces.

## 10.3 API Design

Use versioned APIs.

Initial API namespace:

/api/v1/

Examples:

/api/v1/auth/
/api/v1/business/
/api/v1/customers/
/api/v1/products/
/api/v1/inventory/
/api/v1/sales/
/api/v1/orders/
/api/v1/printing/
/api/v1/finance/
/api/v1/reports/

The exact endpoints will be documented during implementation.

## 10.4 API Standards

Every endpoint must define:

- Request format.
- Response format.
- Authentication requirements.
- Permission requirements.
- Validation rules.
- Error responses.
- Version compatibility.

## 10.5 Backend Independence

The desktop interface must be replaceable without rewriting the business logic.

This is essential for future web and mobile clients.

---

# 11. DATABASE AND DATA ARCHITECTURE

## 11.1 Data Ownership

Each module owns its business data.

Other modules access that data through defined service interfaces.

## 11.2 Core Data Domains

### Identity
- User.
- Credential.
- Session.
- Device identity.

### Organisation
- Business.
- Legal entity.
- Branch.
- Department.
- Team.

### Authority
- Role.
- Permission.
- Approval rule.
- Approval record.

### Customers
- Customer.
- Contact.
- Customer account.
- Customer history.

### Products
- Product.
- Service.
- Category.
- Pricing.

### Inventory
- Stock location.
- Stock balance.
- Stock movement.
- Stock adjustment.
- Stocktake.

### Sales
- Sale.
- Sale item.
- Payment.
- Receipt.
- Refund.

### Orders
- Order.
- Order item.
- Order status.
- Fulfilment record.

### Printing
- Printing job.
- Job specification.
- Quotation.
- Production status.
- Collection record.

### Finance
- Account.
- Journal.
- Journal entry.
- Expense.
- Receivable.
- Payable.

### Procurement
- Supplier.
- Purchase request.
- Purchase order.
- Goods receipt.

## 11.3 Financial Data Integrity

Financial records must use double-entry accounting principles.

Posted journal entries must not be silently overwritten.

Corrections should use controlled reversal or adjustment procedures.

## 11.4 File Storage

Store large documents and images outside ordinary relational database records.

The database should maintain:

- File reference.
- Owner.
- Business association.
- File type.
- Size.
- Checksum.
- Permissions.
- Storage location.

## 11.5 Database Migrations

Every schema change must use controlled migrations.

Migrations must be tested against realistic data before release.

---

# 12. PLATFORM CORE IMPLEMENTATION

The platform foundation must be built before advanced business functionality.

## 12.1 Identity Service

Implement:

- User accounts.
- Login.
- Logout.
- Password management.
- Session management.
- User status.
- Basic device registration.

## 12.2 Organisation Service

Implement:

- Business registration.
- Business profile.
- Business settings.
- Basic organisational structure.
- Branch-ready data model.

Version 1 initially operates one business installation.

## 12.3 Authority Service

Implement:

- Roles.
- Permissions.
- Role assignments.
- Approval requirements.
- Permission checks.
- Approval history.

Do not rely on hiding buttons in the UI as a security mechanism.

Every protected operation must be checked by the backend.

## 12.4 Configuration Service

Implement:

- Business settings.
- Currency.
- Basic localisation.
- Receipt configuration.
- Tax configuration fields.
- Module activation.
- User preferences.

Tax behaviour must be validated against applicable local requirements before production use.

## 12.5 Trust Service

Implement:

- Audit events.
- Actor identity.
- Action type.
- Timestamp.
- Relevant record references.
- Approval history.

## 12.6 Data Service

Implement:

- Controlled data access.
- Ownership checks.
- Validation.
- Data export foundations.
- Data retention foundations.

## 12.7 Deployment Service

Implement:

- Application configuration.
- Version information.
- Installation identity.
- Basic health checks.
- Update readiness.

---

# 13. BUSINESS MODULE IMPLEMENTATION

Modules must be implemented in dependency order.

## 13.1 Customer Management

Features:

- Create customer.
- Edit customer.
- Search customers.
- Customer contact details.
- Customer history.
- Customer orders.
- Outstanding balances.

## 13.2 Product and Service Catalogue

Features:

- Product registration.
- Service registration.
- Categories.
- SKU.
- Barcode field.
- Pricing.
- Cost information.
- Product status.

Products and services must share a consistent identity model.

## 13.3 Inventory

Features:

- Receive stock.
- Record stock movement.
- Adjust stock.
- Stocktaking.
- Reorder levels.
- Low-stock alerts.
- Stock reports.

All stock movements must have traceable reasons.

## 13.4 Point of Sale

Features:

- Search products.
- Add sale items.
- Calculate totals.
- Apply authorised discounts.
- Record payment.
- Generate receipt.
- Record returns.
- Record refunds.
- End-of-day summary.

POS must integrate with inventory and finance.

## 13.5 Orders

Features:

- Create order.
- Add items.
- Record customer.
- Prepare quotation.
- Confirm order.
- Track order status.
- Record payment.
- Complete fulfilment.
- Close order.

## 13.6 Printing Job Management

Features:

- Register printing job.
- Select customer.
- Record job requirements.
- Record paper size.
- Record colour or black-and-white.
- Record number of copies.
- Prepare quotation.
- Track approval.
- Track production.
- Mark ready.
- Record collection.
- Record payment.

Initial job statuses:

1. Received.
2. Under Review.
3. Quotation Prepared.
4. Awaiting Customer Approval.
5. Approved.
6. In Production.
7. Quality Check.
8. Ready for Collection.
9. Collected.
10. Completed.
11. Cancelled.

## 13.7 Procurement

Features:

- Supplier registration.
- Purchase request.
- Purchase order.
- Goods received.
- Supplier invoice.
- Outstanding payment record.

## 13.8 Finance

Implement:

- Chart of accounts.
- Journal entries.
- Double-entry posting.
- Sales posting.
- Expense recording.
- Cashbook.
- Accounts receivable.
- Accounts payable.
- Basic reconciliation.
- Trial balance.
- Income statement.
- Balance sheet foundations.

A simplified interface may hide accounting complexity, but the underlying accounting structure must remain correct.

## 13.9 Administration

Features:

- Tasks.
- Checklists.
- Employee responsibilities.
- Basic calendar.
- Reminders.
- Notices.
- Daily operational overview.

## 13.10 Reporting

Initial reports:

- Daily sales.
- Sales by period.
- Cash summary.
- Expenses.
- Stock position.
- Stock movements.
- Printing jobs.
- Customer balances.
- Supplier balances.
- Basic financial statements.

Reports must use verified records.

---

# 14. USER INTERFACE IMPLEMENTATION

## 14.1 Application Shell

Build the global interface first.

Required elements:

- Navigation panel.
- Command bar.
- Main workspace.
- Notification centre.
- Doku Assistant panel.

## 14.2 Role-Based Dashboards

Initial roles:

- Business Owner.
- Manager.
- Cashier.
- Sales Assistant.
- Stock Controller.
- Printing Operator.
- Administrator.

These are starting templates.

Businesses may configure roles later.

## 14.3 Command Centre

Initial capabilities:

- Daily sales overview.
- Cash overview.
- Stock alerts.
- Pending orders.
- Printing job status.
- Outstanding customer balances.
- Pending approvals.

## 14.4 Operations Centre

Initial capabilities:

- Daily tasks.
- Active orders.
- Printing queue.
- Inventory attention.
- Employee assignments.
- Operational notifications.

## 14.5 Interface Standards

Every module should use consistent:

- Navigation.
- Typography.
- Form behaviour.
- Buttons.
- Notifications.
- Tables.
- Dialogues.
- Error messages.
- Loading states.

---

# 15. DOKU INTELLIGENCE IMPLEMENTATION

AI must be introduced after essential business services are functional.

## 15.1 Doku Assistant

Initial capabilities:

- Answer questions about Doku.
- Explain business records.
- Assist with writing.
- Help prepare documents.
- Explain reports.
- Suggest operational improvements.

## 15.2 AI Provider Integration

Create a provider abstraction.

The application must not depend directly on one model provider.

## 15.3 Privacy Controls

Before sending information to an external AI service:

- Identify the data involved.
- Apply permission checks.
- Apply privacy rules.
- Obtain required approval.
- Minimise the information sent.
- Record permitted usage.

## 15.4 AI Limitations

AI must not independently:

- Approve payments.
- Change financial records.
- Grant permissions.
- Delete important records.
- Commit purchases.
- Publish marketing campaigns.

Such actions require appropriate authority.

## 15.5 Offline Behaviour

When AI is unavailable, core business operations must continue.

The application should clearly communicate AI availability.

---

# 16. COMPONENT ARCHITECTURE IMPLEMENTATION

Version 1 will establish the foundations of the component architecture.

## 16.1 Internal Components

Initial components may include:

- Customer Component.
- Inventory Component.
- POS Component.
- Printing Component.
- Finance Component.
- Reporting Component.

## 16.2 Component Contract

Every component should define:

- Identity.
- Name.
- Version.
- Dependencies.
- Permissions.
- API requirements.
- UI entry points.
- Configuration.
- Lifecycle.

## 16.3 Runtime

Initial internal components may execute within the trusted application environment.

Third-party executable components must not be granted unrestricted access.

## 16.4 Future Compatibility

The architecture should leave room for:

- Isolated component execution.
- Component SDK.
- Marketplace.
- Distributed execution.
- External service components.

The full third-party ecosystem is not required for Version 1.

---

# 17. SECURITY ENGINEERING

Security must be implemented throughout development.

## 17.1 Authentication

- Secure password storage.
- Session management.
- Login protection.
- Account status checks.

## 17.2 Authorisation

- Backend permission checks.
- Role-based access.
- Approval limits.
- Sensitive action restrictions.

## 17.3 Audit

Record significant actions, including:

- Login events.
- Financial postings.
- Refunds.
- Stock adjustments.
- User changes.
- Permission changes.
- Approvals.
- Data exports.

## 17.4 Data Protection

- Protect credentials.
- Protect local business data.
- Restrict file access.
- Secure backups.
- Avoid unnecessary external data transfers.

## 17.5 Application Security

- Validate all input.
- Protect APIs.
- Use secure configuration.
- Review dependencies.
- Avoid unsafe file execution.
- Protect against common web and application vulnerabilities.

## 17.6 Security Testing

Test that users cannot perform actions outside their authority.

Test that one business installation cannot access another business's data.

---

# 18. DEPLOYMENT ARCHITECTURE

## 18.1 Initial Deployment

One computer:

- Doku Desktop.
- Local Django backend.
- Local database.
- Local file storage.
- Background processing.

## 18.2 Pilot Deployment

After single-computer stability:

- Local server.
- PostgreSQL.
- Multiple Doku clients.
- Shared business services.
- Controlled network access.

## 18.3 Future Deployment

Later support:

- Multi-branch.
- Hybrid.
- Cloud.
- Doku Network.

## 18.4 Installation

The installation process should:

1. Check system requirements.
2. Install required application files.
3. Configure local services.
4. Initialise the database.
5. Create the first business.
6. Create the owner account.
7. Configure business settings.
8. Verify application health.

## 18.5 Updates

Updates must include:

- Version checks.
- Database migration.
- Backup verification.
- Application update.
- Health check.
- Rollback strategy where possible.

---

# 19. DEVELOPMENT PHASES

Development will be divided into twelve phases.

| Phase | Name | Main Outcome |
|---|---|---|
| 0 | Project Foundation | Development environment and repository |
| 1 | Platform Core | Identity, authority and configuration |
| 2 | Application Shell | Functional Doku desktop environment |
| 3 | Business Foundation | Customers, products and suppliers |
| 4 | Inventory and POS | Sales and stock operations |
| 5 | Orders and Printing | Printing and fulfilment workflows |
| 6 | Finance | Accounting foundations |
| 7 | Administration and Reporting | Daily management and reports |
| 8 | Productivity | Documents and file management |
| 9 | Intelligence | Doku Assistant |
| 10 | Integration and Stabilisation | Hardware and system reliability |
| 11 | Pilot and Release | Production-ready Version 1 |

The phases are sequential at the architectural level.

Some implementation tasks may overlap when dependencies permit.

---

# 20. DETAILED DEVELOPMENT MILESTONES

## MILESTONE 0 — PROJECT FOUNDATION

### Objective

Prepare the development environment.

### Tasks

- Create Git repository.
- Establish project structure.
- Configure Python environment.
- Install initial dependencies.
- Create Django project.
- Create the local browser client shell (Django templates + HTMX + Tailwind CSS).
- Establish configuration handling.
- Establish logging.
- Establish automated testing.
- Create development documentation.

### Deliverables

- Working repository.
- Launchable local browser client (web-first). The Kivy desktop port is a later milestone.
- Running Django backend.
- Basic API endpoint.
- Initial test suite.

### Completion Criteria

The desktop application can launch and communicate with the backend.

---

## MILESTONE 1 — PLATFORM CORE

### Objective

Establish the platform services.

### Tasks

- Implement identity.
- Implement login.
- Implement user management.
- Implement business registration.
- Implement business profile.
- Implement roles.
- Implement permissions.
- Implement configuration.
- Implement audit foundations.

### Deliverables

- Working authentication.
- Owner account.
- Employee accounts.
- Role assignment.
- Permission checks.
- Business configuration.

### Completion Criteria

A business owner can create an installation, log in and manage authorised users.

---

## MILESTONE 2 — APPLICATION SHELL

### Objective

Establish the Doku desktop environment.

### Tasks

- Build application shell.
- Build navigation.
- Build command bar.
- Build workspace.
- Build notification centre.
- Build assistant panel placeholder.
- Implement theme settings.
- Implement role-aware navigation.
- Establish reusable UI components.

### Deliverables

A functional Doku desktop environment.

### Completion Criteria

Users can navigate between initial business workspaces.

---

## MILESTONE 3 — BUSINESS FOUNDATION

### Objective

Establish the core business records.

### Tasks

- Customer records.
- Product catalogue.
- Service catalogue.
- Categories.
- Supplier records.
- Search.
- Basic customer history.
- Business profile settings.

### Deliverables

- Customer Centre.
- Product and Service Catalogue.
- Supplier records.

### Completion Criteria

The business can manage its customers, products, services and suppliers.

---

## MILESTONE 4 — INVENTORY AND POS

### Objective

Enable daily retail operations.

### Tasks

- Stock receiving.
- Stock movements.
- Stock adjustments.
- Stocktaking.
- Reorder levels.
- Sales interface.
- Payment recording.
- Receipt generation.
- Discounts and permissions.
- Returns and refunds.
- End-of-day sales summary.

### Deliverables

- Inventory Centre.
- POS.
- Receipt generation.
- Stock reports.

### Completion Criteria

A user can complete a sale and the system correctly updates stock and records the transaction.

---

## MILESTONE 5 — ORDERS AND PRINTING

### Objective

Support printing and service-based business operations.

### Tasks

- Create order.
- Create quotation.
- Register printing job.
- Define job specifications.
- Track approval.
- Track production.
- Track quality checks.
- Mark ready for collection.
- Record collection.
- Record payment.
- Link customer history.

### Deliverables

- Order Management.
- Printing Job Management.
- Quotation generation.
- Printing queue.

### Completion Criteria

A printing job can be registered, quoted, approved, produced, collected and financially recorded.

---

## MILESTONE 6 — FINANCE

### Objective

Establish reliable financial records.

### Tasks

- Chart of accounts.
- Journal entries.
- Double-entry posting.
- Sales posting.
- Expense recording.
- Cashbook.
- Receivables.
- Payables.
- Basic reconciliation.
- Financial reports.

### Deliverables

- Finance Centre.
- Financial transaction services.
- Basic financial statements.

### Completion Criteria

Financial transactions are traceable and accounting entries balance.

---

## MILESTONE 7 — ADMINISTRATION AND REPORTING

### Objective

Support daily management.

### Tasks

- Employee responsibilities.
- Tasks.
- Checklists.
- Reminders.
- Notices.
- Daily overview.
- Operational reporting.
- Stock reports.
- Sales reports.
- Customer debt reports.
- Printing job reports.

### Deliverables

- Administration Centre.
- Operations Centre foundations.
- Business reporting.

### Completion Criteria

The owner can review daily business activities and outstanding work.

---

## MILESTONE 8 — PRODUCTIVITY

### Objective

Introduce document and file productivity.

### Tasks

- Document templates.
- Business letters.
- Quotations.
- Receipts.
- PDF export.
- Basic document editing.
- File browsing.
- File previews.
- Safe file organisation.

### Deliverables

- Basic Creative Studio.
- Document generation.
- File management foundations.

### Completion Criteria

Users can create, save and export common business documents.

---

## MILESTONE 9 — DOKU INTELLIGENCE

### Objective

Introduce controlled AI assistance.

### Tasks

- Provider abstraction.
- Assistant interface.
- Context management.
- Permission checking.
- Privacy controls.
- Document assistance.
- Business report explanations.
- AI usage monitoring.

### Deliverables

- Doku Assistant.
- Controlled AI integration.
- AI activity records.

### Completion Criteria

The assistant can perform approved tasks without bypassing business permissions.

---

## MILESTONE 10 — INTEGRATION AND STABILISATION

### Objective

Make the product reliable in real operating conditions.

### Tasks

- Printer integration.
- Scanner integration where feasible.
- PDF printing.
- Backup.
- Restore.
- Data export.
- Application health checks.
- Performance testing.
- Security testing.
- Error recovery.
- Offline testing.
- Installation testing.

### Deliverables

- Integrated application.
- Backup and recovery.
- Stable installation package.

### Completion Criteria

The product can operate reliably on its target hardware.

---

## MILESTONE 11 — PILOT AND RELEASE

### Objective

Validate Doku in a real business.

### Tasks

- Select pilot business.
- Observe existing workflows.
- Configure Doku.
- Import initial data.
- Train users.
- Run daily operations.
- Collect feedback.
- Resolve critical defects.
- Validate backup and restoration.
- Prepare release documentation.

### Deliverables

- Pilot installation.
- User documentation.
- Release candidate.
- Version 1.0.

### Completion Criteria

The product meets its acceptance criteria and can support the agreed pilot workflows reliably.

---

# 21. MODULE DEPENDENCIES

The implementation order is important.

| Module | Depends On |
|---|---|
| Identity | Platform foundation |
| Organisation | Identity |
| Authority | Identity and Organisation |
| Customers | Platform foundation |
| Products | Platform foundation |
| Suppliers | Platform foundation |
| Inventory | Products and Data |
| POS | Products, Inventory, Customers |
| Orders | Customers, Products and Data |
| Printing | Customers, Orders and Products/Services |
| Procurement | Suppliers, Products and Inventory |
| Finance | Platform foundation and business transaction services |
| Reporting | Business and Finance data |
| Administration | Identity, Organisation and Authority |
| Doku Assistant | Platform APIs and Privacy controls |
| Creative Studio | Workspace and Document services |

## 21.1 Dependency Rule

A module must not independently duplicate another module's authoritative records.

For example:

- POS does not create its own separate inventory system.
- Printing does not create a separate customer database.
- Finance does not calculate sales independently from the sales records.
- Reporting does not become a second source of truth.

---

# 22. DEVELOPMENT WORKFLOW

Every feature should follow a controlled workflow.

## Step 1 — Define

Document the requirement.

## Step 2 — Design

Define:

- Data model.
- Business rules.
- API contract.
- Permissions.
- UI behaviour.
- Failure behaviour.

## Step 3 — Implement

Build the backend and interface.

## Step 4 — Test

Write and run tests.

## Step 5 — Review

Check security, maintainability and integration.

## Step 6 — Document

Update relevant documentation.

## Step 7 — Integrate

Merge the completed feature into the main development branch.

## Step 8 — Validate

Test the complete workflow.

## Step 9 — Release

Deliver a controlled build.

---

# 23. TESTING AND QUALITY ASSURANCE

Testing is mandatory throughout development.

## 23.1 Unit Tests

Test individual functions and business rules.

## 23.2 Integration Tests

Test interactions between modules.

Examples:

- POS and Inventory.
- POS and Finance.
- Orders and Customers.
- Printing and Orders.
- Procurement and Inventory.

## 23.3 API Tests

Test:

- Authentication.
- Permissions.
- Input validation.
- Error responses.
- Data ownership.
- API compatibility.

## 23.4 Workflow Tests

Test complete business processes.

Example:

Register customer
    ↓
Create printing job
    ↓
Prepare quotation
    ↓
Approve quotation
    ↓
Produce job
    ↓
Mark ready
    ↓
Collect job
    ↓
Record payment
    ↓
Update customer history
    ↓
Update financial records

## 23.5 Security Tests

Test unauthorised access and restricted actions.

## 23.6 Financial Tests

Verify:

- Balanced journals.
- Correct account postings.
- Accurate transaction totals.
- Correct reversals.
- Reconciliation integrity.

## 23.7 Recovery Tests

Test backup restoration, application recovery and data integrity.

## 23.8 User Acceptance Testing

Real users must test common workflows.

---

# 24. DATA MIGRATION AND BACKUP

## 24.1 Backup

Version 1 must support:

- Full business backup.
- Database backup.
- Document backup.
- Backup verification.
- Restore.

## 24.2 Backup Security

Backups must be protected against unauthorised access.

## 24.3 Data Export

Users should be able to export important records in appropriate formats.

## 24.4 Migration

The application must support controlled database migrations.

## 24.5 Recovery

Restoration procedures must be tested before production release.

A backup feature is not complete until restoration has been successfully tested.

---

# 25. PACKAGING AND INSTALLATION

## 25.1 Initial Target

Windows desktop should be evaluated as the first target platform, subject to confirmation from the pilot business.

Linux server deployment can be introduced for local-network installations.

## 25.2 Packaging

The release package should include:

- Desktop application.
- Required runtime dependencies.
- Backend services.
- Initial configuration.
- Database initialisation.
- Required assets.
- Installation instructions.

## 25.3 Installation Validation

Test:

- Fresh installation.
- First launch.
- Business creation.
- User creation.
- Database initialisation.
- Application restart.
- Backup.
- Update.
- Recovery.

## 25.4 Hardware Compatibility

Test with actual business hardware.

Priority devices:

- Desktop computers.
- Printers.
- Scanners.
- Barcode scanners.
- External storage devices.

---

# 26. VERSION CONTROL AND RELEASE MANAGEMENT

## 26.1 Git Strategy

Use Git for all source code and engineering documentation.

## 26.2 Branches

Recommended branches:

- main
- develop
- feature/*
- fix/*
- release/*

## 26.3 Commit Standards

Commit messages should describe the change.

Examples:

feat(inventory): add stock receiving

fix(pos): correct payment total calculation

test(finance): add journal balancing tests

docs(platform): update authority architecture

## 26.4 Versioning

Use semantic versioning.

Example:

1.0.0

Major.Minor.Patch

## 26.5 Release Process

Every release must include:

- Version.
- Release notes.
- Known issues.
- Database migration details.
- Backup instructions.
- Installation instructions.
- Recovery instructions.

---

# 27. DOCUMENTATION REQUIREMENTS

Documentation must evolve alongside the software.

Required documentation categories:

## Product Documentation

- Product requirements.
- Business workflows.
- User stories.
- Acceptance criteria.

## Architecture Documentation

- System architecture.
- Service boundaries.
- Data architecture.
- API contracts.
- Component architecture.

## Engineering Documentation

- Development environment.
- Repository structure.
- Coding standards.
- Testing.
- Deployment.
- Release management.

## User Documentation

- Installation.
- Business onboarding.
- User management.
- POS.
- Inventory.
- Printing jobs.
- Finance.
- Backup and restoration.

## Decision Documentation

Major technical decisions must be recorded.

Every decision should identify:

- Decision ID.
- Context.
- Options considered.
- Selected approach.
- Reason.
- Consequences.
- Status.

---

# 28. DEVELOPMENT TEAM AND RESPONSIBILITIES

The project may begin with a small development team or a single developer.

However, the engineering responsibilities must remain identifiable.

| Responsibility | Main Duties |
|---|---|
| Product Owner | Product direction and priorities |
| Architect | System structure and technical decisions |
| Backend Developer | Django and business services |
| Client/Web Developer | Local browser client; later KivyMD port |
| Database Engineer | Data design and integrity |
| AI Engineer | AI integration and orchestration |
| QA Engineer | Testing and validation |
| Security Reviewer | Security and privacy |
| Release Engineer | Packaging and deployment |

One person may perform several responsibilities during early development.

As the company grows, responsibilities can become dedicated roles.

---

# 29. ENGINEERING RISK REGISTER

| ID | Risk | Mitigation |
|---|---|---|
| ENG-001 | Excessive feature scope | Enforce Version 1 boundaries |
| ENG-002 | KivyMD interface limitations (desktop/mobile port later) | Prototype critical UI early in the web client; validate the Kivy port separately |
| ENG-003 | Printer compatibility | Test real hardware |
| ENG-004 | SQLite concurrency limitations | Move multi-user deployment to PostgreSQL |
| ENG-005 | Offline data conflicts | Establish explicit sync rules |
| ENG-006 | Accounting errors | Use deterministic accounting services |
| ENG-007 | AI privacy exposure | Apply Privacy Gateway controls |
| ENG-008 | Component security | Isolate third-party execution |
| ENG-009 | Poor performance | Profile before optimising |
| ENG-010 | Data loss | Test backups and restoration |
| ENG-011 | External provider failure | Provide graceful degradation |
| ENG-012 | Limited development resources | Deliver in milestones |
| ENG-013 | Unclear requirements | Validate with real businesses |
| ENG-014 | Packaging difficulties | Prototype installation early |
| ENG-015 | Unsupported dependencies | Review dependency maintenance and security |

---

# 30. VERSION 1 ACCEPTANCE CRITERIA

Doku Version 1 is ready for release when the following conditions are satisfied.

## 30.1 Platform

- Application launches successfully.
- Backend starts reliably.
- Business can be configured.
- Users can authenticate.
- Roles and permissions work.
- Audit records are created.

## 30.2 Business Operations

- Customers can be registered.
- Products and services can be managed.
- Inventory can be received and adjusted.
- Sales can be processed.
- Receipts can be generated.
- Orders can be tracked.
- Printing jobs can be managed.
- Suppliers can be recorded.

## 30.3 Finance

- Transactions are recorded.
- Journal entries balance.
- Sales and expenses are traceable.
- Customer balances can be reviewed.
- Basic financial reports can be generated.

## 30.4 Productivity

- Quotations can be generated.
- Documents can be exported.
- Basic files can be managed.

## 30.5 Reliability

- Essential operations work offline.
- Application errors are handled.
- Data survives normal restarts.
- Backup works.
- Restoration works.

## 30.6 Security

- Users cannot bypass backend permissions.
- Restricted actions require appropriate authority.
- Sensitive records are protected.
- Significant operations are auditable.

## 30.7 Usability

- A business user can complete common workflows.
- Navigation is understandable.
- Errors are clearly communicated.
- Basic user guidance is available.

## 30.8 Pilot Validation

The application has completed a controlled pilot using real business workflows.

Critical defects must be resolved before general release.

---

# 31. VERSION 1 RELEASE STRATEGY

## 31.1 Internal Prototype

Used by the development team.

Purpose:

- Validate architecture.
- Test core workflows.
- Identify technical limitations.

## 31.2 Controlled Pilot

Used by a selected business.

Purpose:

- Validate real operations.
- Observe usability.
- Test hardware.
- Collect feedback.

## 31.3 Release Candidate

A feature-complete build.

Purpose:

- Final testing.
- Security review.
- Recovery testing.
- Installation testing.

## 31.4 Version 1.0

The first production release.

The release must include:

- Installer.
- User documentation.
- Administration guide.
- Backup instructions.
- Release notes.
- Support process.

---

# 32. POST-VERSION 1 DEVELOPMENT

After Version 1, development should expand according to customer needs and technical readiness.

Potential priorities:

1. Multi-user local network deployment.
2. Improved workspace management.
3. Advanced Creative Studio.
4. Marketing and Presence Studio.
5. Advanced Business Intelligence.
6. Doku Component SDK.
7. Isolated Component Runtime.
8. Doku Local Intelligence improvements.
9. DIP expansion.
10. DAIS controlled agent capabilities.
11. Multi-branch support.
12. Cloud and hybrid deployment.
13. Component marketplace.
14. Fleet and Logistics.
15. Advanced security and communication capabilities.

These are roadmap candidates, not automatic commitments.

---

# 33. FINAL ENGINEERING DIRECTION

Doku Version 1 must be engineered with the long-term architecture in mind, but its first responsibility is to solve real business problems.

The engineering approach is:

1. Establish a reliable technical foundation.
2. Build the core business records.
3. Implement daily operations.
4. Establish financial integrity.
5. Provide a usable desktop environment.
6. Introduce productivity capabilities.
7. Add controlled AI assistance.
8. Validate with real businesses.
9. Release a stable product.
10. Expand through subsequent versions.

The first release should demonstrate that Doku can genuinely operate a business environment rather than merely display an impressive collection of interfaces.

**The measure of Version 1 success is not the number of features. It is the reliability and usefulness of the business workflows it delivers.**

---

**END OF DOCUMENT**

DOKUAI — DOKU VERSION 1 DEVELOPMENT AND ENGINEERING PLAN
```

---

## Engineering baseline

This plan establishes the implementation order. Three decisions are particularly important as we move into development:

1. **Django owns the business logic.** The local browser client and the later KivyMD port are interfaces, not the place where critical business rules live.
2. **Build one reliable business workflow at a time.** A completed sale, for example, must correctly update inventory, finance, receipts and customer records.
3. **Do not build the advanced AI ecosystem before the business foundation.** Doku must remain useful even when AI services or internet connectivity are unavailable.

The first engineering milestone is **Project Foundation**: setting up the repository, Python environment, Django backend and local browser client so they can communicate reliably. The Kivy desktop/mobile port follows after the web-first baseline is validated.