
# DOKU V1
# TECHNICAL ARCHITECTURE AND SYSTEM DESIGN

Version: 1.0
Company: DokuAI
Product: Doku
Document Type: Technical Architecture Specification
Status: Foundational Architecture
Target Release: Doku Version 1.0

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first. The primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS + small vanilla JS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Kivy/KivyMD is the later desktop and mobile port target; KivyMD statements below describe that port unless updated.

---

# TABLE OF CONTENTS

1. Introduction
2. Architectural Objectives
3. Architecture Principles
4. System Overview
5. Logical Architecture
6. Physical Deployment Architecture
7. Application Layer Architecture
8. Desktop Application Architecture
9. Backend Architecture
10. Platform Core Architecture
11. Business Domain Architecture
12. Component Architecture
13. API Architecture
14. Database Architecture
15. Data Model Overview
16. Business Workflow Architecture
17. Event and Background Processing Architecture
18. Local-First Architecture
19. Synchronisation Architecture
20. Doku Intelligence Architecture
21. File and Document Architecture
22. Printing and Scanner Integration
23. Security Architecture
24. Audit and Trust Architecture
25. Configuration Architecture
26. Error Handling and Recovery
27. Logging and Monitoring
28. Deployment Architecture
29. Application Lifecycle
30. Scalability and Extensibility
31. Technology Decisions
32. Architectural Constraints
33. Technical Risk Register
34. Architecture Validation
35. Future Architecture Evolution
36. Conclusion

---

# 1. INTRODUCTION

## 1.1 Purpose

This document defines the technical architecture of Doku Version 1.

It describes the internal structure of the application, its software layers, services, data boundaries, communication mechanisms and deployment arrangements.

It serves as the technical reference for implementation.

## 1.2 Architecture Scope

The architecture covers:

- Desktop application.
- Backend services.
- Database.
- Business modules.
- Platform services.
- Component foundations.
- API communication.
- Local file storage.
- Printing and scanning.
- AI integration.
- Security.
- Background processing.
- Deployment and recovery.

## 1.3 Architecture Boundary

Doku Version 1 is a local-first application designed initially for a single business installation.

The architecture must preserve a path towards:

- Multiple computers.
- Local network deployment.
- Multiple branches.
- Cloud deployment.
- Hybrid deployment.
- Distributed components.
- DokuAI Intelligence Platform.
- Doku Autonomous Intelligence System.

These future capabilities must not force unnecessary complexity into Version 1.

---

# 2. ARCHITECTURAL OBJECTIVES

The architecture must achieve the following objectives.

### ARC-001: Modularity

Every major business domain must have a defined responsibility.

### ARC-002: Separation of Concerns

The user interface, business logic, data access and integrations must remain separated.

### ARC-003: API-First Design

Business functionality must be accessible through documented APIs.

### ARC-004: Local-First Operation

Essential business functionality must operate without internet connectivity.

### ARC-005: Data Integrity

Business and financial records must remain consistent and traceable.

### ARC-006: Security

Authentication, authorisation, privacy and audit must be foundational.

### ARC-007: Extensibility

Future modules must be introduced without unnecessarily modifying unrelated modules.

### ARC-008: Replaceability

External services and AI providers must be replaceable through defined interfaces.

### ARC-009: Recovery

The application must support backup, restoration and controlled recovery.

### ARC-010: Scalability

The architecture must support future growth from one computer to larger deployments.

---

# 3. ARCHITECTURE PRINCIPLES

Doku follows these principles:

1. One universal application.
2. Configurable business profiles.
3. Modular internal architecture.
4. API-first communication.
5. Local-first business operations.
6. Backend-authoritative business rules.
7. Service-owned data boundaries.
8. Least-privilege access.
9. Human approval for consequential actions.
10. Replaceable integrations.
11. Controlled component execution.
12. Explicit data synchronisation.
13. Documented interfaces.
14. Incremental infrastructure.
15. Backward-compatible evolution where practical.

---

# 4. SYSTEM OVERVIEW

Doku consists of several cooperating architectural layers.

1. Presentation Layer.
2. Application Interface Layer.
3. Platform Services Layer.
4. Business Services Layer.
5. Integration Layer.
6. Data Layer.
7. Intelligence Layer.
8. Runtime and Infrastructure Layer.

These layers represent logical responsibilities. They do not necessarily represent separate servers or processes.

