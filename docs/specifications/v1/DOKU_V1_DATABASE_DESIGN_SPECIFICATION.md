
# DOKU V1
# DATABASE DESIGN SPECIFICATION

Version: 1.0
Company: DokuAI
Product: Doku
Document Type: Database Engineering Specification
Status: Foundational Database Design
Target Release: Doku Version 1.0

---

# TABLE OF CONTENTS

1. Introduction
2. Database Design Objectives
3. Database Architecture
4. Database Technology
5. Database Design Principles
6. Naming Conventions
7. Common Data Standards
8. Business and Organisation Structure
9. Identity and Access Management
10. Customer Management
11. Product and Service Catalogue
12. Supplier Management
13. Inventory Management
14. Sales and Point of Sale
15. Order Management
16. Printing Job Management
17. Procurement
18. Finance and Accounting
19. Business Administration
20. Notifications
21. Audit and Trust Records
22. File and Document Management
23. Background Tasks and Events
24. Configuration
25. Entity Relationships
26. Indexing and Performance
27. Data Integrity and Constraints
28. Financial Data Integrity
29. Security and Privacy
30. Backup and Recovery
31. Database Migration
32. Data Retention and Archiving
33. Future Multi-Branch Compatibility
34. Database Testing
35. Implementation Sequence
36. Database Acceptance Criteria
37. Final Database Architecture

---

# 1. INTRODUCTION

## 1.1 Purpose

This document defines the conceptual and logical database structure for Doku Version 1.

It establishes:

- Data entities.
- Entity relationships.
- Field definitions.
- Data ownership.
- Constraints.
- Indexing.
- Transaction integrity.
- Security requirements.
- Migration requirements.

It serves as the database reference for backend development.

## 1.2 Scope

The database supports:

- Identity.
- Organisation.
- Customers.
- Products.
- Services.
- Suppliers.
- Inventory.
- Sales.
- Orders.
- Printing.
- Procurement.
- Finance.
- Administration.
- Reporting.
- Audit.
- Documents.
- System operations.

## 1.3 Design Approach

The design uses a relational database with clearly separated business domains.

Django ORM will provide the primary database access layer.

Business modules will own their records and expose controlled operations to other modules.

---

# 2. DATABASE DESIGN OBJECTIVES

DB-001: Data integrity.

DB-002: Business data ownership.

DB-003: Financial accuracy.

DB-004: Referential integrity.

DB-005: Traceable business transactions.

DB-006: Secure access.

DB-007: Reliable backups.

DB-008: Controlled schema evolution.

DB-009: Future multi-branch compatibility.

DB-010: Efficient querying.

DB-011: Data portability.

DB-012: Consistent identifiers.

---

# 3. DATABASE ARCHITECTURE

The database is organised into logical domains.

                    DOKU DATABASE
                          |
       +------------------+------------------+
       |                  |                  |
   PLATFORM            BUSINESS            SYSTEM
   DOMAINS              DOMAINS             DOMAINS
       |                  |                  |
   Identity             Customers           Audit
   Organisation         Products            Notifications
   Authority            Inventory           Background Tasks
   Configuration        Sales               Files
                        Orders              Events
                        Printing
                        Procurement
                        Finance

These are logical domains.

In the initial implementation, several domains may share one physical database.

---

# 4. DATABASE TECHNOLOGY

## 4.1 Initial Prototype

SQLite.

Suitable for:

- Single-computer development.
- Initial prototype.
- Local single-user operation.

## 4.2 Multi-User Deployment

PostgreSQL.

Recommended for:

- Concurrent users.
- Local network deployments.
- Larger data volumes.
- More advanced database operations.

## 4.3 Database Abstraction

Django ORM will provide the primary access layer.

Application modules must avoid depending on database-specific behaviour unless deliberately abstracted and tested.

## 4.4 Database Restrictions

- Do not use SQLite over a shared network filesystem for concurrent multi-computer access.
- Do not bypass Django business services for ordinary application operations.
- Do not store passwords as plaintext.
- Do not store large documents as ordinary database fields without a specific reason.
- Do not silently overwrite posted financial records.

---

