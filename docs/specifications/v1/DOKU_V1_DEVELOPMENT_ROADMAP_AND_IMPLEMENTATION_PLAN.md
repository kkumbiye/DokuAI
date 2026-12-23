
# DOKU V1
# DEVELOPMENT ROADMAP AND IMPLEMENTATION PLAN

Version: 1.0
Company: DokuAI
Product: Doku
Document Type: Development Roadmap and Implementation Plan
Status: Foundational Development Plan
Target Release: Doku Version 1.0

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. Development Vision
3. Development Objectives
4. Development Principles
5. V1 Product Scope
6. Development Strategy
7. Development Architecture
8. Development Workstreams
9. Development Phases
10. Phase 1 – Development Foundation
11. Phase 2 – Platform Core
12. Phase 3 – Desktop Application Foundation
13. Phase 4 – Business Identity and Organisation
14. Phase 5 – Product and Inventory Management
15. Phase 6 – Customer Management
16. Phase 7 – Point of Sale
17. Phase 8 – Financial Management
18. Phase 9 – Printing and Order Management
19. Phase 10 – Procurement
20. Phase 11 – Reporting and Business Intelligence
21. Phase 12 – Creative Studio Foundation
22. Phase 13 – AI Integration
23. Phase 14 – System Integration and Hardening
24. Phase 15 – Pilot Deployment
25. Development Dependencies
26. Milestone Management
27. Deliverable Management
28. Development Standards
29. Risk Management
30. Development Priorities
31. V1 Completion Criteria
32. Post-V1 Development
33. Final Development Strategy

---

# 1. INTRODUCTION

## 1.1 Purpose

This document defines the development roadmap for Doku Version 1.

It translates the existing product, architecture, database, API, desktop, security, testing and deployment specifications into an ordered implementation programme.

## 1.2 Intended Audience

This document is intended for:

- DokuAI founder.
- Software developers.
- Technical contributors.
- Future development teams.
- Quality assurance personnel.
- Product management.

## 1.3 Development Context

Doku is intended to become a universal intelligent business operating environment.

However, Version 1 must remain achievable as an initial product release.

The first implementation must establish the foundations that allow Doku to grow without requiring a complete architectural replacement.

---

# 2. DEVELOPMENT VISION

The development objective is to transform Doku from a documented architecture into a functioning business application.

The first version should demonstrate that Doku can manage essential business operations through one integrated environment.

The initial target is a stationery and printing business.

The resulting architecture must remain capable of supporting other business profiles in future releases.

---

# 3. DEVELOPMENT OBJECTIVES

DEV-001: Establish the Doku source code repository.

DEV-002: Implement the modular monolith architecture.

DEV-003: Establish the Django backend.

DEV-004: Establish the KivyMD desktop application.

DEV-005: Implement identity and permissions.

DEV-006: Implement business and organisation foundations.

DEV-007: Implement products and inventory.

DEV-008: Implement customer management.

DEV-009: Implement POS.

DEV-010: Implement financial foundations.

DEV-011: Implement printing and order workflows.

DEV-012: Implement procurement.

DEV-013: Implement reporting.

DEV-014: Implement basic Creative Studio functionality.

DEV-015: Integrate controlled AI capabilities.

DEV-016: Complete security and quality verification.

DEV-017: Deploy a working pilot installation.

---

# 4. DEVELOPMENT PRINCIPLES

## 4.1 Architecture Before Expansion

Establish stable foundational services before implementing numerous business features.

## 4.2 Complete Workflows

Prefer completing connected business workflows over creating many disconnected screens.

## 4.3 Incremental Development

Implement, test and integrate features progressively.

## 4.4 Reusable Foundations

Build shared capabilities that can support multiple business profiles.

## 4.5 Business Integrity

Financial and inventory operations must have reliable transactional foundations.

## 4.6 Security From the Beginning

Authentication, permissions and data isolation must not be postponed until the end.

## 4.7 Avoid Premature Complexity

Do not implement distributed infrastructure, microservices or advanced autonomous agents merely because they appear in the future architecture.

## 4.8 Documentation