## 4.1 Main System Diagram

                 DOKU ECOSYSTEM
                       |
          +------------+------------+
          |                         |
   DOKU WEB CLIENT (V1)      KIVY PORT (LATER)
   browser, Django templates  KivyMD desktop/mobile
          |                         |
          +------------+------------+
                       |
                  API LAYER
                       |
                DJANGO BACKEND
                       |
        +--------------+--------------+
        |              |              |
   PLATFORM         BUSINESS      INTEGRATION
   SERVICES         SERVICES       SERVICES
        |              |              |
   Identity          POS           Printers
   Organisation      Inventory     Scanners
   Authority         Orders        File Storage
   Configuration     Finance       AI Providers
   Trust             Printing      External APIs
   Data              Customers
   Synchronisation   Procurement
        |              |
        +------+-------+
               |
           DATA LAYER
               |
       +-------+-------+
       |               |
    DATABASE       FILE STORAGE
       |               |
   Business Data   Documents
   Transactions    Images
   Configuration   PDFs
   Audit           Attachments
               |
         BACKGROUND TASKS
               |
        DOKU LOCAL INTELLIGENCE

## 4.2 Main System Components

### Doku Desktop

The primary user interface.

### Doku Backend

The authoritative application and business logic engine.

### Doku Platform Services

Shared foundational services used by all business modules.

### Doku Business Services

The business capabilities that users interact with.

### Doku Integration Services

Interfaces to hardware, files and external providers.

### Doku Local Intelligence

Local AI-assisted functionality and orchestration foundations.

### Doku Data Layer

Persistent structured records and associated files.

---

# 5. LOGICAL ARCHITECTURE

## 5.1 Presentation Layer

Responsible for:

- Screens.
- Forms.
- Navigation.
- Dashboards.
- Workspaces.
- Dialogues.
- Notifications.
- Visual feedback.

Technology: Django templates, HTMX, Tailwind CSS and small vanilla JS for the V1 local browser client; Kivy and KivyMD for the later desktop/mobile port.

## 5.2 API Layer

Responsible for:

- Request handling.
- Authentication enforcement.
- Request validation.
- Response formatting.
- API versioning.
- Service invocation.

Technology: Django REST Framework.

## 5.3 Platform Services Layer

Responsible for:

- Identity.
- Organisation.
- Authority.
- Configuration.
- Data access.
- Trust and audit.
- Deployment.
- Synchronisation foundations.

## 5.4 Business Services Layer

Responsible for:

- Customers.
- Products.
- Inventory.
- Sales.
- Orders.
- Printing.
- Procurement.
- Finance.
- Administration.
- Reporting.

## 5.5 Integration Layer

Responsible for:

- Printer communication.
- Scanner communication.
- File operations.
- PDF generation.
- External AI providers.
- External business services.

## 5.6 Data Layer

Responsible for:

- Relational data.
- File references.
- Persistent task records.
- Audit records.
- Configuration.

## 5.7 Intelligence Layer

Responsible for:

- AI provider abstraction.
- Assistant requests.
- Context preparation.
- Permission checks.
- Task planning.
- AI response validation.
- Controlled tool invocation.

---

# 6. PHYSICAL DEPLOYMENT ARCHITECTURE

## 6.1 Initial Single-Computer Deployment

The first installation operates on one computer.

                   USER
                    |
                    |
             DOKU DESKTOP
                    |
             LOCAL API CLIENT
                    |
             DJANGO BACKEND
                    |
          +---------+---------+
          |                   |
       DATABASE           FILE STORAGE
          |
       BACKGROUND TASKS
          |
       LOCAL SERVICES

The desktop application communicates with the backend through a local interface.

The database and business files remain within the installation's controlled storage environment.

## 6.2 Local Network Deployment

Future local network arrangement:

              COMPUTER 1
             DOKU DESKTOP
                   |
                   |
              LOCAL NETWORK
                   |
             DOKU SERVER
                   |
          +--------+--------+
          |                 |
       POSTGRESQL       FILE STORAGE
          |
          |
       COMPUTER 2
      DOKU DESKTOP

A local server hosts the authoritative business services.

Other computers use the same backend.

## 6.3 Cloud and Hybrid Deployment

Future cloud deployment may separate:

- Business application services.
- Business database.
- File storage.
- AI inference.
- Background processing.
- Monitoring.

Doku Prime remains an ecosystem and intelligence coordination service.

It must not receive unrestricted access to private business records.

---

# 7. APPLICATION LAYER ARCHITECTURE

The application is divided into the following logical systems.

## 7.1 Doku Application Shell

The application shell manages:

- Startup.
- Shutdown.
- Authentication presentation.
- Navigation.
- Workspace management.
- Notifications.
- Theme.
- Global application state.

## 7.2 Workspace Manager

Responsible for:

- Workspace creation.
- Component placement.
- Docking.
- Floating panels.
- Resizing.
- Layout persistence.
- Workspace profiles.
- Session restoration.

## 7.3 Navigation Manager

Responsible for:

- Main navigation.
- Module navigation.
- Workspace switching.
- Context selection.
- Role-aware presentation.

## 7.4 Notification Manager

Responsible for:

- Business notifications.
- Workflow notifications.
- Approval requests.
- System notifications.
- Integration warnings.

## 7.5 Assistant Interface

Provides access to Doku Assistant.

It must communicate with the backend through controlled assistant APIs.

---

# 8. DESKTOP APPLICATION ARCHITECTURE

## 8.1 Technology

- Python.
- Kivy.
- KivyMD.

## 8.2 Internal Structure

The desktop application should separate:

### UI Components

Reusable visual elements.

### Screens

Complete application screens and workspace views.

### View Models or Presentation Controllers

Manage presentation state and user interactions.

### API Client

Communicates with the backend.

### Local Presentation Storage

Stores non-authoritative preferences and workspace layouts.

### Integration Adapters

Manage approved local hardware interactions.

## 8.3 UI Communication

The desktop application must not directly access authoritative business tables.

The communication flow is:

User Action
    |
UI Component
    |
Presentation Controller
    |
API Client
    |
Django API
    |
Business Service
    |
Database

## 8.4 UI Responsiveness

Long-running operations must not block the main UI thread.

Examples:

- Report generation.
- PDF generation.
- OCR.
- Large file operations.
- AI requests.
- Backup.

Use appropriate background execution and UI state updates.

## 8.5 Desktop Failure Handling

The UI must handle:

- Backend unavailable.
- Request timeout.
- Authentication expiry.
- Permission denial.
- Validation failure.
- Database unavailable.
- External service unavailable.

Users must receive understandable messages.

---

# 9. BACKEND ARCHITECTURE

## 9.1 Technology

- Django.
- Django REST Framework.
- Python.

## 9.2 Backend Responsibilities

The backend owns:

- Business rules.
- Authentication enforcement.
- Authorisation.
- Data validation.
- Financial calculations.
- Transaction management.
- Workflow transitions.
- API responses.
- Audit generation.

## 9.3 Internal Service Structure

A business module should contain clearly separated responsibilities.

Example:

INVENTORY MODULE

- Models.
- Serializers.
- API views.
- Domain services.
- Business rules.
- Permissions.
- Events.
- Tests.

## 9.4 Domain Service Rule

Important business operations must be implemented in explicit service functions or domain operations.

API views should not become containers for complex business logic.

## 9.5 Transaction Boundaries

Operations involving multiple related records must use database transactions.

Example:

Processing a sale may require:

1. Create sale.
2. Create sale items.
3. Record payment.
4. Create stock movements.
5. Create financial postings.
6. Create receipt reference.
7. Record audit events.

The operation must either complete consistently or be recoverable without leaving partially committed business records.

Use database transactions for operations that must be atomic.

External actions such as printing a physical document cannot be rolled back by a database transaction. These require explicit workflow states and retry handling.

---

# 10. PLATFORM CORE ARCHITECTURE

The foundational services are based on the Doku Platform Core Architecture.

## PC-01: Identity Service

Manages:

- Users.
- Credentials.
- Authentication.
- Sessions.
- Device identities.

## PC-02: Organisation Service

Manages:

- Business identity.
- Legal entities.
- Branches.
- Departments.
- Teams.

Version 1 initially uses one business installation.

## PC-03: Authority Service

Manages:

- Roles.
- Permissions.
- Approval policies.
- Approval records.
- Authority limits.

## PC-04: Data Service

Provides controlled data access and data ownership enforcement.

## PC-05: API Gateway

Provides the API entry point.

In Version 1, this can be implemented through Django routing and shared API middleware rather than a separate gateway server.

## PC-06: Configuration Service

Manages:

- Business configuration.
- Currency.
- Localisation.
- Application preferences.
- Module configuration.

## PC-07: Service Discovery

In Version 1, internal Django configuration and registered service interfaces are sufficient.

A distributed service registry is not required.

## PC-08: Synchronisation Service

Provides foundations for future controlled synchronisation.

Full multi-branch synchronisation is deferred.

## PC-09: Trust Service

Manages:

- Audit records.
- Actor identity.
- Important action history.
- Approval history.

## PC-10: Deployment Service

Manages:

- Installation configuration.
- Version information.
- Health checks.
- Update readiness.

---

# 11. BUSINESS DOMAIN ARCHITECTURE

Business capabilities are separated into domains.

## 11.1 Customer Domain

Owns:

- Customer records.
- Customer contacts.
- Customer account information.
- Customer history.

## 11.2 Product and Service Domain

Owns:

- Products.
- Services.
- Categories.
- SKUs.
- Pricing definitions.

## 11.3 Inventory Domain

Owns:

- Stock locations.
- Stock movements.
- Stock balances.
- Adjustments.
- Stocktakes.

## 11.4 Sales Domain

Owns:

- Sales.
- Sale items.
- Payments.
- Receipts.
- Refunds.

## 11.5 Order Domain

Owns:

- Orders.
- Order items.
- Order status.
- Fulfilment records.

## 11.6 Printing Domain

Owns:

- Printing jobs.
- Job specifications.
- Production status.
- Job quotations.
- Quality checks.
- Collection records.

## 11.7 Procurement Domain

Owns:

- Suppliers.
- Purchase requests.
- Purchase orders.
- Goods receipts.

## 11.8 Finance Domain

Owns:

- Chart of accounts.
- Journal entries.
- Journal lines.
- Financial periods.
- Financial reports.
- Receivables.
- Payables.

## 11.9 Administration Domain

Owns:

- Tasks.
- Checklists.
- Notices.
- Responsibilities.
- Operational schedules.

## 11.10 Reporting Domain

Provides read-oriented reporting and analytical views.

It must not independently alter authoritative business records.

---

# 12. COMPONENT ARCHITECTURE

## 12.1 Component Definition

A Doku Component is a modular capability that integrates with the Doku environment through approved interfaces.

## 12.2 Version 1 Components

Initial internal components may include:

- Customer Management.
- Product Catalogue.
- Inventory.
- POS.
- Order Management.
- Printing.
- Finance.
- Reporting.

## 12.3 Component Manifest

Each component should eventually declare:

- Component ID.
- Name.
- Version.
- Description.
- Dependencies.
- Permissions.
- API requirements.
- Configuration.
- UI entry points.
- Lifecycle information.

## 12.4 Component Communication

Components must use documented services and APIs.

They must not access unrelated module tables directly.

## 12.5 Execution Model

Version 1 internal components may use the trusted application environment.

Third-party executable components require isolation, permission enforcement and package verification before activation.

## 12.6 Future Runtime

The architecture preserves the possibility of:

- Isolated processes.
- Sandboxed components.
- External services.
- Distributed execution.

These are future capabilities.

---

# 13. API ARCHITECTURE

## 13.1 API Technology

Django REST Framework.

## 13.2 API Versioning

Initial namespace:

/api/v1/

## 13.3 API Groups

/api/v1/auth/
/api/v1/organisation/
/api/v1/users/
/api/v1/roles/
/api/v1/customers/
/api/v1/products/
/api/v1/suppliers/
/api/v1/inventory/
/api/v1/sales/
/api/v1/orders/
/api/v1/printing/
/api/v1/procurement/
/api/v1/finance/
/api/v1/reports/
/api/v1/documents/
/api/v1/assistant/
/api/v1/system/

## 13.4 API Requirements

Every API operation must define:

- Method.
- URL.
- Authentication.
- Required permissions.
- Input schema.
- Output schema.
- Validation.
- Error behaviour.
- Transaction behaviour.

## 13.5 API Error Format

Use a consistent error structure.

Example:

{
  "error": {
    "code": "INSUFFICIENT_PERMISSION",
    "message": "You do not have permission to perform this action.",
    "details": {}
  }
}

The actual API schema should be documented using OpenAPI.

## 13.6 Idempotency

Operations that may be retried must avoid unintended duplication.

Examples:

- Payment submission.
- Order creation.
- Stock receiving.
- Background task execution.

Use idempotency keys or equivalent business uniqueness controls where appropriate.

---

# 14. DATABASE ARCHITECTURE

## 14.1 Database Technology

Initial prototype:

SQLite.

Multi-user deployment:

PostgreSQL.

## 14.2 Database Ownership

Each domain owns its records and business rules.

Shared database infrastructure does not mean unrestricted cross-module access.

## 14.3 Data Relationships

Examples:

Business
  |
  +-- Users
  |
  +-- Customers
  |
  +-- Products
  |
  +-- Suppliers
  |
  +-- Orders
  |
  +-- Sales
  |
  +-- Printing Jobs
  |
  +-- Financial Records

## 14.4 Data Integrity

Use:

- Primary keys.
- Foreign keys.
- Unique constraints.
- Check constraints.
- Indexes.
- Database transactions.

## 14.5 Financial Integrity

Posted financial entries must be immutable through ordinary editing operations.

Corrections require controlled reversals or adjustment entries.

## 14.6 Database Migration

Every schema modification must use version-controlled migrations.

Migration testing must include realistic existing data.

## 14.7 File Data

Documents, PDFs and images should be stored in controlled file storage.

The database stores metadata and references.

---

# 15. DATA MODEL OVERVIEW

The following is the conceptual data model.

## 15.1 Identity

User
Role
Permission
UserRole
RolePermission
Session
Device

