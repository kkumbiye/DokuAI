
# DOKU V1
# PRODUCT REQUIREMENTS AND ACCEPTANCE SPECIFICATION

Version: 1.0
Status: Baseline Specification
Company: DokuAI
Product: Doku
Release: V1.0
Initial Deployment: Single-computer, single-branch pilot
Initial Business Profile: Stationery and Printing

---

# TABLE OF CONTENTS

1. Introduction
2. Purpose and Scope
3. Relationship to Other Specifications
4. Product Requirement Classification
5. Product Actors and User Roles
6. Global Product Requirements
7. Business Setup and Configuration Requirements
8. Identity and Access Management Requirements
9. Product and Service Catalogue Requirements
10. Inventory Management Requirements
11. Customer Management Requirements
12. Point of Sale Requirements
13. Financial Management Requirements
14. Order and Printing Job Management Requirements
15. Supplier and Procurement Requirements
16. Reporting and Dashboard Requirements
17. Creative Studio Requirements
18. AI Assistant and Document Intelligence Requirements
19. File Management Requirements
20. Backup and Recovery Requirements
21. Audit and Activity Requirements
22. Notification Requirements
23. Local System Operations Requirements
24. Business Rules and Validation
25. Workflow State Machines
26. Data and API Requirements
27. Non-Functional Requirements
28. Offline Operation and Synchronisation
29. Error and Exception Handling
30. User Acceptance Test Scenarios
31. Requirements Traceability
32. Out-of-Scope Features
33. Release Acceptance Criteria
34. Final Product Definition

---

# 1. INTRODUCTION

## 1.1 Background

Doku is a universal intelligent business operating environment developed by DokuAI.

Doku V1 is the first practical implementation of the Doku platform.

The first release will establish a reliable foundation for managing the everyday operations of a small business, beginning with a stationery and printing business.

The product must be useful in a real business environment rather than functioning merely as a demonstration application.

## 1.2 Product Objective

Doku V1 must enable a business to:

- Register and manage products and services.
- Record purchases and stock movements.
- Process customer sales.
- Record payments and receipts.
- Manage customer information and outstanding balances.
- Record business expenses.
- Monitor cash and basic financial performance.
- Manage printing and service orders.
- Manage suppliers and procurement.
- Produce operational reports.
- Maintain business records.
- Back up and restore business information.
- Use selected AI-assisted capabilities under user control.

## 1.3 Primary Product Principle

Doku V1 must prioritise operational reliability and data integrity over the number of features.

A smaller set of dependable capabilities is preferable to a large collection of incomplete features.

---

# 2. PURPOSE AND SCOPE

## 2.1 Purpose

This specification establishes the functional and acceptance requirements for Doku V1.

It defines:

- What the product must do.
- Who may use each function.
- What information is required.
- What rules must be enforced.
- How operations progress.
- What happens when operations fail.
- How completed functionality is tested.

## 2.2 V1 Deployment Scope

The initial target is:

- One business.
- One physical location.
- One primary computer.
- One local application installation.
- One local database.
- A single-user prototype initially.
- Multi-user LAN support as a subsequent pilot expansion.

The architecture must preserve the ability to expand into multi-user, multi-branch and cloud-connected deployments.

## 2.3 Supported Business Profile

Initial profile:

Stationery and Printing Business.

The system should support:

- Retail stationery products.
- Printing services.
- Photocopying services.
- Document preparation.
- Scanning services.
- Other configurable business products and services.

The initial profile is a configuration preset, not a permanent restriction on future business types.

---

# 3. RELATIONSHIP TO OTHER SPECIFICATIONS

This document works alongside:

1. DOKUAI_MASTER_PLAN.md
2. DOKU_V1_DATABASE_DESIGN_SPECIFICATION.md
3. DOKU_V1_API_SPECIFICATION.md
4. DOKU_V1_DESKTOP_APPLICATION_ARCHITECTURE.md
5. DOKU_V1_PROJECT_STRUCTURE_AND_CODEBASE_ARCHITECTURE.md
6. DOKU_V1_SECURITY_IMPLEMENTATION_SPECIFICATION.md
7. DOKU_V1_TESTING_AND_QUALITY_ASSURANCE_PLAN.md
8. DOKU_V1_DEPLOYMENT_INSTALLATION_AND_RELEASE_SPECIFICATION.md
9. DOKU_V1_DEVELOPMENT_ROADMAP_AND_IMPLEMENTATION_PLAN.md
10. DOKU_V1_UI_COMPONENT_LIBRARY_AND_DESIGN_SYSTEM_SPECIFICATION.md

Where an implementation detail is not fully defined here, the corresponding technical specification governs that detail.

Where requirements conflict, security, financial integrity and data ownership take priority over convenience.

---

# 4. PRODUCT REQUIREMENT CLASSIFICATION

Every requirement receives a priority classification.

## 4.1 Priority Definitions

### MUST

Required for the V1 release.

A release cannot be accepted if a critical MUST requirement is missing.

### SHOULD

Important functionality that should be delivered where practical.

A SHOULD requirement may be deferred only through an explicit documented decision.

### COULD

Useful enhancement that may be implemented if time and resources permit.

### DEFERRED

Recognised product functionality deliberately excluded from V1.

## 4.2 Requirement Identifier Convention

Requirements use unique identifiers.

Examples:

- BUS-001: Business setup.
- IAM-001: Identity and access.
- INV-001: Inventory.
- POS-001: Point of Sale.
- FIN-001: Finance.
- PRN-001: Printing.
- AI-001: Artificial intelligence.

Requirement identifiers must remain stable when documents are updated.

---

# 5. PRODUCT ACTORS AND USER ROLES

## 5.1 Business Owner

The business owner is responsible for the business.

Responsibilities may include:

- Business configuration.
- Financial oversight.
- User management.
- Approval of sensitive transactions.
- Business reporting.
- Backup and recovery oversight.
- Business decisions.

The owner has the highest business-level authority, subject to system security controls.

## 5.2 Business Administrator

Responsible for daily system administration.

Responsibilities may include:

- User account administration.
- Product and service setup.
- Supplier records.
- Business settings.
- Operational reports.
- Routine administration.

Administrator permissions must be configurable.

## 5.3 Cashier

Responsible for sales transactions.

Responsibilities may include:

- Product lookup.
- Sales creation.
- Payment recording.
- Receipt generation.
- Customer selection.
- Cash session operations where authorised.

Cashiers must not automatically receive unrestricted financial or administrative permissions.

## 5.4 Stock Controller

Responsible for inventory operations.

Responsibilities may include:

- Stock receiving.
- Stock movement records.
- Stock adjustments.
- Stocktaking.
- Reorder monitoring.
- Inventory reports.

## 5.5 Printing Operator

Responsible for printing and service production.

Responsibilities may include:

- Viewing assigned jobs.
- Updating production status.
- Recording completed work.
- Recording production information.
- Preparing jobs for collection.

Financial approval and administrative permissions are separate.

## 5.6 Role Configuration

IAM-001

The system MUST allow authorised administrators to assign predefined roles.

IAM-002

The system SHOULD allow authorised administrators to configure permissions for custom roles.

IAM-003

A user MAY hold multiple roles.

IAM-004

Role assignment MUST NOT automatically bypass approval limits.

IAM-005

The system MUST distinguish between viewing information, editing information, executing transactions and approving transactions.

---

# 6. GLOBAL PRODUCT REQUIREMENTS

## 6.1 Business Context

GLB-001 — MUST

The application MUST operate within an explicitly selected business context.

GLB-002 — MUST

Business records MUST be associated with the correct business.

GLB-003 — MUST

The backend MUST validate business context rather than trusting client-provided identifiers.

## 6.2 Navigation

GLB-004 — MUST

Users MUST be able to navigate between enabled business modules.

GLB-005 — MUST

The application MUST hide or disable navigation options that the user is not authorised to access.

GLB-006 — SHOULD

Users SHOULD be able to search for accessible records through a common search interface.

## 6.3 User Preferences

GLB-007 — SHOULD

Users SHOULD be able to configure:

- Theme.
- Display preferences.
- Date format.
- Workspace preferences.
- Notification preferences.

GLB-008 — MUST

Personal presentation preferences MUST NOT change business permissions.

## 6.4 Application Availability

GLB-009 — MUST

The desktop application MUST operate against its local backend without requiring an internet connection for core local business operations.

GLB-010 — MUST

The application MUST communicate when an operation cannot be completed because a required local service is unavailable.

## 6.5 Data Integrity

GLB-011 — MUST

Completed financial transactions MUST be preserved according to the financial record rules.

GLB-012 — MUST

Inventory changes MUST produce corresponding stock movement records.

GLB-013 — MUST

Critical operations MUST be auditable.

---

# 7. BUSINESS SETUP AND CONFIGURATION REQUIREMENTS

## 7.1 Initial Business Registration

BUS-001 — MUST

The application MUST provide an initial business setup process.

Required information:

- Business name.
- Business type.
- Business address where applicable.
- Contact information.
- Country.
- Default currency.
- Time zone.
- Business profile.

BUS-002 — MUST

The application MUST allow the user to select the Stationery and Printing business profile.

BUS-003 — MUST

The system MUST initialise the appropriate V1 modules and configuration based on the selected profile.

BUS-004 — SHOULD

The user SHOULD be able to modify enabled modules after initial setup, subject to system compatibility.

## 7.2 Business Settings

BUS-005 — MUST

Authorised users MUST be able to update permitted business information.

BUS-006 — MUST

Changes to important business configuration MUST be recorded in the audit log.

BUS-007 — MUST

The application MUST provide configurable receipt information, including business name and contact details.

BUS-008 — SHOULD

The system SHOULD support configurable receipt numbering.

## 7.3 Initial Setup Completion

BUS-009 — MUST

The application MUST identify incomplete essential setup tasks.

Examples:

- Business details missing.
- No products configured.
- No payment method configured.
- No opening stock recorded.
- No receipt settings configured.

---

# 8. IDENTITY AND ACCESS MANAGEMENT REQUIREMENTS

## 8.1 Authentication

IAM-006 — MUST

Users MUST authenticate before accessing protected business functionality.

IAM-007 — MUST

Passwords MUST be securely hashed using an appropriate password-hashing algorithm.

IAM-008 — MUST

The system MUST provide a controlled logout process.

IAM-009 — MUST

The system MUST protect authenticated sessions against unauthorised reuse.

## 8.2 User Management

IAM-010 — MUST

Authorised users MUST be able to create user accounts.

IAM-011 — MUST

Authorised users MUST be able to deactivate user accounts.

IAM-012 — MUST

The system MUST preserve historical records created by deactivated users.

IAM-013 — MUST

The system MUST record the identity associated with important transactions.

## 8.3 Permissions

IAM-014 — MUST

The backend MUST validate permissions for protected operations.

IAM-015 — MUST

Unauthorised users MUST NOT be able to perform restricted actions by directly calling API endpoints.

IAM-016 — MUST

Financial adjustments, refunds and sensitive stock changes MUST support configurable authority restrictions.

IAM-017 — SHOULD

The system SHOULD support approval limits for authorised roles.

## 8.4 Initial Permission Categories

- View.
- Create.
- Edit.
- Archive.
- Execute.
- Approve.
- Export.
- Configure.
- Administer.

Permissions must be assigned according to the user's responsibilities.

---

# 9. PRODUCT AND SERVICE CATALOGUE REQUIREMENTS

## 9.1 Product Management

PRD-001 — MUST

Authorised users MUST be able to create products.

Required product fields:

- Product name.
- Product code or SKU.
- Category.
- Selling price.
- Cost price where available.
- Unit of measurement.
- Active status.

PRD-002 — MUST

The system MUST support product search.

PRD-003 — MUST

The system MUST support product categorisation.

PRD-004 — MUST

The system MUST prevent duplicate product identifiers within the applicable business scope.

PRD-005 — MUST

Products MUST be able to be activated or deactivated without deleting historical transaction references.

PRD-006 — SHOULD

The system SHOULD support barcode values.

PRD-007 — SHOULD

The system SHOULD support product images.

## 9.2 Service Management

PRD-008 — MUST

Authorised users MUST be able to create service records.

Examples:

- Black-and-white printing.
- Colour printing.
- Photocopying.
- Scanning.
- Document typing.
- Document formatting.

PRD-009 — MUST

Services MUST support configurable prices.

PRD-010 — MUST

Services MUST be distinguishable from physical inventory products.

PRD-011 — MUST

Services MUST be selectable during sales and order creation.

## 9.3 Pricing

PRD-012 — MUST

The system MUST store monetary values using decimal-safe representations.

PRD-013 — MUST

The system MUST validate prices before saving.

PRD-014 — SHOULD

The system SHOULD support different selling prices for authorised pricing scenarios.

---

# 10. INVENTORY MANAGEMENT REQUIREMENTS

## 10.1 Stock Records

INV-001 — MUST

The system MUST maintain stock quantities for inventory-tracked products.

INV-002 — MUST

The system MUST support opening stock entry.

INV-003 — MUST

The system MUST support stock receiving.

INV-004 — MUST

The system MUST support stock adjustments with recorded reasons.

INV-005 — MUST

The system MUST support stocktaking.

INV-006 — MUST

The system MUST display current stock quantities.

## 10.2 Stock Movements

INV-007 — MUST

Every stock-changing operation MUST create a stock movement record.

Movement types include:

- Opening stock.
- Purchase receipt.
- Sale.
- Return.
- Adjustment increase.
- Adjustment decrease.
- Damaged stock.
- Correction.