Maintain technical documentation alongside implementation.

---

# 5. V1 PRODUCT SCOPE

## 5.1 Core Modules

Version 1 should deliver:

1. Doku Desktop Shell.
2. Identity and User Management.
3. Business Profile and Configuration.
4. Product and Service Catalogue.
5. Inventory Management.
6. Customer Management.
7. Point of Sale.
8. Basic Financial Management.
9. Printing Job Management.
10. Order Management.
11. Supplier and Procurement Management.
12. Basic Reporting.
13. Basic Creative Studio.
14. Backup and Data Export.
15. Audit and Activity Records.
16. Basic AI Assistance.

## 5.2 Initial Business Profile

Stationery and Printing.

## 5.3 Initial Deployment

Single computer and single business location.

## 5.4 Deferred Capabilities

The following remain future capabilities:

- Full multi-branch operations.
- Advanced enterprise administration.
- Full component marketplace.
- Distributed component runtime.
- Full DAIS autonomy.
- Advanced Agent Studio.
- Cloud CCTV and video security.
- Fleet and logistics.
- Advanced marketing automation.
- Full vector graphics editor.
- Advanced synchronisation.
- Enterprise deployment.

---

# 6. DEVELOPMENT STRATEGY

## 6.1 Modular Monolith

Doku V1 uses a modular monolith.

The backend remains one Django application with clearly separated business modules and service boundaries.

## 6.2 Desktop and Backend Separation

The desktop application communicates with the backend through APIs.

The desktop must not directly manipulate authoritative business records in the database.

## 6.3 Development Order

Build in this order:

1. Development infrastructure.
2. Platform foundations.
3. Desktop foundations.
4. Identity and organisation.
5. Business data.
6. Core business workflows.
7. Financial integration.
8. Creative and AI capabilities.
9. Quality and deployment.

## 6.4 Vertical Delivery

Each major module should progress through:

Requirements
    |
    v
Data Model
    |
    v
Business Services
    |
    v
API
    |
    v
Desktop Interface
    |
    v
Testing
    |
    v
Documentation
    |
    v
Integration

---

# 7. DEVELOPMENT ARCHITECTURE

## 7.1 Repository

Use the project structure established in:

DOKU_V1_PROJECT_STRUCTURE_AND_CODEBASE_ARCHITECTURE.md

## 7.2 Backend

Technology:

- Python.
- Django.
- Django REST Framework.
- Django ORM.
- SQLite initially.
- PostgreSQL for future multi-user deployment.

## 7.3 Desktop

Technology:

- Python.
- Kivy.
- KivyMD.

## 7.4 Shared Packages

Develop reusable packages for:

- Doku Core.
- Doku SDK.
- Doku UI.
- Doku Shared.

Only implement the portions required by V1.

## 7.5 API

Use versioned REST APIs.

Initial API prefix:

/api/v1/

## 7.6 Database

Use UUID identifiers, timezone-aware timestamps and decimal monetary values.

---

# 8. DEVELOPMENT WORKSTREAMS

Development is divided into connected workstreams.

## Workstream A – Platform Engineering

Responsible for:

- Repository.
- Configuration.
- Identity.
- Authority.
- API.
- Database.
- Logging.
- Events.
- Background tasks.

## Workstream B – Desktop Engineering

Responsible for:

- Application shell.
- Navigation.
- Workspaces.
- Forms.
- Tables.
- Dialogs.
- API client.
- Application state.

## Workstream C – Business Operations

Responsible for:

- Products.
- Inventory.
- Customers.
- POS.
- Orders.
- Procurement.
- Printing jobs.

## Workstream D – Financial Engineering

Responsible for:

- Cashbook.
- Payments.
- Expenses.
- Receivables.
- Payables.
- Accounting foundations.
- Financial reports.

## Workstream E – Intelligence and Creative

Responsible for:

- Creative Studio foundation.
- Document generation.
- AI assistant integration.
- OCR integration.
- Business assistance.

## Workstream F – Quality and Deployment

Responsible for:

- Automated testing.
- Security verification.
- Performance.
- Packaging.
- Installation.
- Backup.
- Release.