## 15.2 Organisation

Business
LegalEntity
Branch
Department
Team

## 15.3 Customer

Customer
CustomerContact
CustomerAccount
CustomerActivity

## 15.4 Product

Product
Service
ProductCategory
Price
Barcode

## 15.5 Inventory

StockLocation
StockBalance
StockMovement
StockAdjustment
Stocktake

## 15.6 Sales

Sale
SaleItem
Payment
Receipt
Refund

## 15.7 Orders

Order
OrderItem
OrderStatusHistory
Fulfilment

## 15.8 Printing

PrintingJob
PrintingSpecification
PrintingQuotation
ProductionRecord
QualityCheck
CollectionRecord

## 15.9 Procurement

Supplier
PurchaseRequest
PurchaseOrder
PurchaseOrderItem
GoodsReceipt

## 15.10 Finance

Account
Journal
JournalLine
FinancialPeriod
Expense
Receivable
Payable

## 15.11 System

AuditEvent
Notification
BackgroundTask
ApplicationConfiguration
FileReference
IntegrationConfiguration

This is a conceptual inventory, not a final physical database schema.

Detailed field definitions and relationships belong in the separate Database Design Specification.

---

# 16. BUSINESS WORKFLOW ARCHITECTURE

Business operations must be implemented as controlled workflows.

## 16.1 Sales Workflow

Create Sale
    |
Select Products
    |
Calculate Total
    |
Validate Permissions
    |
Record Payment
    |
Update Inventory
    |
Create Financial Posting
    |
Generate Receipt
    |
Complete Sale

## 16.2 Printing Workflow

Register Customer
    |
Create Printing Job
    |
Record Specifications
    |
Prepare Quotation
    |
Customer Approval
    |
Production
    |
Quality Check
    |
Ready for Collection
    |
Collection
    |
Payment
    |
Completion

## 16.3 Procurement Workflow

Create Purchase Request
    |
Approval
    |
Create Purchase Order
    |
Receive Goods
    |
Verify Quantity
    |
Update Inventory
    |
Record Supplier Invoice
    |
Record Payable

## 16.4 Workflow Rules

Every workflow must define:

- Valid states.
- Permitted transitions.
- Responsible actors.
- Required permissions.
- Approval conditions.
- Failure handling.
- Audit events.

A user interface must not be able to bypass backend workflow rules.

---

# 17. EVENT AND BACKGROUND PROCESSING ARCHITECTURE

## 17.1 Purpose

Some operations must occur outside the normal API request cycle.

Examples:

- PDF generation.
- Report generation.
- OCR.
- AI requests.
- Backup.
- Notifications.
- Synchronisation.

## 17.2 Initial Architecture

Use persistent database-backed task records and a controlled worker process.

A task should contain:

- Task ID.
- Task type.
- Status.
- Input reference.
- Created time.
- Started time.
- Completion time.
- Retry count.
- Error information.

## 17.3 Task States

- Pending.
- Queued.
- Running.
- Awaiting Approval.
- Completed.
- Failed.
- Cancelled.

## 17.4 Event Architecture

Important domain operations should produce structured events.

Examples:

sale.completed
inventory.stock_received
inventory.stock_adjusted
order.created
order.completed
printing.job_approved
printing.job_completed
payment.recorded
customer.created

## 17.5 Transactional Events

Where a database change must reliably produce an event, use a transactional outbox pattern.

The business change and outbox record are committed in the same database transaction.

A worker subsequently publishes or processes the event.

## 17.6 Future Expansion

A message broker can be introduced when workload or distributed execution justifies it.

It is not a prerequisite for Version 1.

---

# 18. LOCAL-FIRST ARCHITECTURE

## 18.1 Principle

Core business operations must not depend on internet connectivity.

## 18.2 Local Services

The local installation contains:

- Backend.
- Database.
- File storage.
- Background processing.
- Hardware integration.

## 18.3 Offline Capabilities

The initial single-computer installation should continue operating without internet access.

External AI, online services and remote integrations may become unavailable.

## 18.4 Offline Indicators

The application must communicate:

- Local system availability.
- Internet availability.
- AI provider availability.
- Synchronisation status where applicable.

## 18.5 Offline Data Safety

Local transactions must be committed to durable local storage.

A network outage must not cause a successfully committed local sale to disappear.

---

# 19. SYNCHRONISATION ARCHITECTURE

Full distributed synchronisation is deferred.

However, future synchronisation must be designed deliberately.

## 19.1 Future Synchronisation Requirements

- Installation identity.
- Device identity.
- Change tracking.
- Versioned records.
- Event tracking.
- Retry.
- Conflict detection.
- Conflict resolution.
- Data ownership.
- Synchronisation audit.