INV-008 — MUST

Stock movement records MUST identify the source transaction where applicable.

INV-009 — MUST

Historical stock movement records MUST NOT be silently overwritten.

INV-010 — MUST

Stock quantity changes and their corresponding transaction records MUST be committed consistently.

## 10.3 Stock Warnings

INV-011 — MUST

The system MUST support configurable reorder levels.

INV-012 — MUST

The system MUST identify products at or below their reorder thresholds.

INV-013 — SHOULD

The system SHOULD provide stock valuation reports.

## 10.4 Negative Stock

INV-014 — MUST

The system MUST implement an explicit negative-stock policy.

Recommended V1 default:

- Prevent sales that would create negative stock.
- Permit authorised exceptions only if the business explicitly enables them.
- Record the reason and authority for any exception.

INV-015 — MUST

Non-stock-tracked services MUST NOT be subjected to physical stock validation.

---

# 11. CUSTOMER MANAGEMENT REQUIREMENTS

## 11.1 Customer Records

CRM-001 — MUST

The system MUST allow authorised users to create customer records.

Possible fields:

- Customer name.
- Phone number.
- Email.
- Address.
- Customer type.
- Notes.

CRM-002 — MUST

The system MUST support customer search.

CRM-003 — MUST

The system MUST link customer records to relevant sales and orders.

CRM-004 — MUST

The system MUST preserve customer transaction history.

## 11.2 Customer Accounts

CRM-005 — MUST

The system MUST support customer account balances.

CRM-006 — MUST

The system MUST record credit sales separately from immediate payment sales.

CRM-007 — MUST

The system MUST record customer payments against outstanding balances.

CRM-008 — MUST

The system MUST display outstanding customer balances.

CRM-009 — MUST

Customer account adjustments MUST be authorised and auditable.

## 11.3 Customer Privacy

CRM-010 — MUST

Customer information MUST only be accessible to authorised users.

CRM-011 — MUST

Customer information MUST NOT be transferred to Doku Prime without an explicitly approved, documented and privacy-compliant purpose.

---

# 12. POINT OF SALE REQUIREMENTS

## 12.1 Sales Interface

POS-001 — MUST

The application MUST provide a POS screen.

POS-002 — MUST

Cashiers MUST be able to search for products.

POS-003 — MUST

Cashiers MUST be able to add products to a sales cart.

POS-004 — MUST

Cashiers MUST be able to change permitted quantities.

POS-005 — MUST

The application MUST calculate line totals and transaction totals using decimal-safe arithmetic.

POS-006 — MUST

The system MUST display the transaction total before payment confirmation.

## 12.2 Payments

POS-007 — MUST

The system MUST support configurable payment methods.

Initial payment methods may include:

- Cash.
- Bank transfer.
- Other manually configured methods.

POS-008 — MUST

The system MUST record the amount received.

POS-009 — MUST

The system MUST calculate change where applicable.

POS-010 — MUST

The system MUST prevent a completed cash sale from being recorded without a valid payment or authorised credit arrangement.

POS-011 — SHOULD

The system SHOULD support split payments.

## 12.3 Receipts

POS-012 — MUST

The system MUST generate a receipt for a completed sale.

POS-013 — MUST

The receipt MUST contain:

- Business identification.
- Receipt number.
- Transaction date and time.
- Purchased items or services.
- Quantities.
- Prices.
- Total.
- Payment information.

POS-014 — MUST

The system SHOULD support receipt printing through an available printer.

POS-015 — SHOULD

The system SHOULD support receipt reprinting with an indication that it is a duplicate copy.

## 12.4 Discounts

POS-016 — MUST

Discounts MUST follow configured permissions.

POS-017 — MUST

The system MUST record the discount amount and the user responsible.

POS-018 — MUST

The system MUST retain the original price information for transaction auditing.

## 12.5 Returns and Refunds

POS-019 — MUST

The system MUST support authorised sales returns.

POS-020 — MUST

The system MUST record the original transaction reference where available.

POS-021 — MUST

Refunds MUST require appropriate authority.

POS-022 — MUST

A completed transaction MUST NOT be silently deleted to reverse a sale.

POS-023 — MUST

Returns and refunds MUST create corresponding financial and inventory records where applicable.

## 12.6 Cash Sessions

POS-024 — SHOULD

The system SHOULD support opening and closing a cash session.

POS-025 — SHOULD

The system SHOULD record:

- Opening cash.
- Cash received.
- Cash refunds.
- Cash withdrawals.
- Expected closing cash.
- Actual closing cash.
- Cash variance.

POS-026 — SHOULD

Cash variances SHOULD be visible to authorised management users.

---

# 13. FINANCIAL MANAGEMENT REQUIREMENTS

## 13.1 Financial Foundation

FIN-001 — MUST

The system MUST maintain reliable financial transaction records.

FIN-002 — MUST

Financial records MUST use decimal-safe monetary values.

FIN-003 — MUST

The system MUST preserve transaction history.

FIN-004 — MUST

The system MUST support appropriate financial transaction reversal procedures.

## 13.2 Cashbook

FIN-005 — MUST

Authorised users MUST be able to record cash received.

FIN-006 — MUST

Authorised users MUST be able to record cash paid out.

FIN-007 — MUST

Cashbook entries MUST include:

- Date.
- Description.
- Amount.
- Transaction type.
- Category where applicable.
- User.
- Reference where available.

FIN-008 — MUST

The system MUST distinguish income, expenditure, transfers and other configured transaction types.

## 13.3 Expenses

FIN-009 — MUST

The system MUST support expense recording.

FIN-010 — MUST

Expense records MUST include an amount, description, date and category.

FIN-011 — MUST

The system MUST support expense evidence attachments where appropriate.

FIN-012 — MUST

Authorised users MUST be able to review expense history.

## 13.4 Receivables

FIN-013 — MUST

The system MUST record customer amounts owed.

FIN-014 — MUST

The system MUST record payments received against customer balances.

FIN-015 — MUST

The system MUST calculate outstanding balances from recorded transactions.

## 13.5 Payables

FIN-016 — SHOULD

The system SHOULD record supplier amounts owed.

FIN-017 — SHOULD

The system SHOULD record supplier payments.

FIN-018 — SHOULD

The system SHOULD display outstanding supplier balances.

## 13.6 Basic Accounting

FIN-019 — MUST

The financial foundation MUST support double-entry accounting.

FIN-020 — MUST

Posted journal entries MUST balance.

FIN-021 — MUST

Posted financial entries MUST NOT be silently edited or deleted.

FIN-022 — MUST

Corrections MUST use documented adjustment or reversal procedures.

FIN-023 — SHOULD

The system SHOULD produce a basic income and expenditure summary.

FIN-024 — SHOULD