For a small development team, these are responsibilities, not necessarily separate departments or people.

---

# 9. DEVELOPMENT PHASES

The roadmap contains fifteen phases.

| Phase | Development focus |
|---|---|
| 1 | Development foundation |
| 2 | Platform core |
| 3 | Desktop application foundation |
| 4 | Identity and organisation |
| 5 | Products and inventory |
| 6 | Customer management |
| 7 | POS |
| 8 | Financial management |
| 9 | Printing and orders |
| 10 | Procurement |
| 11 | Reporting and intelligence |
| 12 | Creative Studio |
| 13 | AI integration |
| 14 | Integration and hardening |
| 15 | Pilot deployment |

The phases are ordered by dependency, not by fixed calendar duration.

---

# 10. PHASE 1 – DEVELOPMENT FOUNDATION

## Objective

Establish the development environment and source code foundation.

## Tasks

### 10.1 Development Environment

- Install supported Python version.
- Establish virtual environments.
- Install Git.
- Establish development editor.
- Configure terminal and debugging tools.

### 10.2 Repository

Create the Doku repository.

Establish:

- Main branch.
- Development branch.
- Feature branch conventions.
- Ignore files.
- README.
- Contribution conventions.

### 10.3 Project Structure

Create the documented directory structure.

Do not create unnecessary empty modules simply to fill the architecture.

### 10.4 Dependency Management

Establish:

- Dependency declarations.
- Version constraints.
- Locking strategy.
- Development dependencies.
- Production dependencies.

### 10.5 Quality Infrastructure

Configure:

- Automated tests.
- Formatting.
- Linting.
- Logging.
- Basic build checks.

## Deliverables

- Working repository.
- Reproducible development environment.
- Initial documentation.
- Dependency management.
- Test infrastructure.

## Completion Criteria

A developer can clone the repository, prepare the environment and run the initial project successfully.

---

# 11. PHASE 2 – PLATFORM CORE

## Objective

Establish the backend and foundational platform services.

## Tasks

### 11.1 Django Backend

Create the Django project.

Configure:

- Settings.
- Installed applications.
- Database.
- URL routing.
- Middleware.
- Logging.
- Environment configuration.

### 11.2 API Foundation

Implement:

- API versioning.
- Common response conventions.
- Validation.
- Error handling.
- Authentication integration points.
- API documentation.

### 11.3 Core Services

Begin implementing:

- Identity foundations.
- Organisation foundations.
- Authority foundations.
- Data access conventions.
- Configuration.
- Trust and audit foundations.

### 11.4 Events

Establish the initial database-backed event/outbox mechanism where needed.

Avoid introducing a separate distributed event infrastructure prematurely.

### 11.5 Background Tasks

Establish durable task records and controlled task execution.

## Deliverables

- Running Django backend.
- Database connectivity.
- Initial API.
- Core service foundations.
- Logging.
- Basic health endpoint.

## Completion Criteria

The backend starts reliably, exposes its API and passes foundational tests.

---

# 12. PHASE 3 – DESKTOP APPLICATION FOUNDATION

## Objective

Establish the Doku desktop environment.

## Tasks

### 12.1 Application Bootstrap

Create the KivyMD application entry point.

### 12.2 Application Shell

Implement:

- Main application window.
- Navigation panel.
- Command bar.
- Main workspace.
- Activity area.
- Doku Assistant entry point.

### 12.3 API Client

Implement:

- Backend connection.
- Request handling.
- Authentication integration.
- Error handling.
- Timeouts.
- Response parsing.

### 12.4 Workspace Foundation

Implement:

- Workspace definitions.
- Basic workspace switching.
- Saved layout information.
- Basic window resizing.

### 12.5 Design System

Establish reusable:

- Colours.
- Typography.
- Spacing.
- Buttons.
- Inputs.
- Dialogs.
- Tables.
- Navigation elements.

### 12.6 Offline Interface

Provide clear connection and offline states.

## Deliverables

- Running Doku desktop shell.
- Backend connectivity.
- Navigation.
- Initial workspace.
- Reusable UI elements.

## Completion Criteria