## 19.2 Conflict Handling

Do not assume all records can be resolved using last-write-wins.

Examples:

- Stock movements require transaction-aware handling.
- Financial postings require immutable records.
- Customer contact details may support field-level conflict handling.
- Workspace preferences may allow last-write-wins.

## 19.3 Future Synchronisation Flow

Local Transaction
    |
Local Database
    |
Change Record
    |
Synchronisation Queue
    |
Authenticated Connection
    |
Remote Validation
    |
Conflict Detection
    |
Controlled Resolution
    |
Acknowledgement

---

# 20. DOKU INTELLIGENCE ARCHITECTURE

## 20.1 Version 1 Objective

Introduce AI assistance without making essential business operations dependent on it.

## 20.2 Architecture

Doku Assistant
      |
Assistant API
      |
Request Interpreter
      |
Context Manager
      |
Permission Checker
      |
Model Provider Adapter
      |
Response Validator
      |
Assistant Response

## 20.3 Provider Abstraction

Create a common interface for supported AI providers.

Business modules must not directly depend on provider-specific SDKs.

## 20.4 AI Context

The assistant receives only the information necessary for its task.

Sensitive business records require applicable access checks.

## 20.5 Tool Execution

AI may propose an action.

The trusted backend validates the action and its authority before execution.

## 20.6 Financial Restrictions

AI must not become the source of truth for financial calculations.

Financial calculations must use deterministic business services.

## 20.7 Prime Boundary

Doku Prime must not receive unrestricted private customer business data.

Approved technical telemetry and explicitly authorised intelligence requests must pass through controlled privacy boundaries.

---

# 21. FILE AND DOCUMENT ARCHITECTURE

## 21.1 File Categories

- Business documents.
- Customer attachments.
- Printing files.
- PDFs.
- Images.
- Creative assets.
- Scanned documents.
- Backups.

## 21.2 File Metadata

Each managed file should have:

- File ID.
- Original filename.
- Stored filename.
- File type.
- Size.
- Checksum.
- Owner.
- Associated business record.
- Storage location.
- Created time.
- Access permissions.

## 21.3 File Safety

- Validate file types.
- Restrict unsafe file operations.
- Avoid executing uploaded files.
- Control access.
- Record important file operations.
- Protect backups.

## 21.4 Document Generation

Document generation should use reusable templates.

Initial outputs:

- Receipts.
- Quotations.
- Business letters.
- Basic reports.
- PDF documents.

---

# 22. PRINTING AND SCANNER INTEGRATION

## 22.1 Printer Integration

Printing integration must be isolated behind a printer service interface.

The business modules should request a print operation rather than directly controlling operating-system printer drivers.

## 22.2 Printing Workflow

Business Record
    |
Document Generator
    |
Print Job
    |
Printer Adapter
    |
Operating System Print Service
    |
Physical Printer

## 22.3 Printer Abstraction

The printer service should expose:

- Available printers.
- Printer status where supported.
- Document submission.
- Print settings.
- Job status where available.
- Error reporting.

Actual capabilities depend on operating-system and printer-driver support.

## 22.4 Scanner Integration

Scanner support should use an adapter architecture.

The integration layer may use operating-system scanning interfaces or compatible device libraries.

## 22.5 OCR

OCR should be a separate processing capability.

Scanned File
    |
Image Processing
    |
OCR
    |
Text Extraction
    |
Document Classification
    |
Suggested Filename
    |
User Review
    |
Approved Storage

AI classification must not silently move or rename important files.

---

# 23. SECURITY ARCHITECTURE

## 23.1 Identity

Users and system actors must have distinct identities.

## 23.2 Authentication

Use established authentication and password-hashing mechanisms.

## 23.3 Authorisation

Apply backend permission checks to protected operations.

## 23.4 Data Ownership

Business data must be associated with the correct business installation and organisation.

## 23.5 Sensitive Actions

Require suitable authority for:

- Refunds.
- Stock adjustments.
- Financial corrections.
- User permission changes.
- Data exports.
- Destructive operations.

## 23.6 Secrets

Credentials and API keys must not be hardcoded into source code.

## 23.7 External Integrations

External connections must use controlled configuration and secure communication.

## 23.8 Third-Party Components

Untrusted components must not receive unrestricted database or operating-system access.

---

# 24. AUDIT AND TRUST ARCHITECTURE

## 24.1 Audit Events

Important actions must produce audit records.

## 24.2 Audit Fields

- Event ID.
- Actor.
- Action.
- Entity type.
- Entity reference.
- Timestamp.
- Result.
- Relevant context.

## 24.3 Audit Integrity

Audit records must be protected against ordinary user modification.

Sensitive operations should have traceable actor and approval information.