The system SHOULD provide a basic balance sheet once the required accounting data and configuration are available.

## 13.7 Financial Integrity

FIN-025 — MUST

Financial reports MUST be derived from recorded transactions.

FIN-026 — MUST

AI MUST NOT independently invent, alter or approve financial figures.

FIN-027 — MUST

Financial calculations MUST be performed by deterministic application services.

FIN-028 — MUST

The system MUST distinguish cash received from revenue recognised.

---

# 14. ORDER AND PRINTING JOB MANAGEMENT REQUIREMENTS

## 14.1 Order Creation

PRN-001 — MUST

The system MUST allow authorised users to create printing and service orders.

PRN-002 — MUST

An order MUST support customer information.

PRN-003 — MUST

An order MUST support one or more requested services.

PRN-004 — MUST

An order MUST support quantities and pricing.

PRN-005 — MUST

An order MUST have a unique identifier.

PRN-006 — MUST

The system MUST support order notes and relevant job instructions.

## 14.2 Quotations

PRN-007 — MUST

The system MUST allow users to prepare a quotation.

PRN-008 — MUST

The quotation MUST display the requested work and estimated charges.

PRN-009 — MUST

The system MUST distinguish quotations from confirmed sales.

PRN-010 — MUST

The system MUST allow an authorised user to convert an accepted quotation into an order.

## 14.3 Production Workflow

PRN-011 — MUST

The system MUST maintain printing job status.

Initial statuses:

- Received.
- Quotation Pending.
- Awaiting Customer Approval.
- Confirmed.
- Queued.
- In Production.
- Quality Check.
- Ready for Collection.
- Completed.
- Cancelled.

PRN-012 — MUST

Authorised printing operators MUST be able to update permitted production statuses.

PRN-013 — MUST

The system MUST record status changes and the responsible user.

PRN-014 — MUST

The system MUST support job instructions and production notes.

PRN-015 — SHOULD

The system SHOULD support an estimated completion date.

## 14.4 Completion and Collection

PRN-016 — MUST

The system MUST record when a job is completed.

PRN-017 — MUST

The system MUST record collection or delivery where applicable.

PRN-018 — MUST

The system MUST identify jobs awaiting collection.

PRN-019 — MUST

The system MUST link completed jobs to their relevant payment or outstanding balance.

## 14.5 Printing Hardware

PRN-020 — MUST

The application MUST support printing through compatible operating-system printer interfaces.

PRN-021 — SHOULD

The application SHOULD support print previews where supported by the chosen document workflow.

PRN-022 — MUST

A failed print operation MUST NOT automatically mark a business order as completed.

PRN-023 — SHOULD

The system SHOULD maintain an operational record of print attempts and relevant failures.

---

# 15. SUPPLIER AND PROCUREMENT REQUIREMENTS

## 15.1 Supplier Records

SUP-001 — MUST

The system MUST support supplier records.

SUP-002 — MUST

Supplier records SHOULD include contact information.

SUP-003 — MUST

The system MUST link procurement transactions to suppliers.

## 15.2 Purchase Requests and Orders

SUP-004 — SHOULD

The system SHOULD support purchase requests.

SUP-005 — MUST

The system MUST support purchase order records.

SUP-006 — MUST

Purchase orders MUST contain supplier and item information.

SUP-007 — MUST

Purchase orders MUST have unique identifiers.

SUP-008 — SHOULD

The system SHOULD support quotation references from suppliers.

## 15.3 Goods Receiving

SUP-009 — MUST

The system MUST support recording received goods.

SUP-010 — MUST

The system MUST allow actual received quantities to differ from ordered quantities.

SUP-011 — MUST

The system MUST record discrepancies.

SUP-012 — MUST

Accepted stock quantities MUST generate inventory movements.

SUP-013 — MUST

The system MUST avoid increasing inventory merely because a purchase order was created.

## 15.4 Supplier Payments

SUP-014 — SHOULD

The system SHOULD record supplier payments.

SUP-015 — SHOULD

The system SHOULD display outstanding supplier balances.

---

# 16. REPORTING AND DASHBOARD REQUIREMENTS

## 16.1 Business Dashboard

REP-001 — MUST

The application MUST provide a basic business dashboard.

REP-002 — MUST

The dashboard MUST display relevant business information.

Possible indicators:

- Today's sales.
- Sales transaction count.
- Stock warnings.
- Outstanding customer balances.
- Printing jobs in progress.
- Jobs awaiting collection.
- Recent expenses.

REP-003 — MUST

Dashboard information MUST be based on recorded business data.

## 16.2 Sales Reports

REP-004 — MUST

The system MUST produce sales reports.

REP-005 — MUST

Users MUST be able to select a reporting period.

REP-006 — SHOULD

The system SHOULD support filtering by payment method and user.

## 16.3 Inventory Reports

REP-007 — MUST

The system MUST produce stock reports.

REP-008 — SHOULD

The system SHOULD support stock movement history.

## 16.4 Financial Reports

REP-009 — MUST

The system MUST produce a cash summary.

REP-010 — SHOULD

The system SHOULD produce an income and expense summary.

REP-011 — SHOULD

The system SHOULD display outstanding customer and supplier balances.

## 16.5 Printing Reports

REP-012 — MUST

The system MUST report printing jobs by status.

REP-013 — SHOULD

The system SHOULD report completed jobs over a selected period.

## 16.6 Export

REP-014 — SHOULD

The system SHOULD support exporting selected reports to PDF or CSV.

REP-015 — MUST

Exports MUST respect user permissions.

---

# 17. CREATIVE STUDIO REQUIREMENTS

## 17.1 Basic Document Creation

CRE-001 — SHOULD

Doku V1 SHOULD provide basic document creation.

Supported examples:

- Letters.
- Reports.
- Notices.
- Applications.
- Simple business documents.

CRE-002 — SHOULD

The application SHOULD provide reusable document templates.

CRE-003 — SHOULD

Users SHOULD be able to edit generated document content.

## 17.2 Document Export

CRE-004 — MUST

The initial release MUST support PDF export for supported document workflows.

CRE-005 — SHOULD

The system SHOULD preserve basic formatting during PDF export.

CRE-006 — MUST

The system MUST identify export failures rather than reporting an unsuccessful export as completed.

## 17.3 Basic Graphic Design

CRE-007 — COULD

Doku V1 COULD provide basic layouts for simple printing materials.

Advanced vector editing and professional photo editing are not required for V1.

---

# 18. AI ASSISTANT AND DOCUMENT INTELLIGENCE REQUIREMENTS

## 18.1 AI Assistant

AI-001 — SHOULD

Doku V1 SHOULD provide an optional AI assistant.

AI-002 — SHOULD

The assistant SHOULD help users understand available Doku functions.

AI-003 — SHOULD

The assistant SHOULD help users prepare business documents and text.

AI-004 — MUST