# 5. DATABASE DESIGN PRINCIPLES

## 5.1 Primary Keys

Use UUID identifiers for major business entities.

Benefits:

- Globally unique identifiers.
- Future synchronisation compatibility.
- Reduced dependence on sequential identifiers.
- Easier controlled data exchange.

## 5.2 Timestamps

Important records should contain:

- created_at
- updated_at

Use timezone-aware timestamps and store them consistently in UTC.

User interfaces display local time according to business settings.

## 5.3 Soft Deletion

Use controlled archival or deactivation for important business records.

Do not physically delete records that have financial, audit or historical significance.

## 5.4 Money

Monetary amounts must use decimal types, never binary floating-point types.

Example:

DecimalField(max_digits=18, decimal_places=2)

Currency precision must be configurable where necessary.

## 5.5 Quantity

Use decimal quantities where fractional stock units are possible.

## 5.6 Status

Use controlled enumerations or reference values.

Do not permit arbitrary status strings for critical workflows.

---

# 6. NAMING CONVENTIONS

Use lowercase snake_case for database fields.

Examples:

business_id
customer_id
created_at
payment_status
stock_quantity

Use singular model names.

Examples:

Customer
Product
Sale
PrintingJob

Use descriptive names.

Avoid ambiguous abbreviations.

---

# 7. COMMON DATA STANDARDS

## 7.1 Standard Record Fields

Where appropriate, entities should include:

- id
- created_at
- updated_at
- created_by_id
- updated_by_id
- status

Not every entity needs every field.

## 7.2 Business Ownership

Business-owned records should reference their business or organisation context.

Examples:

customer.business_id
product.business_id
sale.business_id

## 7.3 Currency

Store currency as an explicit ISO 4217 code where supported.

For example, PNG Kina uses PGK.

Historical transactions must retain their original currency.

## 7.4 Reference Numbers

Human-readable reference numbers should be separate from UUID primary keys.

Examples:

SALE-2026-000001
JOB-2026-000001
INV-2026-000001

Reference generation must be concurrency-safe.

## 7.5 Audit Actor

Record the responsible actor wherever practical.

Actors may be:

- Human user.
- System process.
- Approved AI agent.
- Integration service.

---

# 8. BUSINESS AND ORGANISATION STRUCTURE

## 8.1 Business

Table: businesses

Fields:

- id: UUID, primary key
- name: string
- trading_name: string, nullable
- registration_number: string, nullable
- business_profile: string
- country_code: string
- default_currency: string
- timezone: string
- address: text, nullable
- phone: string, nullable
- email: string, nullable
- status: string
- created_at: datetime
- updated_at: datetime

Purpose:

Represents a business using Doku.

## 8.2 Legal Entity

Table: legal_entities

Fields:

- id
- business_id
- name
- registration_number
- country_code
- status
- created_at
- updated_at

A business may eventually contain multiple legal entities.

## 8.3 Branch

Table: branches

Fields:

- id
- business_id
- legal_entity_id, nullable
- branch_code
- name
- address
- phone
- email
- status
- created_at
- updated_at

Version 1 initially uses one primary branch, but the data model should not assume that a business can never expand.

## 8.4 Department

Table: departments

Fields:

- id
- business_id
- branch_id, nullable
- name
- description
- status
- created_at
- updated_at

---

# 9. IDENTITY AND ACCESS MANAGEMENT

## 9.1 User

Table: users

Use Django's supported custom user model from the beginning.

Fields:

- id: UUID
- username
- email
- phone_number, nullable
- password_hash
- first_name
- last_name
- is_active
- is_staff
- date_joined
- last_login

Password storage must use Django's secure password hashing mechanisms.

## 9.2 Business Membership

Table: business_memberships

Fields:

- id
- business_id
- user_id
- status
- joined_at
- created_at

This associates a user with a business.

## 9.3 Role

Table: roles

Fields:

- id
- business_id, nullable
- name
- description
- is_system_role
- status
- created_at
- updated_at

System roles may include:

- Business Owner
- Manager
- Cashier
- Sales Assistant
- Stock Controller
- Printing Operator
- Administrator

## 9.4 Permission