## 24.4 Financial Audit

Financial records must preserve the history of postings and corrections.

## 24.5 Privacy

Audit logging must remain proportionate.

Doku must not become a covert employee surveillance system.

---

# 25. CONFIGURATION ARCHITECTURE

## 25.1 Configuration Categories

- System configuration.
- Business configuration.
- User configuration.
- Module configuration.
- Integration configuration.
- Deployment configuration.

## 25.2 Configuration Ownership

Each configuration item must have an identified owner and authority requirement.

## 25.3 Configuration Storage

Sensitive secrets must be stored separately from ordinary business preferences.

## 25.4 Business Profiles

The Stationery and Printing profile should activate the initial module configuration.

Business profiles should remain configurable rather than permanently restricting the application.

---

# 26. ERROR HANDLING AND RECOVERY

## 26.1 Error Categories

- Validation error.
- Authentication error.
- Permission error.
- Business rule error.
- Database error.
- Integration error.
- Background task error.
- System error.

## 26.2 Error Handling

Errors must be:

- Classified.
- Logged appropriately.
- Communicated clearly.
- Recoverable where possible.

## 26.3 Recovery

Examples:

Printer failure:
Keep the business record and allow the print operation to be retried.

AI failure:
Preserve the original user request and explain that AI is unavailable.

Database failure:
Stop unsafe operations and protect committed records.

Application crash:
Recover from durable data and provide a safe restart path.

## 26.4 No Silent Failure

Important operations must not appear successful when they have failed.

---

# 27. LOGGING AND MONITORING

## 27.1 Application Logs

Record:

- Application startup.
- Application shutdown.
- Backend errors.
- Integration errors.
- Background task failures.
- Database problems.

## 27.2 Audit Versus Diagnostic Logs

Audit records and technical logs serve different purposes.

Audit records document business and authority actions.

Diagnostic logs support technical troubleshooting.

## 27.3 Sensitive Information

Logs must not unnecessarily expose:

- Passwords.
- API secrets.
- Payment credentials.
- Private customer information.

## 27.4 Health Checks

Initial health checks should cover:

- Backend availability.
- Database availability.
- File storage availability.
- Background worker status.
- Application version.

---

# 28. DEPLOYMENT ARCHITECTURE

## 28.1 Initial Deployment

One computer with a local backend and database.

## 28.2 Multi-User Deployment

A local server with PostgreSQL and multiple clients.

## 28.3 Future Cloud Deployment

Separate application, database, file storage and intelligence infrastructure where justified.

## 28.4 Installation Requirements

- Dependency installation.
- Database initialisation.
- Configuration.
- Owner account creation.
- Storage setup.
- Health verification.

## 28.5 Update Requirements

- Version verification.
- Backup.
- Database migration.
- Application update.
- Health check.
- Recovery procedure.

---

# 29. APPLICATION LIFECYCLE

## 29.1 Startup

1. Load configuration.
2. Verify installation.
3. Start or verify backend.
4. Verify database.
5. Verify required storage.
6. Initialise desktop interface.
7. Present login.

## 29.2 Normal Operation

1. User authenticates.
2. User selects business context.
3. Application loads permitted workspaces.
4. User interacts with business modules.
5. Backend validates and processes requests.
6. Records and audit events are persisted.

## 29.3 Shutdown

1. Stop accepting new UI operations.
2. Complete or safely suspend supported background work.
3. Persist presentation state.
4. Close application connections.
5. Stop managed local processes where appropriate.

## 29.4 Crash Recovery

The application must distinguish completed, incomplete and retryable operations.

It must not blindly replay financial transactions.

---

# 30. SCALABILITY AND EXTENSIBILITY

## 30.1 Initial Scale

Single business.
Single computer.
Local database.
Local files.

## 30.2 Next Scale

Single business.
Multiple computers.
Local server.
PostgreSQL.
Shared files.

## 30.3 Future Scale

Multiple branches.
Cloud and hybrid deployment.
Distributed workers.
Specialised AI infrastructure.
Component ecosystem.

## 30.4 Scalability Principle

Do not prematurely distribute every service.

Keep logical boundaries clear so services can be separated when there is a measurable reason.

---

# 31. TECHNOLOGY DECISIONS

| Area | Selected Direction | Status |
|---|---|---|
| Language | Python | Selected |
| V1 client | Local browser (Django templates + HTMX + Tailwind CSS) | Selected (ADR-052) |
| Desktop/mobile port | Kivy/KivyMD | Later port target (paused) |
| Backend | Django | Selected |
| API | Django REST Framework | Selected |
| Architecture | Modular monolith | Selected |
| Database prototype | SQLite | Conditional |
| Multi-user database | PostgreSQL | Recommended |
| API documentation | OpenAPI | Recommended |
| Background work | Persistent database-backed tasks initially | Recommended |
| Message broker | Later, when justified | Deferred |
| AI integration | Provider abstraction | Selected |
| Component runtime | Trusted internal foundations first | Selected |
| Third-party sandbox | Future isolated execution | Deferred |
| Cloud deployment | Future | Deferred |