AI-generated business actions MUST be reviewed and authorised according to the applicable permission rules.

## 18.2 AI Service Availability

AI-005 — MUST

Core POS, inventory, finance and printing order functions MUST remain usable without AI connectivity.

AI-006 — MUST

The application MUST clearly communicate when an AI capability is unavailable.

AI-007 — MUST

AI providers and external services MUST be accessed through controlled integration interfaces.

## 18.3 Privacy

AI-008 — MUST

The application MUST identify when information is being sent to an external AI provider.

AI-009 — MUST

Users MUST be informed about relevant data processing before sensitive information is transmitted.

AI-010 — MUST

Private business information MUST NOT be transmitted to Doku Prime as unrestricted business data.

AI-011 — MUST

AI access MUST follow approved data scopes and permissions.

## 18.4 OCR and Scanning

AI-012 — SHOULD

The system SHOULD support OCR for scanned documents where a compatible engine is available.

AI-013 — SHOULD

The system SHOULD identify possible document categories.

AI-014 — MUST

OCR results MUST be treated as suggestions until reviewed or approved.

AI-015 — MUST

The system MUST preserve the original scanned document where configured.

AI-016 — MUST

The system MUST NOT silently overwrite original documents with AI-generated content.

---

# 19. FILE MANAGEMENT REQUIREMENTS

## 19.1 File Handling

FIL-001 — MUST

The system MUST support selecting files through controlled operating-system file interfaces.

FIL-002 — MUST

The system MUST validate supported file types where relevant.

FIL-003 — MUST

The system MUST protect against unsafe file execution.

FIL-004 — MUST

The system MUST distinguish original files from generated or modified copies.

## 19.2 Business Attachments

FIL-005 — SHOULD

The system SHOULD support attaching documents to:

- Customers.
- Suppliers.
- Orders.
- Expenses.
- Procurement records.

FIL-006 — MUST

File access MUST follow the permissions of the associated business record.

## 19.3 File Organisation

FIL-007 — COULD

Doku V1 COULD provide basic suggestions for organising business files.

FIL-008 — MUST

Any automated file move, rename or deletion operation MUST require appropriate user approval.

---

# 20. BACKUP AND RECOVERY REQUIREMENTS

## 20.1 Backup

BKP-001 — MUST

The application MUST provide a business data backup mechanism.

BKP-002 — MUST

Backups MUST include the database and required business files.

BKP-003 — MUST

The system MUST identify backup completion or failure.

BKP-004 — SHOULD

The system SHOULD support configurable backup schedules.

BKP-005 — MUST

The system MUST protect backup files against unauthorised access.

## 20.2 Restore

BKP-006 — MUST

The application MUST support restoring from a valid backup.

BKP-007 — MUST

The restore process MUST validate backup compatibility and integrity.

BKP-008 — MUST

The system MUST warn users before replacing current business data.

BKP-009 — MUST

The system MUST provide clear recovery instructions when restoration fails.

## 20.3 Backup Testing

BKP-010 — MUST

A backup is not considered reliable merely because a file was created.

The system MUST support a verified restoration test as part of release and maintenance procedures.

---

# 21. AUDIT AND ACTIVITY REQUIREMENTS

## 21.1 Audit Records

AUD-001 — MUST

The system MUST record important business activities.

Examples:

- Login and logout.
- User creation and deactivation.
- Product changes.
- Stock adjustments.
- Sales.
- Refunds.
- Expense entries.
- Financial adjustments.
- Printing job status changes.
- Backup and restore operations.
- Permission changes.

AUD-002 — MUST

Audit records MUST identify the responsible user or system actor.

AUD-003 — MUST

Audit records MUST include timestamps.

AUD-004 — MUST

Audit records MUST be protected against ordinary unauthorised modification.

AUD-005 — MUST

The system MUST distinguish automated system actions from human actions.

## 21.2 Privacy

AUD-006 — MUST

Audit records MUST NOT become a mechanism for covert employee surveillance.

AUD-007 — MUST

Access to audit records MUST be restricted.

AUD-008 — MUST

Audit retention MUST follow documented business and legal requirements.

---

# 22. NOTIFICATION REQUIREMENTS

## 22.1 Operational Notifications

NOT-001 — SHOULD

The system SHOULD notify authorised users about important operational events.

Examples:

- Low stock.
- Printing jobs awaiting collection.
- Failed backup.
- Pending approvals.
- Failed background operations.

NOT-002 — MUST

Notifications MUST identify the event and its relevant time.

NOT-003 — MUST

Notifications MUST respect user permissions.

NOT-004 — SHOULD

Users SHOULD be able to mark notifications as read.

NOT-005 — COULD

The system COULD support notification preferences by category.

---

# 23. LOCAL SYSTEM OPERATIONS REQUIREMENTS

## 23.1 Local Backend

SYS-001 — MUST

The desktop application MUST communicate with its local Django backend through a controlled interface.

SYS-002 — MUST

The local backend MUST NOT be exposed publicly by default.

SYS-003 — MUST

The application MUST identify when its local backend is unavailable.

## 23.2 Printer and Scanner

SYS-004 — MUST

The application MUST support access to compatible printers through operating-system integration.

SYS-005 — SHOULD

The application SHOULD support compatible scanners through an approved integration approach.

SYS-006 — MUST

Hardware failure MUST NOT silently corrupt a business transaction.

## 23.3 Application Updates

SYS-007 — SHOULD

The application SHOULD support a controlled update process.

SYS-008 — MUST

Updates MUST preserve business data.

SYS-009 — MUST

Database migrations MUST be controlled and tested.

SYS-010 — MUST

A failed update MUST have a documented recovery procedure.

---

# 24. BUSINESS RULES AND VALIDATION

## 24.1 General Rules

BR-001

Every business transaction must belong to a valid business context.

BR-002

A transaction must have a unique identifier.

BR-003

Required fields must be validated before saving.

BR-004

Historical transactions must remain traceable.

BR-005

A user must not perform an operation outside their authority.

BR-006

The backend must independently validate important business rules.

## 24.2 Financial Rules

BR-007

All monetary calculations must use decimal-safe arithmetic.

BR-008

A posted journal must balance.

BR-009

A completed sale must have a valid payment or authorised credit arrangement.

BR-010

Refunds must reference an appropriate original transaction where available.

BR-011

Posted financial records must be corrected through adjustment or reversal procedures.

BR-012

Revenue and cash receipts must not be treated as identical concepts.

## 24.3 Inventory Rules

BR-013

Every stock change must have a corresponding stock movement.

BR-014

A purchase order alone must not increase stock.

BR-015

Goods receiving must record actual accepted quantities.

BR-016

A sale must reduce tracked inventory according to the configured policy.

BR-017

A valid return may increase inventory only when the returned goods are accepted back into stock.

BR-018

Damaged or unusable returned goods must not automatically become saleable stock.