The desktop launches, connects to the local backend and displays a functioning application shell.

---

# 13. PHASE 4 – BUSINESS IDENTITY AND ORGANISATION

## Objective

Establish the business environment in which Doku operates.

## Tasks

### 13.1 Authentication

Implement:

- Login.
- Logout.
- Password handling.
- Session management.
- Account status.

### 13.2 Business Setup

Implement:

- Business registration within Doku.
- Business details.
- Business Profile selection.
- Regional configuration.
- Currency configuration.

### 13.3 User Management

Implement:

- User creation.
- User profiles.
- Account activation.
- Account suspension.

### 13.4 Roles and Permissions

Implement:

- Role creation.
- Permission assignment.
- Backend enforcement.
- Approval foundations.

### 13.5 Business Context

Establish business context validation for all business-scoped operations.

## Deliverables

- Authentication.
- Business environment.
- User management.
- Role and permission management.
- Initial audit events.

## Completion Criteria

An administrator can establish a business, create users and control access.

---

# 14. PHASE 5 – PRODUCT AND INVENTORY MANAGEMENT

## Objective

Establish product and stock management.

## Tasks

### 14.1 Product Catalogue

Implement:

- Product creation.
- Product editing.
- Product categories.
- Product identifiers.
- Barcode fields.
- Cost and selling prices.
- Product status.

### 14.2 Services

Support service records alongside physical products.

### 14.3 Inventory

Implement:

- Opening stock.
- Stock receipts.
- Stock movements.
- Stock adjustments.
- Stock balances.
- Reorder thresholds.

### 14.4 Stocktaking

Implement basic stocktake workflows.

### 14.5 Inventory Interface

Create:

- Product catalogue view.
- Stock overview.
- Product detail view.
- Stock movement history.
- Stock adjustment interface.

### 14.6 Integrity

Ensure all stock changes pass through controlled inventory services.

## Deliverables

- Product catalogue.
- Service catalogue.
- Inventory ledger.
- Stock balance management.
- Stocktaking.

## Completion Criteria

Users can register products, receive stock, adjust inventory and inspect stock movement history.

---

# 15. PHASE 6 – CUSTOMER MANAGEMENT

## Objective

Create a shared customer foundation.

## Tasks

### 15.1 Customer Records

Implement:

- Customer registration.
- Contact information.
- Customer type.
- Customer status.
- Customer notes.

### 15.2 Customer History

Connect customers to:

- Sales.
- Orders.
- Printing jobs.
- Payments.
- Outstanding balances.

### 15.3 Customer Accounts

Implement basic credit and balance tracking with appropriate financial controls.

### 15.4 Interface

Create:

- Customer list.
- Customer profile.
- Customer history.
- Customer search.

## Deliverables

- Customer management.
- Customer history.
- Basic customer account support.

## Completion Criteria

Users can manage customers and access their authorised business history.

---

# 16. PHASE 7 – POINT OF SALE

## Objective

Implement the first complete daily business transaction workflow.

## Tasks

### 16.1 Sales Interface

Implement:

- Product search.
- Barcode entry where supported.
- Sales cart.
- Quantity editing.
- Discounts.
- Subtotals.
- Totals.

### 16.2 Payment

Support the payment methods selected for the pilot.

Initially prioritise manually recorded payment methods such as cash.

Additional payment integrations must be validated separately.

### 16.3 Sale Processing

Implement:

- Sale validation.
- Payment recording.
- Transaction completion.
- Inventory deduction.
- Receipt generation.
- Audit events.

### 16.4 Returns and Refunds

Implement controlled returns and refunds.

### 16.5 Cash Register

Implement basic:

- Opening balance.
- Cash movements.
- Closing balance.
- End-of-day reconciliation.

### 16.6 Offline Operation

Ensure local sales continue without internet connectivity.

## Deliverables

- Working POS.
- Sales records.
- Payment records.
- Receipt generation.
- Inventory integration.
- Basic cash reconciliation.

## Completion Criteria

A user can complete a sale and verify that inventory and financial records reflect the transaction correctly.

---

# 17. PHASE 8 – FINANCIAL MANAGEMENT