## 31.1 Decision Qualification

These decisions establish the architectural direction.

Specific library versions, hardware requirements and operating-system compatibility must be validated during engineering.

---

# 32. ARCHITECTURAL CONSTRAINTS

The following constraints are mandatory.

1. Desktop UI must not own authoritative business rules.
2. Modules must not bypass service boundaries.
3. AI must not bypass authority.
4. Financial records must remain traceable.
5. Core operations must not require internet connectivity.
6. Private business data must not be freely transferred to Doku Prime.
7. Third-party components must not receive unrestricted access.
8. Database migrations must be controlled.
9. Important operations must be auditable.
10. Backups must be restorable.
11. External integrations must be replaceable.
12. Future architecture must not compromise Version 1 stability.

---

# 33. TECHNICAL RISK REGISTER

| ID | Risk | Engineering Response |
|---|---|---|
| ARC-R01 | KivyMD limitations | Prototype key interface patterns |
| ARC-R02 | Desktop/backend coordination | Define API contracts |
| ARC-R03 | Database migration problems | Test migrations early |
| ARC-R04 | SQLite concurrency | Use PostgreSQL for multi-user deployments |
| ARC-R05 | Financial inconsistency | Use transactional domain services |
| ARC-R06 | Hardware incompatibility | Isolate integrations and test real devices |
| ARC-R07 | Background task loss | Use persistent task records |
| ARC-R08 | Offline conflict | Define domain-specific sync rules |
| ARC-R09 | AI data exposure | Enforce privacy gateway policies |
| ARC-R10 | Component security | Use isolation and least privilege |
| ARC-R11 | Data loss | Test backup and recovery |
| ARC-R12 | Excessive architecture | Maintain Version 1 boundaries |

---

# 34. ARCHITECTURE VALIDATION

The architecture must be validated through working prototypes.

## 34.1 Desktop and Backend Prototype

Demonstrate:

- KivyMD startup.
- Django backend startup.
- Local API communication.
- Login.
- Error handling.

## 34.2 Database Prototype

Demonstrate:

- Database initialisation.
- Data persistence.
- Relationships.
- Migrations.
- Backup and restore.

## 34.3 Business Workflow Prototype

Demonstrate:

- Customer creation.
- Printing job registration.
- Quotation.
- Approval.
- Production.
- Completion.
- Payment.
- Receipt.

## 34.4 Hardware Prototype

Demonstrate:

- Printer discovery where supported.
- PDF printing.
- Print error handling.
- Scanner compatibility where feasible.

## 34.5 Offline Prototype

Demonstrate that essential local operations continue without internet connectivity.

## 34.6 Security Prototype

Demonstrate that users cannot perform unauthorised backend operations.

---

# 35. FUTURE ARCHITECTURE EVOLUTION

The Version 1 architecture provides foundations for future systems.

## Doku Platform Core Architecture

Expansion of foundational services.

## Doku Platform Integration Architecture

More advanced events, workflows and distributed integration.

## Doku Component Framework

Developer SDK, package management and isolated runtime.

## DokuAI Intelligence Platform

Shared specialised AI capabilities and model management.

## Doku Autonomous Intelligence System

Controlled business agents and autonomous workflows.

## Doku Prime

Central ecosystem coordination and approved intelligence infrastructure.

## Doku Workspace Environment

Advanced detachable, movable and multi-monitor components.

## Enterprise Architecture

Multi-branch and large-organisation management.

These systems must evolve through controlled architectural milestones.

---

# 36. CONCLUSION

Doku Version 1 will be built as a modular, API-first, local-first application.

Its V1 interface is a local browser client served by Django. KivyMD is the later desktop and mobile port target.

Its backend will use Django and Django REST Framework.

Its business logic will be authoritative within backend services.

Its data will be protected through defined ownership and access boundaries.

Its essential operations will function without internet connectivity.

Its intelligence capabilities will operate under permission and privacy controls.

Its architecture will provide a foundation for the broader Doku ecosystem without requiring the entire ecosystem to be implemented in the first release.

The primary engineering objective is to deliver a reliable business operating environment that can grow into the wider Doku vision.

**Doku must be engineered for its future, but proven through its first real business workflows.**

---

END OF DOCUMENT

DOKUAI
DOKU V1 TECHNICAL ARCHITECTURE AND SYSTEM DESIGN