## 24.4 Printing Rules

BR-019

A quotation is not automatically a completed sale.

BR-020

A confirmed order must have an identifiable customer or permitted walk-in customer record.

BR-021

A printing job must not be marked completed merely because it entered the print queue.

BR-022

Collection status must be distinguishable from production completion.

BR-023

A cancelled job must retain its historical record.

## 24.5 Customer Account Rules

BR-024

Customer balances must be calculated from recorded transactions.

BR-025

Credit sales must follow configured authority limits.

BR-026

Customer payments must be allocated to appropriate outstanding balances.

## 24.6 Data Deletion Rules

BR-027

Records referenced by completed financial or inventory transactions must not be physically deleted through normal business screens.

BR-028

Deactivation or archival must preserve historical references.

BR-029

Deletion of eligible unreferenced records must require appropriate permission.

---

# 25. WORKFLOW STATE MACHINES

## 25.1 Sales Workflow

Initial states:

1. Draft.
2. Pending Payment.
3. Completed.
4. Partially Refunded.
5. Refunded.
6. Cancelled.

Permitted transitions:

- Draft → Pending Payment.
- Pending Payment → Completed.
- Pending Payment → Cancelled.
- Completed → Partially Refunded.
- Completed → Refunded.
- Partially Refunded → Refunded.

Rules:

- A completed sale must have an accepted payment or authorised credit arrangement.
- A cancelled sale must not silently alter unrelated financial records.
- Refunds must create traceable reversal records.

## 25.2 Inventory Receiving Workflow

Initial states:

1. Expected.
2. Partially Received.
3. Fully Received.
4. Closed.
5. Cancelled.

Permitted transitions:

- Expected → Partially Received.
- Expected → Fully Received.
- Partially Received → Fully Received.
- Fully Received → Closed.
- Expected → Cancelled.
- Partially Received → Closed.

Rules:

- Only accepted quantities increase stock.
- Discrepancies must be recorded.
- Closing a receipt must not erase its history.

## 25.3 Printing Job Workflow

Initial states:

1. Received.
2. Quotation Pending.
3. Awaiting Customer Approval.
4. Confirmed.
5. Queued.
6. In Production.
7. Quality Check.
8. Ready for Collection.
9. Completed.
10. Cancelled.

Permitted transitions:

- Received → Quotation Pending.
- Quotation Pending → Awaiting Customer Approval.
- Quotation Pending → Confirmed, where no quotation approval is required.
- Awaiting Customer Approval → Confirmed.
- Awaiting Customer Approval → Cancelled.
- Confirmed → Queued.
- Queued → In Production.
- In Production → Quality Check.
- Quality Check → In Production, if rework is required.
- Quality Check → Ready for Collection.
- Ready for Collection → Completed.
- Eligible active states → Cancelled, subject to authority and business rules.

Rules:

- Status changes must be recorded.
- Rework must be traceable.
- Completion must not be confused with payment.
- Collection must be recorded separately from production completion where required.

## 25.4 Purchase Order Workflow

Initial states:

1. Draft.
2. Submitted.
3. Approved.
4. Partially Received.
5. Fully Received.
6. Closed.
7. Cancelled.

Rules:

- Approval must follow purchasing authority.
- Receiving is a separate operation.
- A purchase order does not itself create inventory.
- Cancellation must preserve history.

## 25.5 Expense Workflow

Initial states:

1. Draft.
2. Submitted.
3. Approved.
4. Posted.
5. Rejected.
6. Reversed.

Rules:

- Approval and posting are distinct where the business requires them.
- Posted expenses must be reversed through an authorised correction process.

---

# 26. DATA AND API REQUIREMENTS

## 26.1 Data Requirements

DAT-001 — MUST

Every major business record MUST have a unique identifier.

DAT-002 — MUST

Records MUST contain appropriate creation and modification timestamps.

DAT-003 — MUST

Business records MUST be associated with the correct business.

DAT-004 — MUST

Financial amounts MUST use decimal-safe representations.

DAT-005 — MUST

Historical records MUST preserve relevant transaction details.

DAT-006 — MUST

The database MUST enforce appropriate uniqueness and referential integrity constraints.

## 26.2 API Requirements

API-001 — MUST

Desktop screens MUST access authoritative business operations through the application API or approved application service interfaces.

API-002 — MUST

The backend MUST validate all important inputs.

API-003 — MUST

The backend MUST enforce permissions.

API-004 — MUST

The API MUST provide consistent error responses.

API-005 — MUST

Operations that may be retried MUST implement suitable idempotency protection.

API-006 — MUST

Business transactions MUST be processed atomically where required.

API-007 — MUST

The API MUST avoid exposing unrestricted database operations to the desktop client.

## 26.3 Events

API-008 — SHOULD

Important completed business operations SHOULD generate internal application events.

Examples:

- SaleCompleted.
- StockReceived.
- StockAdjusted.
- PrintingJobUpdated.
- ExpensePosted.
- BackupCompleted.

Event delivery must not be the only mechanism protecting financial or stock integrity.

---

# 27. NON-FUNCTIONAL REQUIREMENTS

## 27.1 Reliability

NFR-001 — MUST

The system MUST preserve committed business transactions during normal application shutdown.

NFR-002 — MUST

The system MUST handle unexpected application termination without silently treating incomplete transactions as completed.

NFR-003 — MUST

The system MUST provide a tested backup and restore mechanism.

## 27.2 Performance

NFR-004 — MUST

Common business operations MUST remain responsive on the declared pilot hardware.

NFR-005 — MUST

The system MUST avoid unnecessary full-database loading for ordinary list screens.

NFR-006 — MUST

Large result sets MUST use pagination or an appropriate bounded retrieval strategy.

Performance targets must be measured and baselined using representative pilot hardware and realistic business data before release.

## 27.3 Security

NFR-007 — MUST

Protected operations MUST require appropriate authentication and authorisation.

NFR-008 — MUST

Secrets MUST NOT be stored in source code.

NFR-009 — MUST

Sensitive local data and backups MUST receive appropriate protection.

NFR-010 — MUST

The application MUST use supported and maintained dependencies at release time.

## 27.4 Usability

NFR-011 — MUST

Common business tasks MUST be accessible through clear workflows.

NFR-012 — MUST

Important actions MUST provide understandable feedback.

NFR-013 — MUST

Validation messages MUST identify the problem and, where practical, explain how to correct it.

## 27.5 Maintainability

NFR-014 — MUST

Business logic MUST remain separated from UI presentation.

NFR-015 — MUST

Reusable UI components MUST follow the shared design system.

NFR-016 — MUST

The codebase MUST support automated tests for important business logic.

## 27.6 Compatibility

NFR-017 — MUST

The initial release MUST support its explicitly declared operating-system target.

NFR-018 — MUST