## Objective

Establish reliable basic business financial management.

## Tasks

### 17.1 Financial Foundation

Implement:

- Chart of accounts foundation.
- Journal structure.
- Financial periods.
- Transaction references.

### 17.2 Cashbook

Implement:

- Cash receipts.
- Cash payments.
- Cash movements.
- Cash balances.

### 17.3 Expenses

Implement:

- Expense categories.
- Expense records.
- Supporting documents.
- Approval where required.

### 17.4 Receivables

Implement:

- Customer balances.
- Credit sales.
- Customer payments.
- Outstanding amounts.

### 17.5 Payables

Implement:

- Supplier balances.
- Supplier invoices.
- Supplier payments.

### 17.6 Reporting

Implement basic:

- Sales summaries.
- Expense summaries.
- Cash summaries.
- Outstanding balances.

### 17.7 Financial Integrity

Verify double-entry foundations and transaction consistency.

## Deliverables

- Cashbook.
- Expense management.
- Basic receivables.
- Basic payables.
- Accounting foundations.
- Financial summaries.

## Completion Criteria

The system can explain and trace basic financial activity without relying on invented AI calculations.

---

# 18. PHASE 9 – PRINTING AND ORDER MANAGEMENT

## Objective

Support the initial stationery and printing business workflow.

## Tasks

### 18.1 Order Foundation

Implement shared order records and workflow states.

### 18.2 Printing Jobs

Implement:

- Job registration.
- Customer details.
- Document requirements.
- Quantity.
- Paper requirements.
- Colour requirements.
- Quotation.
- Approval.
- Production status.
- Completion.
- Collection.

### 18.3 Job Queue

Create a production queue.

### 18.4 Document Processing

Implement:

- PDF generation.
- Document attachments.
- File references.
- Print-ready document handling.

### 18.5 Printing Integration

Connect to supported operating system printer interfaces.

### 18.6 Financial Integration

Connect quotations, payments and completed orders to financial services.

### 18.7 Inventory Integration

Where configured, account for relevant materials and consumables.

## Deliverables

- Order management.
- Printing job management.
- Production queue.
- Quotation and receipt workflows.
- Printer integration.

## Completion Criteria

A printing job can progress from customer request through quotation, production, payment and collection.

---

# 19. PHASE 10 – PROCUREMENT

## Objective

Implement basic supplier and purchasing workflows.

## Tasks

### 19.1 Supplier Management

Implement supplier records and contact information.

### 19.2 Purchasing

Implement:

- Purchase requests.
- Purchase orders.
- Supplier references.
- Purchase records.

### 19.3 Goods Receiving

Implement:

- Goods received records.
- Quantity verification.
- Inventory updates.
- Discrepancy handling.

### 19.4 Supplier Invoices

Connect supplier invoices to payable records.

### 19.5 Supplier Payments

Implement controlled payment recording.

## Deliverables

- Supplier management.
- Purchase orders.
- Goods receiving.
- Supplier invoice tracking.
- Basic supplier payment management.

## Completion Criteria

Users can trace a purchase from supplier selection through goods receipt and financial recording.

---

# 20. PHASE 11 – REPORTING AND BUSINESS INTELLIGENCE

## Objective

Give business owners visibility into business performance.

## Tasks

### 20.1 Operational Reports

Implement:

- Daily sales.
- Product sales.
- Stock levels.
- Stock movements.
- Printing job status.
- Outstanding customer balances.

### 20.2 Financial Reports

Implement:

- Cash summary.
- Revenue summary.
- Expense summary.
- Receivables.
- Payables.

### 20.3 Dashboard

Create an initial business dashboard showing:

- Sales activity.
- Stock alerts.
- Printing workload.
- Outstanding payments.
- Operational notifications.

### 20.4 Data Integrity

Reports must derive from authoritative business records.

### 20.5 Intelligence

Introduce descriptive insights only where supported by actual data.

## Deliverables

- Basic reports.
- Business dashboard.
- Operational summaries.
- Financial summaries.

## Completion Criteria

The business owner can understand important business activity using traceable reports.