Table: permissions

Fields:

- id
- code
- name
- description
- module
- created_at

Example permission codes:

sales.create
sales.refund
inventory.adjust
finance.view
finance.post
users.manage
printing.approve

## 9.5 Role Permissions

Table: role_permissions

Fields:

- id
- role_id
- permission_id
- created_at

Unique constraint:

(role_id, permission_id)

## 9.6 User Role Assignment

Table: user_role_assignments

Fields:

- id
- business_membership_id
- role_id
- branch_id, nullable
- department_id, nullable
- assigned_by_id
- assigned_at
- status

A person may hold multiple roles.

## 9.7 Approval Rules

Table: approval_rules

Fields:

- id
- business_id
- action_code
- minimum_amount, nullable
- maximum_amount, nullable
- required_permission
- required_approvals
- status
- created_at
- updated_at

## 9.8 Approval Records

Table: approval_records

Fields:

- id
- business_id
- action_code
- entity_type
- entity_id
- requested_by_id
- approved_by_id, nullable
- decision
- comments
- requested_at
- decided_at, nullable

---

# 10. CUSTOMER MANAGEMENT

## 10.1 Customer

Table: customers

Fields:

- id
- business_id
- customer_number
- customer_type
- first_name, nullable
- last_name, nullable
- organisation_name, nullable
- phone_number, nullable
- email, nullable
- address, nullable
- notes, nullable
- credit_enabled
- status
- created_at
- updated_at

Customer types:

- Individual.
- Organisation.

## 10.2 Customer Contacts

Table: customer_contacts

Fields:

- id
- customer_id
- name
- position, nullable
- phone_number, nullable
- email, nullable
- is_primary
- created_at

## 10.3 Customer Accounts

Table: customer_accounts

Fields:

- id
- business_id
- customer_id
- currency_code
- credit_limit
- status
- created_at
- updated_at

## 10.4 Customer Account Transactions

Table: customer_account_transactions

Fields:

- id
- customer_account_id
- transaction_type
- source_type
- source_id
- amount
- currency_code
- transaction_date
- created_at

This records account activity.

The authoritative financial ledger remains within Finance.

Customer account transactions should be linked to the corresponding financial postings.

---

# 11. PRODUCT AND SERVICE CATALOGUE

## 11.1 Product Categories

Table: product_categories

Fields:

- id
- business_id
- parent_id, nullable
- name
- description
- status
- created_at
- updated_at

Supports hierarchical categories.

## 11.2 Products

Table: products

Fields:

- id
- business_id
- category_id, nullable
- sku
- barcode, nullable
- name
- description
- unit_of_measure
- purchase_cost
- selling_price
- currency_code
- track_inventory
- reorder_level
- status
- created_at
- updated_at

## 11.3 Services

Table: services

Fields:

- id
- business_id
- category_id, nullable
- service_code
- name
- description
- standard_price
- currency_code
- status
- created_at
- updated_at

Examples:

- Photocopying.
- Colour printing.
- Black-and-white printing.
- Scanning.
- Document formatting.
- Graphic design.

## 11.4 Product Barcodes

Table: product_barcodes

Fields:

- id
- product_id
- barcode_value
- barcode_type
- is_primary
- created_at

A product may have multiple barcode representations where required.

---

# 12. SUPPLIER MANAGEMENT

## 12.1 Supplier

Table: suppliers

Fields:

- id
- business_id
- supplier_number
- name
- contact_person
- phone_number
- email
- address
- tax_or_registration_number, nullable
- payment_terms, nullable
- notes
- status
- created_at
- updated_at

## 12.2 Supplier Contacts

Table: supplier_contacts

Fields:

- id
- supplier_id
- name
- phone_number
- email
- position
- is_primary
- created_at

---

# 13. INVENTORY MANAGEMENT

## 13.1 Stock Locations

Table: stock_locations

Fields:

- id
- business_id
- branch_id
- name
- location_code
- description
- status
- created_at

## 13.2 Stock Balances

Table: stock_balances

Fields:

- id
- business_id
- product_id
- stock_location_id
- quantity_on_hand
- quantity_reserved
- quantity_available
- updated_at