Peripheral compatibility MUST be tested against actual supported hardware.

The initial Windows target remains a proposal until validated against pilot requirements.

---

# 28. OFFLINE OPERATION AND SYNCHRONISATION

## 28.1 Offline Requirements

OFF-001 — MUST

The core local application MUST operate without internet connectivity.

OFF-002 — MUST

Local sales, inventory, customer and printing records MUST remain accessible offline.

OFF-003 — MUST

The system MUST distinguish local operation from external service availability.

OFF-004 — MUST

An unavailable AI provider MUST NOT prevent ordinary business operations.

OFF-005 — MUST

The system MUST identify operations that cannot be completed offline.

## 28.2 Synchronisation Foundation

OFF-006 — SHOULD

The architecture SHOULD maintain the necessary identifiers and timestamps for future synchronisation.

OFF-007 — MUST

The system MUST avoid silently overwriting conflicting business records during future synchronisation.

OFF-008 — MUST

Any later synchronisation feature MUST define conflict-resolution rules.

Full multi-branch synchronisation is not required for the initial single-computer release.

---

# 29. ERROR AND EXCEPTION HANDLING

## 29.1 General Error Handling

ERR-001 — MUST

Errors MUST be communicated in understandable language.

ERR-002 — MUST

The system MUST distinguish validation errors from operational failures.

ERR-003 — MUST

Technical logs MUST retain sufficient diagnostic information without unnecessarily exposing sensitive data.

ERR-004 — MUST

The system MUST NOT report a failed operation as successful.

## 29.2 Transaction Failures

ERR-005 — MUST

A failed transaction MUST NOT leave partially committed financial or inventory records.

ERR-006 — MUST

The user MUST receive a clear indication when an operation has failed.

ERR-007 — MUST

Retrying an operation MUST NOT accidentally create duplicate transactions.

## 29.3 Hardware Failures

ERR-008 — MUST

Printer or scanner failures MUST be communicated.

ERR-009 — MUST

Hardware failures MUST NOT automatically alter unrelated business records.

## 29.4 Database Failures

ERR-010 — MUST

The application MUST detect database access failures.

ERR-011 — MUST

The application MUST avoid accepting transactions when their required durable storage is unavailable.

ERR-012 — MUST

The system MUST provide a controlled recovery procedure.

## 29.5 AI Failures

ERR-013 — MUST

AI timeouts or provider failures MUST NOT corrupt original business records.

ERR-014 — MUST

Users MUST be able to distinguish generated suggestions from verified business information.

---

# 30. USER ACCEPTANCE TEST SCENARIOS

Acceptance tests establish whether the requirements work from the user's perspective.

The following are baseline scenarios. Detailed automated test cases must be created during implementation.

## 30.1 Business Setup

### UAT-001: Create a Business

Given the application has been installed but not configured,

When the owner enters the required business information and selects Stationery and Printing,

Then Doku creates the initial business configuration and presents the setup completion screen.

### UAT-002: Incomplete Business Setup

Given required business information is missing,

When the owner attempts to complete setup,

Then Doku identifies the missing information and prevents completion until the required fields are valid.

## 30.2 User Management

### UAT-003: Create Cashier Account

Given an authorised administrator is logged in,

When the administrator creates a cashier account,

Then the system creates the account with the assigned permissions.

### UAT-004: Prevent Unauthorised Refund

Given a cashier does not have refund approval authority,

When the cashier attempts to approve a restricted refund,

Then the backend rejects the operation and records the appropriate security event.

## 30.3 Product Management

### UAT-005: Create Product

Given an authorised user is logged in,

When the user creates a valid stationery product,

Then Doku saves the product and makes it available for permitted business operations.

### UAT-006: Duplicate Product Code

Given a product code already exists within the business,

When a user attempts to create another product using the same code,

Then Doku rejects the duplicate identifier.

## 30.4 Inventory

### UAT-007: Receive Stock

Given a purchase receipt exists,

When an authorised user records accepted goods,

Then the accepted quantity is added to inventory and a stock movement is recorded.

### UAT-008: Prevent Unauthorised Stock Adjustment

Given a user lacks stock adjustment authority,

When that user attempts to change stock quantities,

Then the backend rejects the operation.

### UAT-009: Stock Discrepancy

Given a purchase order requests 100 units,

When only 90 acceptable units are received,

Then Doku records 90 received units and identifies the discrepancy.

## 30.5 Customer Management

### UAT-010: Create Customer

Given an authorised user is logged in,

When the user creates a customer with valid required information,

Then Doku creates the customer record.

### UAT-011: Customer Payment

Given a customer has an outstanding balance,

When an authorised user records a valid payment,

Then the customer's outstanding balance is reduced by the allocated payment amount.

## 30.6 POS

### UAT-012: Complete Cash Sale

Given a product exists and sufficient stock is available,

When the cashier adds the product to the cart, receives the correct cash payment and confirms the sale,

Then Doku completes the transaction, records payment, updates inventory and generates a receipt.

### UAT-013: Insufficient Stock

Given a product has insufficient available stock,

When the cashier attempts to complete a sale exceeding the permitted quantity,

Then Doku prevents the sale or applies an explicitly authorised exception policy.

### UAT-014: Incorrect Payment Amount

Given a sale requires a payment,

When the cashier enters an invalid payment amount,

Then Doku identifies the payment issue and does not complete the transaction.

### UAT-015: Refund

Given a completed sale exists,

When an authorised user processes a valid refund,

Then Doku creates a traceable refund record and applies the corresponding financial and stock treatment.

## 30.7 Finance

### UAT-016: Record Expense

Given an authorised user is logged in,

When the user records a valid business expense,

Then Doku saves the expense and updates the relevant financial records.

### UAT-017: Balanced Journal

Given a financial transaction is ready for posting,

When the backend creates the corresponding journal entries,

Then total debits equal total credits.

### UAT-018: Financial Correction

Given a financial entry has already been posted,

When an authorised user corrects the transaction,

Then Doku records an appropriate reversal or adjustment without silently overwriting the original entry.

## 30.8 Printing

### UAT-019: Register Printing Job

Given a customer requests a printing service,

When an authorised user records the job details,

Then Doku creates a unique printing job.

### UAT-020: Update Job Status

Given a printing job is confirmed and queued,

When an authorised printing operator starts production,

Then Doku updates its status and records the responsible user.

### UAT-021: Failed Printing Operation

Given a printing job is being processed,

When the printer reports a failure,

Then Doku identifies the failure and does not incorrectly mark the job completed.

### UAT-022: Job Collection

Given a printing job is ready for collection,

When the customer collects the work,

Then Doku records the collection and updates the job's completion state.

## 30.9 Procurement

### UAT-023: Create Purchase Order

Given a valid supplier exists,

When an authorised user creates a purchase order,

Then Doku saves the order without changing inventory.