---

# 21. PHASE 12 – CREATIVE STUDIO FOUNDATION

## Objective

Establish a useful first version of Doku Creative Studio.

## Tasks

### 21.1 Document Creation

Implement basic document creation and editing.

### 21.2 Templates

Support templates for:

- Letters.
- Quotations.
- Reports.
- Business documents.
- Receipts.
- Simple promotional materials.

### 21.3 PDF Export

Implement PDF generation and export.

### 21.4 Creative Workspace

Establish a consistent creative workspace foundation.

### 21.5 Printing Integration

Allow generated documents to enter the printing workflow.

### 21.6 Future Architecture

Preserve extension points for advanced graphics, image editing and Live AI Creation.

## Deliverables

- Basic document editor.
- Template management.
- PDF export.
- Printing integration.

## Completion Criteria

Users can create, edit, export and print basic business documents.

---

# 22. PHASE 13 – AI INTEGRATION

## Objective

Introduce useful AI assistance without making core business operations dependent on AI.

## Tasks

### 22.1 AI Integration Boundary

Create a controlled AI service interface.

### 22.2 Provider Configuration

Support a configured AI provider.

Keep provider-specific implementation separate from business services.

### 22.3 AI Assistant

Implement basic assistance for:

- Explaining Doku features.
- Drafting business documents.
- Summarising permitted business information.
- Helping users navigate workflows.

### 22.4 OCR

Evaluate and integrate OCR for scanned documents where practical.

### 22.5 Document Classification

Introduce basic document classification with user review.

### 22.6 Privacy Controls

Control which data can be sent to external AI providers.

### 22.7 Failure Handling

AI provider failure must not interrupt essential business operations.

### 22.8 Authority

AI suggestions must not bypass business permissions or approval requirements.

## Deliverables

- AI integration interface.
- Configured provider.
- Basic Doku Assistant.
- Initial OCR capability where feasible.
- Privacy controls.

## Completion Criteria

AI can assist users while business records and protected actions remain controlled by Doku's authoritative services.

---

# 23. PHASE 14 – SYSTEM INTEGRATION AND HARDENING

## Objective

Prepare the integrated product for real business use.

## Tasks

### 23.1 Integration

Verify that all V1 modules operate together.

### 23.2 Security

Complete security testing.

### 23.3 Data Integrity

Verify:

- Sales.
- Inventory.
- Payments.
- Journals.
- Customer balances.
- Supplier balances.
- Printing jobs.

### 23.4 Performance

Test on representative pilot hardware.

### 23.5 Reliability

Test interrupted operations and recovery.

### 23.6 Packaging

Create the production installation package.

### 23.7 Backup

Verify backup and restoration.

### 23.8 Documentation

Prepare:

- Installation guide.
- User guide.
- Administrator guide.
- Troubleshooting guide.
- Release notes.

## Deliverables

- Integrated Doku V1.
- Tested installation package.
- Security report.
- QA report.
- User documentation.
- Recovery documentation.

## Completion Criteria

All release quality gates are satisfied.

---

# 24. PHASE 15 – PILOT DEPLOYMENT

## Objective

Validate Doku in a real stationery and printing business.

## Tasks

### 24.1 Pilot Preparation

- Select pilot business.
- Confirm computer compatibility.
- Confirm peripheral compatibility.
- Prepare business data.
- Prepare installation.
- Prepare user training.

### 24.2 Installation

Install and configure Doku.

### 24.3 Initial Data

Register:

- Business details.
- Users.
- Products.
- Services.
- Suppliers.
- Customers.
- Opening stock.
- Relevant balances.

### 24.4 User Training

Train users on their actual responsibilities.

### 24.5 Operational Evaluation

Observe daily business operations.

### 24.6 Defect Resolution

Record and resolve defects.

### 24.7 Pilot Review

Evaluate:

- Reliability.
- Accuracy.
- Ease of use.
- Performance.
- Business value.
- User feedback.

## Deliverables

- Pilot installation.
- Pilot operation records.
- Defect register.
- User feedback.
- Pilot evaluation report.

## Completion Criteria