Unique constraint:

(product_id, stock_location_id)

The stored balance must be reconciled against the stock movement ledger.

## 13.3 Stock Movements

Table: stock_movements

Fields:

- id
- business_id
- product_id
- stock_location_id
- movement_type
- quantity
- unit_cost, nullable
- source_type
- source_id
- reason
- performed_by_id
- created_at

Movement types:

- Receipt.
- Sale.
- Return.
- Adjustment.
- Transfer.
- Write-off.
- Opening Balance.

Stock movements should be append-only after posting.

## 13.4 Stock Adjustments

Table: stock_adjustments

Fields:

- id
- business_id
- adjustment_number
- stock_location_id
- reason
- status
- requested_by_id
- approved_by_id, nullable
- created_at
- approved_at, nullable

## 13.5 Stock Adjustment Items

Table: stock_adjustment_items

Fields:

- id
- adjustment_id
- product_id
- expected_quantity
- counted_quantity
- variance_quantity
- reason

## 13.6 Stocktakes

Table: stocktakes

Fields:

- id
- business_id
- stock_location_id
- stocktake_number
- status
- started_by_id
- completed_by_id, nullable
- started_at
- completed_at, nullable

## 13.7 Stocktake Items

Table: stocktake_items

Fields:

- id
- stocktake_id
- product_id
- expected_quantity
- counted_quantity, nullable
- variance_quantity, nullable

---

# 14. SALES AND POINT OF SALE

## 14.1 Sales

Table: sales

Fields:

- id
- business_id
- branch_id
- sale_number
- customer_id, nullable
- cashier_id
- sale_date
- subtotal
- discount_total
- tax_total
- grand_total
- currency_code
- payment_status
- sale_status
- journal_reference_id, nullable
- created_at
- updated_at

## 14.2 Sale Items

Table: sale_items

Fields:

- id
- sale_id
- product_id, nullable
- service_id, nullable
- description_snapshot
- quantity
- unit_price
- discount_amount
- tax_amount
- line_total

Description and price snapshots preserve historical transaction information.

## 14.3 Payments

Table: payments

Fields:

- id
- business_id
- sale_id, nullable
- order_id, nullable
- customer_id, nullable
- payment_reference
- payment_method
- amount
- currency_code
- payment_date
- payment_status
- received_by_id
- external_reference, nullable
- created_at

Payment methods may include:

- Cash.
- Bank Transfer.
- EFTPOS.
- Approved digital payment integration.
- Other configured methods.

Payment method configuration must be adaptable to local business requirements.

## 14.4 Receipts

Table: receipts

Fields:

- id
- business_id
- sale_id
- receipt_number
- issued_at
- issued_by_id
- document_reference, nullable

## 14.5 Refunds

Table: refunds

Fields:

- id
- business_id
- sale_id
- refund_number
- amount
- reason
- requested_by_id
- approved_by_id, nullable
- refund_status
- created_at
- completed_at, nullable

Refunds must create traceable financial corrections.

---

# 15. ORDER MANAGEMENT

## 15.1 Orders

Table: orders

Fields:

- id
- business_id
- branch_id
- order_number
- customer_id
- order_type
- order_status
- order_date
- required_date, nullable
- subtotal
- discount_total
- tax_total
- grand_total
- currency_code
- created_by_id
- created_at
- updated_at

Order types may include:

- Retail.
- Printing.
- Wholesale.
- Service.
- Special Order.

## 15.2 Order Items

Table: order_items

Fields:

- id
- order_id
- product_id, nullable
- service_id, nullable
- description_snapshot
- quantity
- unit_price
- discount_amount
- tax_amount
- line_total

## 15.3 Order Status History

Table: order_status_history

Fields:

- id
- order_id
- previous_status
- new_status
- changed_by_id
- notes
- changed_at

## 15.4 Fulfilment Records

Table: fulfilment_records

Fields:

- id
- order_id
- fulfilment_type
- status
- completed_by_id, nullable
- completed_at, nullable
- notes

---

# 16. PRINTING JOB MANAGEMENT

## 16.1 Printing Jobs