### UAT-024: Receive Purchase

Given a purchase order exists,

When the business receives and accepts the goods,

Then Doku records accepted quantities and generates corresponding stock movements.

## 30.10 Reporting

### UAT-025: Daily Sales Report

Given sales transactions exist,

When an authorised user selects a reporting period,

Then Doku produces a report based on the recorded transactions for that period.

### UAT-026: Inventory Report

Given stock movement records exist,

When an authorised user requests an inventory report,

Then Doku displays the relevant stock position and movement information.

## 30.11 AI

### UAT-027: AI Unavailable

Given the AI provider cannot be reached,

When a user opens the POS or inventory module,

Then ordinary local business operations remain available.

### UAT-028: AI Document Suggestion

Given a user requests help preparing a business document,

When the AI provider returns a suggested document,

Then the suggestion is displayed for user review and does not silently replace an existing document.

## 30.12 Backup and Recovery

### UAT-029: Create Backup

Given the application contains business data,

When an authorised user creates a backup,

Then Doku produces a backup and reports whether verification succeeded.

### UAT-030: Restore Backup

Given a valid compatible backup exists,

When an authorised user initiates restoration and confirms the replacement,

Then Doku restores the data and verifies the restored installation.

## 30.13 Offline Operation

### UAT-031: Internet Disconnection

Given the local backend and database are operational,

When internet connectivity is lost,

Then local sales, inventory and printing operations continue.

### UAT-032: Local Backend Failure

Given the local backend becomes unavailable,

When a user attempts a business transaction,

Then Doku communicates the failure and does not report the transaction as completed.

---

# 31. REQUIREMENTS TRACEABILITY

Each functional requirement must be traceable to its implementation and verification.

## 31.1 Traceability Structure

A requirement should connect to:

1. Product requirement ID.
2. Database entities.
3. API endpoint or service.
4. UI screen or component.
5. Permission requirement.
6. Automated test.
7. User acceptance test.
8. Release milestone.

## 31.2 Example Traceability Matrix

| Requirement | Database | API/Service | UI | Test |
|---|---|---|---|---|
| PRD-001 | Product | Product service | Product form | UAT-005 |
| INV-003 | Stock receipt, movement | Receiving service | Receiving form | UAT-007 |
| POS-012 | Sale, receipt | Sales service | POS | UAT-012 |
| FIN-019 | Journal, journal line | Accounting service | Finance | UAT-017 |
| PRN-001 | Printing job | Order service | Printing screen | UAT-019 |
| BKP-001 | Backup metadata | Backup service | Backup centre | UAT-029 |
| IAM-015 | User, permission | Authority service | Restricted action | UAT-004 |

The final implementation traceability matrix must include every MUST requirement.

## 31.3 Traceability Ownership

Each implementation task should identify the requirement it satisfies.

A feature must not be considered complete merely because its UI screen exists.

---

# 32. OUT-OF-SCOPE FEATURES

The following capabilities are recognised in the broader Doku vision but are not required for the initial V1 release.

## 32.1 Enterprise Management

- Multi-branch consolidation.
- Complex regional management.
- Advanced enterprise hierarchy.
- Franchise management.

## 32.2 Advanced Intelligence

- Fully autonomous business management.
- Advanced DAIS agent workforce.
- Agent marketplace.
- Autonomous purchasing.
- Autonomous financial approval.

## 32.3 Advanced Creative Tools

- Professional vector design suite.
- Advanced photo editing.
- Professional video production.
- Advanced live AI creative operations.

## 32.4 Advanced Platform

- Public third-party component marketplace.
- Full distributed component runtime.
- Full multi-node execution infrastructure.
- Independent microservice deployment.

## 32.5 Advanced Security

- Cloud CCTV management.
- Live video conferencing.
- Advanced video analytics.
- Fleet tracking infrastructure.

## 32.6 Advanced Business Functions

- Full e-commerce.
- Advanced marketing automation.
- Full payroll.
- Advanced tax filing integrations.
- Automated bank integrations.
- Advanced multi-currency accounting.

## 32.7 Multi-Branch Synchronisation

Full multi-branch synchronisation and conflict resolution are deferred.

The V1 data model and service architecture must preserve future compatibility.

---

# 33. RELEASE ACCEPTANCE CRITERIA

Doku V1 must satisfy the following release conditions.

## 33.1 Functional Acceptance

- Essential business setup works.
- Users can authenticate.
- Roles and permissions are enforced.
- Products and services can be managed.
- Inventory movements are recorded correctly.
- Customer records and balances work.
- POS sales can be completed.
- Payments and receipts are recorded.
- Financial records preserve integrity.
- Printing jobs can be managed.
- Procurement and goods receiving work.
- Required reports can be generated.
- Business records can be backed up and restored.

## 33.2 Security Acceptance

- Authentication is functional.
- Backend permission enforcement is tested.
- Business data is appropriately protected.
- Sensitive information is not unintentionally transmitted externally.
- Audit records are protected.
- Backup files receive appropriate protection.

## 33.3 Data Integrity Acceptance

- No unexplained stock discrepancies.
- No unbalanced posted journals.
- No duplicate completed transactions caused by retries.
- No silent deletion of historical transactions.
- No partial financial commits after failed operations.

## 33.4 Operational Acceptance

- The application installs successfully on the declared target environment.
- The local backend starts reliably.
- The database is initialised correctly.
- Supported peripherals have been tested.
- Backup restoration has been verified.
- Application shutdown and restart preserve business data.

## 33.5 Testing Acceptance

- All critical MUST requirements have corresponding tests.
- All critical user acceptance scenarios pass.
- No unresolved critical security defects remain.
- No unresolved critical financial integrity defects remain.
- Known limitations are documented.
- Pilot users can complete essential workflows.

## 33.6 Sign-Off

Release approval must be recorded by the responsible DokuAI project authority.

The release record must include:

- Product version.
- Database schema version.
- Build identifier.
- Test results.
- Known defects.
- Security review status.
- Backup and recovery test status.
- Approved deployment environment.
- Outstanding deferred requirements.

---

# 34. FINAL PRODUCT DEFINITION

Doku V1 is a local-first business management application designed to support the essential operations of a small stationery and printing business.

It provides a connected operational foundation for:

- Business administration.
- Products and services.
- Inventory.
- Customer management.
- Point of Sale.
- Basic financial management.
- Printing and order management.
- Supplier procurement.
- Reporting.
- Basic creative document production.
- Controlled AI assistance.
- Data protection and recovery.

Its architecture must allow the product to expand into the broader Doku ecosystem without compromising the reliability of its initial business functions.

The first release succeeds when a real business can depend on Doku to manage its essential daily operations accurately, securely and consistently.

END OF DOCUMENT

DOKUAI
DOKU V1 PRODUCT REQUIREMENTS AND ACCEPTANCE SPECIFICATION