The pilot demonstrates that Doku can reliably support its agreed core business workflows.

---

# 25. DEVELOPMENT DEPENDENCIES

The development sequence must respect important dependencies.

## 25.1 Foundational Dependencies

Identity must precede protected business operations.

Business context must precede business-scoped data access.

Product records must precede inventory operations.

Inventory must be integrated before POS is considered complete.

Customer records must precede full customer account workflows.

Financial foundations must precede reliable financial reporting.

Order foundations must precede printing job integration.

Backup and recovery must be established before production deployment.

## 25.2 Dependency Diagram

Development Foundation
        |
        v
Platform Core
        |
        v
Desktop Foundation
        |
        v
Identity and Organisation
        |
        v
Products and Inventory
        |
        +----------+
        |          |
        v          v
    Customers     Procurement
        |          |
        +-----+----+
              |
              v
             POS
              |
              v
           Finance
              |
              v
       Orders and Printing
              |
              v
          Reporting
              |
       +------+------+
       |             |
       v             v
 Creative Studio    AI
       |             |
       +------+------+
              |
              v
      Integration and QA
              |
              v
        Pilot Deployment

Note: Some workstreams may proceed in parallel once their foundations are stable. The diagram represents major dependencies rather than an inflexible schedule.

---

# 26. MILESTONE MANAGEMENT

## M1 – Development Foundation Complete

Repository and development environment operational.

## M2 – Platform Core Complete

Backend and initial platform services operational.

## M3 – Desktop Foundation Complete

Doku desktop shell connected to backend.

## M4 – Business Environment Complete

Business setup, authentication and permissions operational.

## M5 – Product and Inventory Complete

Product catalogue and inventory management operational.

## M6 – Customer Management Complete

Customer records and history operational.

## M7 – POS Complete

Core sales workflow operational.

## M8 – Financial Foundation Complete

Cashbook and basic financial records operational.

## M9 – Printing Workflow Complete

Printing jobs and order workflows operational.

## M10 – Procurement Complete

Supplier purchasing workflows operational.

## M11 – Reporting Complete

Basic business reporting operational.

## M12 – Creative Studio Foundation Complete

Document creation and PDF export operational.

## M13 – AI Integration Complete

Basic controlled AI assistance operational.

## M14 – V1 Release Candidate

Integrated application passes release testing.

## M15 – Pilot Complete

Doku successfully completes its initial pilot evaluation.

---

# 27. DELIVERABLE MANAGEMENT

Every phase must produce tangible deliverables.

Examples:

- Source code.
- Database migrations.
- API endpoints.
- Desktop screens.
- Business services.
- Automated tests.
- Technical documentation.
- User documentation.
- Release packages.

A phase is not complete simply because implementation has started.

## 27.1 Definition of Done

A feature is complete when:

1. Requirements are understood.
2. Data structures are implemented.
3. Business rules are implemented.
4. API contracts are implemented.
5. User interface is implemented where required.
6. Permissions are enforced.
7. Tests pass.
8. Errors are handled.
9. Documentation is updated.
10. Integration is verified.

---

# 28. DEVELOPMENT STANDARDS

## 28.1 Code Quality

Use consistent Python style and naming conventions.

## 28.2 Business Logic

Keep authoritative business rules in backend services.

## 28.3 Database Access

Use controlled ORM and service-layer access.

## 28.4 API Contracts

Keep API behaviour documented and versioned.

## 28.5 Testing

Add tests for important business rules and workflows.

## 28.6 Security

Never bypass authentication, permissions or business isolation for convenience.

## 28.7 Git

Use meaningful commits and review significant changes.

## 28.8 Documentation

Update specifications when implementation decisions change.

## 28.9 Architecture Changes

Record significant deviations from the approved architecture.

---

# 29. RISK MANAGEMENT

## 29.1 Development Scope

Risk:
Attempting to build the entire Doku vision in V1.

Response:
Enforce the V1 scope and defer advanced capabilities.

## 29.2 Technical Complexity

Risk:
Implementing complex architecture before proving core workflows.

Response:
Use a modular monolith and incremental infrastructure.

## 29.3 Financial Integrity