Table: printing_jobs

Fields:

- id
- business_id
- branch_id
- order_id, nullable
- customer_id
- job_number
- job_title
- job_description
- job_status
- priority
- received_by_id
- assigned_to_id, nullable
- received_at
- expected_completion_at, nullable
- completed_at, nullable
- created_at
- updated_at

## 16.2 Printing Specifications

Table: printing_specifications

Fields:

- id
- printing_job_id
- document_type
- paper_size
- paper_type
- colour_mode
- orientation
- page_count
- copies
- finishing_type
- special_instructions
- created_at
- updated_at

## 16.3 Printing Quotations

Table: printing_quotations

Fields:

- id
- printing_job_id
- quotation_number
- subtotal
- discount
- tax
- total
- currency_code
- quotation_status
- prepared_by_id
- approved_at, nullable
- created_at

## 16.4 Printing Production Records

Table: printing_production_records

Fields:

- id
- printing_job_id
- production_status
- assigned_to_id
- started_at
- completed_at, nullable
- notes

## 16.5 Printing Quality Checks

Table: printing_quality_checks

Fields:

- id
- printing_job_id
- checked_by_id
- result
- comments
- checked_at

## 16.6 Printing Job Files

Table: printing_job_files

Fields:

- id
- printing_job_id
- file_reference_id
- file_role
- uploaded_by_id
- created_at

---

# 17. PROCUREMENT

## 17.1 Purchase Requests

Table: purchase_requests

Fields:

- id
- business_id
- request_number
- requested_by_id
- reason
- request_status
- created_at

## 17.2 Purchase Orders

Table: purchase_orders

Fields:

- id
- business_id
- branch_id
- supplier_id
- purchase_order_number
- order_date
- expected_delivery_date, nullable
- status
- subtotal
- tax_total
- grand_total
- currency_code
- created_by_id
- approved_by_id, nullable
- created_at

## 17.3 Purchase Order Items

Table: purchase_order_items

Fields:

- id
- purchase_order_id
- product_id
- description_snapshot
- quantity_ordered
- unit_cost
- line_total

## 17.4 Goods Receipts

Table: goods_receipts

Fields:

- id
- business_id
- purchase_order_id
- receipt_number
- received_by_id
- received_at
- status

## 17.5 Goods Receipt Items

Table: goods_receipt_items

Fields:

- id
- goods_receipt_id
- purchase_order_item_id
- quantity_received
- quantity_accepted
- quantity_rejected
- notes

Goods receipt posting creates corresponding inventory movements.

---

# 18. FINANCE AND ACCOUNTING

Finance requires special attention because financial integrity is fundamental to Doku.

## 18.1 Chart of Accounts

Table: accounts

Fields:

- id
- business_id
- account_code
- account_name
- account_type
- parent_account_id, nullable
- currency_code, nullable
- is_control_account
- status
- created_at
- updated_at

Account types:

- Asset.
- Liability.
- Equity.
- Revenue.
- Expense.

## 18.2 Financial Periods

Table: financial_periods

Fields:

- id
- business_id
- period_name
- start_date
- end_date
- status
- closed_by_id, nullable
- closed_at, nullable

## 18.3 Journals

Table: journals

Fields:

- id
- business_id
- journal_number
- journal_type
- transaction_date
- description
- source_type
- source_id
- currency_code
- status
- posted_by_id, nullable
- posted_at, nullable
- created_at

## 18.4 Journal Lines

Table: journal_lines

Fields:

- id
- journal_id
- account_id
- debit_amount
- credit_amount
- description
- line_number

Rules:

- Debit and credit amounts must not be negative.
- A journal must contain valid lines.
- Total debits must equal total credits.
- Posted journals cannot be silently modified.
- Corrections use reversal or adjustment entries.

## 18.5 Expenses

Table: expenses

Fields:

- id
- business_id
- expense_number
- supplier_id, nullable
- category_account_id
- description
- amount
- currency_code
- expense_date
- payment_status
- payment_reference, nullable
- recorded_by_id
- journal_id, nullable
- created_at

## 18.6 Receivables

Table: receivables

Fields:

- id
- business_id
- customer_id
- source_type
- source_id
- original_amount
- outstanding_amount
- currency_code
- due_date, nullable
- status
- created_at

## 18.7 Payables

Table: payables

Fields:

- id
- business_id
- supplier_id
- source_type
- source_id
- original_amount
- outstanding_amount
- currency_code
- due_date, nullable
- status
- created_at

## 18.8 Financial Posting Rule

Sales, expenses, payments and procurement transactions must create financial postings through the Finance domain.

Business modules must not independently write arbitrary journal entries.

## 18.9 Currency Rule

Each financial transaction must preserve its currency.

If multi-currency is introduced, exchange rates and functional currency conversion must be recorded explicitly.

Never silently convert historical transaction amounts using a current exchange rate.

---

# 19. BUSINESS ADMINISTRATION

## 19.1 Tasks

Table: tasks

Fields:

- id
- business_id
- title
- description
- assigned_to_id, nullable
- created_by_id
- due_date, nullable
- priority
- status
- created_at
- updated_at

## 19.2 Checklists

Table: checklists

Fields:

- id
- business_id
- name
- description
- created_by_id
- created_at

## 19.3 Checklist Items

Table: checklist_items

Fields:

- id
- checklist_id
- title
- position
- is_required

## 19.4 Task Notifications

Tasks may generate notifications through the Notification domain.

---

# 20. NOTIFICATIONS

Table: notifications

Fields:

- id
- business_id
- recipient_user_id, nullable
- notification_type
- title
- message
- source_type
- source_id
- priority
- is_read
- created_at
- read_at, nullable

Notifications must not replace authoritative workflow records.

---

# 21. AUDIT AND TRUST RECORDS

## 21.1 Audit Events

Table: audit_events

Fields:

- id
- business_id
- actor_type
- actor_id, nullable
- action_code
- entity_type
- entity_id
- outcome
- event_timestamp
- correlation_id, nullable
- metadata

## 21.2 Audit Rules

- Important actions must be recorded.
- Audit records must be protected.
- Financial changes must be traceable.
- Approval decisions must be recorded.
- Audit metadata must not contain passwords or secrets.

---

# 22. FILE AND DOCUMENT MANAGEMENT

## 22.1 File References

Table: file_references

Fields:

- id
- business_id
- original_filename
- stored_filename
- storage_key
- mime_type
- file_size
- checksum
- uploaded_by_id
- created_at
- status

## 22.2 Document Records

Table: documents

Fields:

- id
- business_id
- document_type
- title
- file_reference_id
- related_entity_type, nullable
- related_entity_id, nullable
- created_by_id
- created_at

## 22.3 File Storage

Files are stored in managed filesystem storage.

The database stores metadata and storage references.

---

# 23. BACKGROUND TASKS AND EVENTS

## 23.1 Background Tasks

Table: background_tasks

Fields:

- id
- business_id, nullable
- task_type
- task_status
- payload
- retry_count
- max_retries
- created_at
- started_at, nullable
- completed_at, nullable
- error_message, nullable

Sensitive task payloads must not contain unnecessary private information.

## 23.2 Event Outbox

Table: event_outbox

Fields:

- id
- business_id, nullable
- event_type
- aggregate_type
- aggregate_id
- event_payload
- created_at
- processed_at, nullable
- processing_status

The event record and associated business transaction must be committed atomically where reliable event delivery is required.

## 23.3 Event Processing

Events should be processed idempotently.

Repeated delivery must not cause duplicate sales, payments or stock movements.

---

# 24. CONFIGURATION

## 24.1 Business Configuration

Table: business_settings

Fields:

- id
- business_id
- setting_key
- setting_value
- updated_by_id
- updated_at

Unique constraint:

(business_id, setting_key)

## 24.2 User Preferences

Table: user_preferences

Fields:

- id
- user_id
- preference_key
- preference_value
- updated_at

## 24.3 Integration Configuration

Table: integration_configurations

Fields:

- id
- business_id
- integration_type
- configuration
- status
- created_at
- updated_at

Credentials and secrets must be protected separately.

---

# 25. ENTITY RELATIONSHIPS

The following relationships define the main business structure.

Business
  |
  +-- Business Memberships
  |       |
  |       +-- Users
  |
  +-- Roles
  |       |
  |       +-- Permissions
  |
  +-- Customers
  |       |
  |       +-- Customer Contacts
  |       +-- Customer Accounts
  |
  +-- Products
  |       |
  |       +-- Categories
  |       +-- Barcodes
  |       +-- Stock Balances
  |       +-- Stock Movements
  |
  +-- Suppliers
  |       |
  |       +-- Purchase Orders
  |       +-- Goods Receipts
  |
  +-- Sales
  |       |
  |       +-- Sale Items
  |       +-- Payments
  |       +-- Receipts
  |       +-- Refunds
  |
  +-- Orders
  |       |
  |       +-- Order Items
  |       +-- Printing Jobs
  |
  +-- Finance
  |       |
  |       +-- Accounts
  |       +-- Journals
  |       +-- Journal Lines
  |       +-- Expenses
  |       +-- Receivables
  |       +-- Payables
  |
  +-- System Records
          |
          +-- Audit Events
          +-- Notifications
          +-- Documents
          +-- Background Tasks

The complete physical relationship diagram will be refined during Django model implementation.

---

# 26. INDEXING AND PERFORMANCE

Indexes should support frequent queries.

Recommended indexes:

- customers.business_id
- customers.customer_number
- customers.phone_number
- products.business_id
- products.sku
- products.barcode
- stock_movements.product_id
- stock_movements.created_at
- sales.business_id
- sales.sale_date
- sales.sale_number
- orders.order_number
- orders.order_status
- printing_jobs.job_number
- printing_jobs.job_status
- payments.payment_reference
- journals.transaction_date
- audit_events.event_timestamp

Unique constraints should be used for business-scoped identifiers.

Example:

Unique(business_id, sale_number)

Indexes should be added based on actual query patterns and measured performance.

Avoid excessive indexing.

---

# 27. DATA INTEGRITY AND CONSTRAINTS

## 27.1 Referential Integrity

Use foreign keys for relationships.

## 27.2 Required Fields

Important records must not permit missing mandatory data.

## 27.3 Quantity Constraints

Stock quantities must follow domain rules.

## 27.4 Financial Constraints

Amounts must use decimal values.

Journal lines must balance before posting.

## 27.5 Workflow Constraints

Only valid status transitions may be performed.

## 27.6 Uniqueness

Business identifiers must be unique within their appropriate scope.

## 27.7 Historical Snapshots

Sales and order items must preserve descriptions and prices at the time of the transaction.

Changing a product's current price must not rewrite historical sales.

---

# 28. FINANCIAL DATA INTEGRITY

Financial integrity is a mandatory design requirement.

## 28.1 Posting

A financial transaction must be posted through a controlled Finance service.

## 28.2 Immutability

Posted entries must not be edited directly.

## 28.3 Reversals

Corrections must preserve the original record and create traceable reversing or adjustment entries.

## 28.4 Reconciliation

The system must support comparison between:

- Sales records.
- Payments.
- Customer balances.
- Inventory movements.
- Financial journals.

## 28.5 Validation

Financial services must verify:

- Balanced journal totals.
- Correct currency.
- Valid accounts.
- Valid transaction dates.
- Valid financial period.
- Correct source transaction.

---

# 29. SECURITY AND PRIVACY

## 29.1 Access

All business data access must be authorised.

## 29.2 Business Isolation

Records must be scoped to their business context.

## 29.3 Sensitive Fields

Sensitive configuration and credentials require additional protection.

## 29.4 Audit

Sensitive operations must be traceable.

## 29.5 Data Export

Exports must respect user permissions.

## 29.6 Data Ownership

Businesses retain ownership of their business records.

## 29.7 AI

AI systems must not receive unrestricted database access.

AI requests must use approved service interfaces.

---

# 30. BACKUP AND RECOVERY

## 30.1 Backup Scope

A complete backup must include:

- Database.
- Business documents.
- File attachments.
- Relevant configuration.
- Required metadata.

## 30.2 Backup Verification