Risk:
Incorrect calculations or inconsistent transactions.

Response:
Use deterministic financial services and dedicated tests.

## 29.4 Offline Operation

Risk:
Data inconsistency during network interruptions.

Response:
Keep initial deployment single-computer and test local operations thoroughly.

## 29.5 Hardware Compatibility

Risk:
Printer and scanner differences.

Response:
Maintain a tested compatibility register.

## 29.6 AI Cost and Reliability

Risk:
External AI dependency creates unpredictable costs or failures.

Response:
Keep AI optional and isolate provider integrations.

## 29.7 Developer Capacity

Risk:
The size of the platform exceeds available development resources.

Response:
Prioritise complete workflows, reuse foundations and keep the release scope practical.

## 29.8 Deployment Complexity

Risk:
Installation becomes difficult for non-technical users.

Response:
Build and test installation early rather than leaving it until the final stage.

---

# 30. DEVELOPMENT PRIORITIES

## Priority 1 – Essential

- Repository.
- Backend.
- Desktop shell.
- Identity.
- Business setup.
- Product catalogue.
- Inventory.
- Customers.
- POS.
- Financial foundations.
- Printing jobs.
- Backup.
- Security.
- Testing.

## Priority 2 – Important

- Procurement.
- Reports.
- Basic Creative Studio.
- PDF export.
- Hardware integration.
- AI assistance.

## Priority 3 – Future Expansion

- Advanced AI agents.
- Advanced workspace management.
- Multi-branch synchronisation.
- Advanced marketing.
- Component marketplace.
- Enterprise administration.
- Fleet and logistics.
- Video and CCTV.
- Advanced creative tools.

---

# 31. V1 COMPLETION CRITERIA

Doku V1 is considered complete when:

1. It installs on its supported operating system.
2. It launches reliably.
3. It supports a configured business.
4. It supports authenticated users and permissions.
5. It manages products and inventory.
6. It manages customers.
7. It processes sales.
8. It records payments.
9. It maintains basic financial records.
10. It manages printing jobs and orders.
11. It supports basic procurement.
12. It produces essential business reports.
13. It creates and exports basic documents.
14. It supports its agreed AI assistance capabilities.
15. It operates locally without requiring internet for essential operations.
16. It protects business records.
17. It creates and restores backups.
18. It passes critical testing.
19. It has installation and user documentation.
20. It completes its controlled pilot evaluation.

---

# 32. POST-V1 DEVELOPMENT

After V1 has been validated, development can expand into:

## V1.1 – Stability and Usability

- Pilot improvements.
- Performance improvements.
- Better reporting.
- More hardware support.
- Workflow refinement.

## V1.2 – Multi-User Foundation

- Local network deployment.
- PostgreSQL.
- Multiple users.
- Stronger concurrency controls.
- Centralised local administration.

## V1.3 – Business Expansion

- Additional Business Profiles.
- Advanced procurement.
- Improved CRM.
- More comprehensive finance.
- Expanded Creative Studio.

## V2 – Connected Doku Environment

- Multi-branch capabilities.
- Advanced synchronisation.
- Doku Cloud.
- Enhanced Doku Prime relationship.
- Advanced AI services.
- Agent Studio foundations.

## Future Platform Development

- DAIS.
- Component marketplace.
- Distributed runtime.
- Enterprise capabilities.
- Advanced workspace orchestration.
- Full Doku ecosystem.

These are planning targets, not guaranteed release dates or commitments.

---

# 33. FINAL DEVELOPMENT STRATEGY

Doku must be developed as a long-term platform through achievable, verifiable releases.

The initial development must focus on a complete and dependable business environment.

The first objective is not to build every feature described in the Doku vision.

It is to build a strong foundation and deliver a product that genuinely helps a real business operate.

The architecture must support future expansion without forcing unnecessary complexity into the first release.

**Build the foundation correctly. Complete the essential workflows. Prove the product in a real business. Expand from evidence.**

---

END OF DOCUMENT

DOKUAI
DOKU V1 DEVELOPMENT ROADMAP AND IMPLEMENTATION PLAN