Backups must be checked for completeness and integrity.

## 30.3 Restore

Restoration must recover the database and its associated files consistently.

## 30.4 PostgreSQL

Use PostgreSQL-compatible backup and restoration mechanisms.

## 30.5 SQLite

Use a safe SQLite backup method rather than copying a database file while it is actively being modified.

## 30.6 Testing

A backup is not considered valid until restoration has been tested.

---

# 31. DATABASE MIGRATION

## 31.1 Migration Framework

Use Django migrations.

## 31.2 Migration Rules

- Never modify an already-applied migration casually.
- Create new migrations for schema changes.
- Review generated migrations.
- Test upgrades using representative data.
- Back up production data before risky migrations.
- Provide a recovery plan.

## 31.3 Database Evolution

Future schema changes must preserve historical records and compatibility where practical.

---

# 32. DATA RETENTION AND ARCHIVING

## 32.1 Business Records

Important business records should be retained according to applicable legal and business requirements.

## 32.2 Archiving

Completed historical records may be archived for usability and performance.

Archiving must not destroy required financial history.

## 32.3 Deletion

Sensitive data deletion must follow a controlled process.

## 32.4 Local Requirements

PNG-specific tax, company, employment and records-retention obligations must be verified before production configuration is finalised.

---

# 33. FUTURE MULTI-BRANCH COMPATIBILITY

The database should support future expansion.

## 33.1 Business Scope

Major operational records include business_id.

## 33.2 Branch Scope

Branch-specific transactions include branch_id where relevant.

## 33.3 Shared Records

Some records may be business-wide.

Examples:

- Product catalogue.
- Customer records.
- Supplier records.

## 33.4 Branch Transactions

Examples:

- Sales.
- Stock movements.
- Printing jobs.
- Purchase receipts.

## 33.5 Synchronisation

Future synchronisation must preserve transaction identity and prevent duplicate financial or inventory operations.

---

# 34. DATABASE TESTING

Required tests:

1. Model creation.
2. Foreign key relationships.
3. Unique constraints.
4. Required field validation.
5. Business ownership isolation.
6. Financial journal balancing.
7. Stock movement correctness.
8. Sale transaction integrity.
9. Order workflow integrity.
10. Printing job lifecycle.
11. Migration testing.
12. Backup restoration.
13. Query performance.
14. Concurrent transaction behaviour for PostgreSQL deployments.

---

# 35. IMPLEMENTATION SEQUENCE

Recommended database implementation order:

Phase 1:
Identity and organisation.

Phase 2:
Authority and configuration.

Phase 3:
Customers, products and suppliers.

Phase 4:
Inventory.

Phase 5:
Sales and payments.

Phase 6:
Orders and printing.

Phase 7:
Finance and accounting.

Phase 8:
Administration and notifications.

Phase 9:
Files, documents and events.

Phase 10:
Audit hardening, backup and migration testing.

---

# 36. DATABASE ACCEPTANCE CRITERIA

The database design is ready for implementation when:

- Every major entity has a defined purpose.
- Primary keys are consistent.
- Business ownership is defined.
- Major relationships are documented.
- Financial records are traceable.
- Stock movements are auditable.
- Historical transaction snapshots are preserved.
- Required constraints are identified.
- Migration strategy is established.
- Backup and restoration requirements are documented.
- Multi-branch expansion remains possible.

---

# 37. FINAL DATABASE ARCHITECTURE

Doku Version 1 will use a relational database architecture organised around business domains.

The database will support the initial Stationery and Printing profile while providing foundations for future industries and larger organisations.

The database will be authoritative for persistent business records.

Business modules will own their records and expose controlled operations.

Financial entries will be traceable and protected.

Inventory movements will maintain a consistent stock history.

Business transactions will preserve their historical values.

Backups and restoration will be treated as essential system capabilities.

The database will evolve through controlled migrations.

The architecture will remain compatible with the long-term Doku ecosystem.

**Doku's database is not simply a collection of tables. It is the foundation of the business's operational memory and financial integrity.**

---

END OF DOCUMENT

DOKUAI
DOKU V1 DATABASE DESIGN SPECIFICATION
