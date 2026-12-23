` 
# DOKU V1
# API SPECIFICATION

Version: 1.0
Company: DokuAI
Product: Doku
Document Type: API Engineering Specification
Status: Foundational API Design
Target Release: Doku Version 1.0

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. API Design Objectives
3. API Architecture
4. API Technology
5. API Standards
6. API Structure and Naming
7. Authentication
8. Authorisation
9. Business Context
10. Standard Request and Response
11. Error Handling
12. Identity API
13. Organisation API
14. User and Permission API
15. Customer API
16. Product and Service API
17. Supplier API
18. Inventory API
19. Sales and POS API
20. Payment API
21. Order Management API
22. Printing Management API
23. Procurement API
24. Finance API
25. Administration API
26. Notification API
27. Document and File API
28. Reporting API
29. Audit API
30. Configuration API
31. Background Task API
32. Event and Integration Architecture
33. API Security
34. Offline Operation
35. API Performance
36. API Versioning
37. API Documentation
38. API Testing
39. API Implementation Sequence
40. API Acceptance Criteria
41. Future API Expansion
42. Final API Architecture

---

# 1. INTRODUCTION

## 1.1 Purpose

This document defines the API architecture and interface contracts for Doku Version 1.

The API is the controlled communication layer between Doku components.

It provides standardised access to:

- Business records.
- Business operations.
- Platform services.
- User identity.
- Permissions.
- Financial transactions.
- Inventory.
- Printing operations.
- Reports.
- Documents.
- Notifications.

## 1.2 Scope

This specification covers the initial Stationery and Printing business profile.

It establishes API foundations for future business profiles and ecosystem integrations.

## 1.3 Architectural Rule

The user interface must not directly modify business database records.

Instead:

KivyMD Interface
       |
       v
Doku API Client
       |
       v
Django REST API
       |
       v
Business Services
       |
       v
Database

The API and business services enforce validation, permissions and transaction rules.

---

# 2. API DESIGN OBJECTIVES

API-001: Consistency across modules.

API-002: Secure authentication.

API-003: Permission-based access.

API-004: Business data isolation.

API-005: Predictable request and response structures.

API-006: Reliable transaction processing.

API-007: Offline compatibility.

API-008: Integration readiness.

API-009: Version compatibility.

API-010: Comprehensive documentation.

API-011: Traceable operations.

API-012: Future web and mobile compatibility.

---

# 3. API ARCHITECTURE

## 3.1 Main Components

The API architecture contains:

1. API Gateway / routing layer.
2. Authentication middleware.
3. Business context resolver.
4. Permission and authority enforcement.
5. Request validation.
6. Business service layer.
7. Database access layer.
8. Audit and event recording.
9. Response handling.

## 3.2 Request Flow

Client Request
     |
     v
API Router
     |
     v
Authentication
     |
     v
Business Context
     |
     v
Permission Check
     |
     v
Request Validation
     |
     v
Business Service
     |
     v
Database Transaction
     |
     v
Audit / Event Recording
     |
     v
API Response

## 3.3 Separation of Responsibilities

KivyMD:
- Displays information.
- Collects user input.
- Sends API requests.
- Displays responses.
- Manages local presentation state.

Django REST API:
- Exposes controlled operations.
- Authenticates requests.
- Validates input.
- Enforces access rules.
- Returns structured responses.

Business Services:
- Execute business rules.
- Coordinate transactions.
- Maintain domain integrity.
- Generate events.

Database:
- Persists authoritative business records.

The desktop interface must not duplicate authoritative business logic.

---

# 4. API TECHNOLOGY

## 4.1 Backend

Django.

## 4.2 API Framework

Django REST Framework.

## 4.3 Data Format

JSON.

## 4.4 Transport

HTTP during isolated local development where appropriate.

HTTPS for networked and production deployments.

## 4.5 API Documentation

OpenAPI-compatible documentation.

A tool such as drf-spectacular may be evaluated for schema generation.

## 4.6 API Client

The Doku desktop application will use a dedicated API client layer.

Business screens must not create arbitrary HTTP requests independently.

---

# 5. API STANDARDS

## 5.1 Base URL

Development example:

http://127.0.0.1:8000/api/v1/

Production or networked example:

https://doku-business-server.example/api/v1/

The actual host is determined by deployment configuration.

## 5.2 HTTP Methods

GET:
Retrieve information.

POST:
Create records or execute defined actions.

PUT:
Replace a resource representation where supported.

PATCH:
Update selected fields where permitted.

DELETE:
Delete resources only where deletion is allowed by business rules.

Financial and audit records must not be physically deleted through ordinary API operations.

## 5.3 Resource Naming

Use plural lowercase resource names.

Examples:

/customers/
/products/
/suppliers/
/sales/
/orders/
/printing-jobs/

## 5.4 JSON Naming

Use snake_case.

Example:

{
  "customer_id": "uuid",
  "customer_name": "Example Customer",
  "created_at": "2026-11-13T00:00:00Z"
}

## 5.5 Content Type

application/json

## 5.6 Character Encoding

UTF-8.

## 5.7 Identifiers

Use UUIDs for primary resource identifiers.

Human-readable business reference numbers remain separate.

---

# 6. API STRUCTURE AND NAMING

The initial API is divided into logical namespaces.

 /api/v1/
     |
     +-- auth/
     +-- identity/
     +-- organisation/
     +-- users/
     +-- roles/
     +-- permissions/
     +-- customers/
     +-- products/
     +-- services/
     +-- suppliers/
     +-- inventory/
     +-- sales/
     +-- payments/
     +-- orders/
     +-- printing/
     +-- procurement/
     +-- finance/
     +-- administration/
     +-- notifications/
     +-- documents/
     +-- reports/
     +-- audit/
     +-- configuration/
     +-- tasks/

These are logical API boundaries. They do not require separate deployed services in Version 1.

---

# 7. AUTHENTICATION

## 7.1 Authentication Requirements

Every protected request must be associated with an authenticated identity.

Anonymous access is limited to explicitly public endpoints.

## 7.2 Initial Authentication

The initial desktop application may use a secure session or token-based authentication mechanism.

The selected mechanism must support:

- Secure login.
- Logout.
- Session expiry.
- Token or session revocation.
- User identity.
- Business membership.
- Permission checks.

A short-lived access token and controlled refresh mechanism are suitable for a token-based implementation.

## 7.3 Login

POST /api/v1/auth/login/

Request:

{
  "username": "admin",
  "password": "example-password"
}

Illustrative response:

{
  "success": true,
  "data": {
    "access_token": "issued-access-token",
    "refresh_token": "issued-refresh-token",
    "expires_in": 900
  }
}

Security requirements:

- Never log passwords.
- Never store plaintext passwords.
- Protect refresh tokens.
- Apply login rate limits.
- Use secure password hashing.
- Avoid revealing whether a username or password was incorrect.

The example credentials and tokens are illustrative only.

## 7.4 Refresh

POST /api/v1/auth/refresh/

Request:

{
  "refresh_token": "issued-refresh-token"
}

## 7.5 Logout

POST /api/v1/auth/logout/

The server invalidates the relevant session or refresh token according to the selected authentication design.

---

# 8. AUTHORISATION

## 8.1 Permission-Based Access

Each protected endpoint must declare the required permission.

Examples:

customers.view
customers.create
customers.update

sales.view
sales.create
sales.discount
sales.refund

inventory.view
inventory.adjust
inventory.stocktake

finance.view
finance.record_expense
finance.post_journal

printing.view
printing.create
printing.assign
printing.complete

## 8.2 Permission Enforcement

Permissions must be checked on the server.

Hiding a button in KivyMD does not constitute security.

## 8.3 Authority and Approvals

Actions requiring approval must be routed through the Authority service.

Examples:

- Refund above a configured limit.
- Large discount.
- Stock adjustment.
- Financial journal posting.
- User permission changes.

## 8.4 Approval Endpoint

POST /api/v1/approvals/{approval_id}/decision/

Request:

{
  "decision": "approved",
  "comments": "Verified against supporting records."
}

The server must verify the approver's authority and ensure the approval is valid for the requested action.

---

# 9. BUSINESS CONTEXT

## 9.1 Business Context

Every business-scoped request must resolve the active business.

For an authenticated user with multiple business memberships, the client must explicitly select an authorised business context.

## 9.2 Context Header

X-Doku-Business-ID: UUID

The server must verify that the authenticated user belongs to the selected business.

A client-supplied business ID must never be trusted without server-side authorisation.

## 9.3 Branch Context

Where required:

X-Doku-Branch-ID: UUID

The server verifies that the user has access to the selected branch.

## 9.4 Isolation

The API must prevent users from retrieving or modifying another business's records by changing UUIDs or request parameters.

---

# 10. STANDARD REQUEST AND RESPONSE

## 10.1 Successful Response

{
  "success": true,
  "data": {},
  "meta": {
    "request_id": "uuid"
  }
}

## 10.2 List Response

{
  "success": true,
  "data": [],
  "meta": {
    "request_id": "uuid",
    "pagination": {
      "count": 100,
      "page": 1,
      "page_size": 20,
      "total_pages": 5
    }
  }
}

## 10.3 Error Response

{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The submitted information is invalid.",
    "details": {
      "name": [
        "This field is required."
      ]
    }
  },
  "meta": {
    "request_id": "uuid"
  }
}

## 10.4 Request IDs

Every API request should receive a correlation identifier.

It supports:

- Error investigation.
- Audit correlation.
- Background task tracing.
- Support diagnostics.

Do not expose internal secrets in diagnostic responses.

---

# 11. ERROR HANDLING

The API uses standard HTTP status codes.

200 OK:
Successful retrieval or update.

201 Created:
Resource successfully created.

202 Accepted:
Request accepted for asynchronous processing.

204 No Content:
Successful operation without a response body.

400 Bad Request:
Invalid request.

401 Unauthorized:
Authentication required or invalid.

403 Forbidden:
Authenticated user lacks permission.

404 Not Found:
Resource not found or not accessible.

409 Conflict:
Business or state conflict.

422 Unprocessable Content:
Semantically invalid input, where used consistently.

429 Too Many Requests:
Rate limit exceeded.

500 Internal Server Error:
Unexpected server failure.

503 Service Unavailable:
Temporary service unavailability.

## 11.1 Business Errors

Examples:

INSUFFICIENT_STOCK
INVALID_ORDER_STATUS
APPROVAL_REQUIRED
FINANCIAL_PERIOD_CLOSED
DUPLICATE_REFERENCE
PAYMENT_ALREADY_PROCESSED
BUSINESS_CONTEXT_REQUIRED

Error messages should explain the problem without exposing sensitive implementation details.

---

# 12. IDENTITY API

## 12.1 Current User

GET /api/v1/identity/me/

Returns authenticated user details.

## 12.2 User Businesses

GET /api/v1/identity/me/businesses/

Returns the businesses the user is authorised to access.

## 12.3 Current Permissions

GET /api/v1/identity/me/permissions/

Returns the user's effective permissions in the selected business and branch context.

---

# 13. ORGANISATION API

## 13.1 Businesses

GET    /api/v1/organisation/businesses/
GET    /api/v1/organisation/businesses/{id}/
POST   /api/v1/organisation/businesses/
PATCH  /api/v1/organisation/businesses/{id}/

## 13.2 Branches

GET    /api/v1/organisation/branches/
GET    /api/v1/organisation/branches/{id}/
POST   /api/v1/organisation/branches/
PATCH  /api/v1/organisation/branches/{id}/

## 13.3 Departments

GET    /api/v1/organisation/departments/
POST   /api/v1/organisation/departments/
PATCH  /api/v1/organisation/departments/{id}/

Creation and modification require appropriate organisation permissions.

---

# 14. USER AND PERMISSION API

## 14.1 Users

GET    /api/v1/users/
GET    /api/v1/users/{id}/
POST   /api/v1/users/
PATCH  /api/v1/users/{id}/

## 14.2 Roles

GET    /api/v1/roles/
POST   /api/v1/roles/
GET    /api/v1/roles/{id}/
PATCH  /api/v1/roles/{id}/

## 14.3 Role Permissions

GET    /api/v1/roles/{id}/permissions/
PUT    /api/v1/roles/{id}/permissions/

Only authorised administrators may change permissions.

---

# 15. CUSTOMER API

## 15.1 List Customers

GET /api/v1/customers/

Query parameters:

search
customer_type
status
page
page_size

Example:

GET /api/v1/customers/?search=John&page=1&page_size=20

## 15.2 Create Customer

POST /api/v1/customers/

Request:

{
  "customer_type": "individual",
  "first_name": "John",
  "last_name": "Doe",
  "phone_number": "+67570000000",
  "email": null,
  "address": "Example address"
}

## 15.3 Retrieve Customer

GET /api/v1/customers/{customer_id}/

## 15.4 Update Customer

PATCH /api/v1/customers/{customer_id}/

## 15.5 Customer Account

GET /api/v1/customers/{customer_id}/account/

## 15.6 Customer Transactions

GET /api/v1/customers/{customer_id}/transactions/

Customer account balances must be calculated from authoritative financial records or a verified financial projection.

---

# 16. PRODUCT AND SERVICE API

## 16.1 Products

GET    /api/v1/products/
POST   /api/v1/products/
GET    /api/v1/products/{product_id}/
PATCH  /api/v1/products/{product_id}/

## 16.2 Product Search

GET /api/v1/products/?search=exercise%20book

## 16.3 Product Barcode Lookup

GET /api/v1/products/barcode/{barcode}/

## 16.4 Product Categories

GET    /api/v1/product-categories/
POST   /api/v1/product-categories/
PATCH  /api/v1/product-categories/{id}/

## 16.5 Services

GET    /api/v1/services/
POST   /api/v1/services/
GET    /api/v1/services/{service_id}/
PATCH  /api/v1/services/{service_id}/

## 16.6 Service Search

GET /api/v1/services/?search=photocopy

---

# 17. SUPPLIER API

## 17.1 Suppliers

GET    /api/v1/suppliers/
POST   /api/v1/suppliers/
GET    /api/v1/suppliers/{supplier_id}/
PATCH  /api/v1/suppliers/{supplier_id}/

## 17.2 Supplier Transactions

GET /api/v1/suppliers/{supplier_id}/transactions/

## 17.3 Supplier Purchase History

GET /api/v1/suppliers/{supplier_id}/purchase-orders/

---

# 18. INVENTORY API

## 18.1 Stock Balances

GET /api/v1/inventory/stock-balances/

Query parameters:

product_id
stock_location_id
low_stock
search

## 18.2 Stock Movements

GET /api/v1/inventory/stock-movements/

## 18.3 Record Stock Adjustment

POST /api/v1/inventory/adjustments/

Request:

{
  "stock_location_id": "uuid",
  "reason": "Physical stock count correction",
  "items": [
    {
      "product_id": "uuid",
      "counted_quantity": "45.000"
    }
  ]
}

## 18.4 Approve Adjustment

POST /api/v1/inventory/adjustments/{id}/approve/

## 18.5 Stocktake

POST /api/v1/inventory/stocktakes/

## 18.6 Complete Stocktake

POST /api/v1/inventory/stocktakes/{id}/complete/

Stock movements must be created by controlled inventory services.

Clients cannot directly set authoritative stock balances.

---

# 19. SALES AND POS API

## 19.1 Sales List

GET /api/v1/sales/

## 19.2 Create Sale

POST /api/v1/sales/

Request:

{
  "customer_id": null,
  "items": [
    {
      "product_id": "uuid",
      "quantity": "2.000",
      "unit_price": "10.00"
    }
  ],
  "currency_code": "PGK"
}

The server must:

1. Validate products.
2. Validate prices and permitted overrides.
3. Calculate line totals.
4. Calculate discounts and taxes.
5. Validate stock policy.
6. Create sale records.
7. Create appropriate inventory movements.
8. Create financial postings when the sale is posted.
9. Record audit events.

The client must not be trusted to calculate authoritative totals.

## 19.3 Retrieve Sale

GET /api/v1/sales/{sale_id}/

## 19.4 Complete Sale

POST /api/v1/sales/{sale_id}/complete/

## 19.5 Cancel Sale

POST /api/v1/sales/{sale_id}/cancel/

Cancellation rules depend on whether the sale has been posted or paid.

## 19.6 Refund

POST /api/v1/sales/{sale_id}/refunds/

Request:

{
  "amount": "10.00",
  "reason": "Returned item"
}

Refunds must follow configured approval and financial correction rules.

---

# 20. PAYMENT API

## 20.1 Record Payment

POST /api/v1/payments/

Request:

{
  "sale_id": "uuid",
  "payment_method": "cash",
  "amount": "20.00",
  "currency_code": "PGK"
}

## 20.2 Payment Details

GET /api/v1/payments/{payment_id}/

## 20.3 Payment History

GET /api/v1/payments/

## 20.4 Reverse Payment

POST /api/v1/payments/{payment_id}/reverse/

Reversals must be controlled and audited.

## 20.5 Idempotency

Payment creation must support idempotency keys.

Example header:

Idempotency-Key: unique-operation-uuid

Repeated requests with the same key must not create duplicate payments.

---

# 21. ORDER MANAGEMENT API

## 21.1 Orders

GET    /api/v1/orders/
POST   /api/v1/orders/
GET    /api/v1/orders/{order_id}/
PATCH  /api/v1/orders/{order_id}/

## 21.2 Order Items

POST /api/v1/orders/{order_id}/items/

## 21.3 Order Status

POST /api/v1/orders/{order_id}/transition/

Request:

{
  "new_status": "in_progress",
  "notes": "Work has started."
}

The server validates the transition against the order workflow.

## 21.4 Order History

GET /api/v1/orders/{order_id}/history/

## 21.5 Fulfilment

POST /api/v1/orders/{order_id}/fulfilment/

---

# 22. PRINTING MANAGEMENT API

## 22.1 Printing Jobs

GET    /api/v1/printing/jobs/
POST   /api/v1/printing/jobs/
GET    /api/v1/printing/jobs/{job_id}/
PATCH  /api/v1/printing/jobs/{job_id}/

## 22.2 Job Creation

POST /api/v1/printing/jobs/

Request:

{
  "customer_id": "uuid",
  "job_title": "School document printing",
  "job_description": "Print supplied documents",
  "priority": "normal",
  "specifications": {
    "paper_size": "A4",
    "colour_mode": "black_and_white",
    "orientation": "portrait",
    "copies": 5
  }
}

## 22.3 Job Assignment

POST /api/v1/printing/jobs/{job_id}/assign/

Request:

{
  "assigned_to_id": "uuid"
}

## 22.4 Job Status

POST /api/v1/printing/jobs/{job_id}/transition/

Request:

{
  "new_status": "in_production",
  "notes": "Production started."
}

## 22.5 Job Quotation

POST /api/v1/printing/jobs/{job_id}/quotations/

## 22.6 Approve Quotation

POST /api/v1/printing/quotations/{quotation_id}/approve/

## 22.7 Quality Check

POST /api/v1/printing/jobs/{job_id}/quality-checks/

## 22.8 Complete Job

POST /api/v1/printing/jobs/{job_id}/complete/

## 22.9 Printing Job Files

GET  /api/v1/printing/jobs/{job_id}/files/
POST /api/v1/printing/jobs/{job_id}/files/

File uploads must use controlled upload validation.

---

# 23. PROCUREMENT API

## 23.1 Purchase Requests

GET  /api/v1/procurement/requests/
POST /api/v1/procurement/requests/

## 23.2 Purchase Orders

GET    /api/v1/procurement/purchase-orders/
POST   /api/v1/procurement/purchase-orders/
GET    /api/v1/procurement/purchase-orders/{id}/
PATCH  /api/v1/procurement/purchase-orders/{id}/

## 23.3 Approve Purchase Order

POST /api/v1/procurement/purchase-orders/{id}/approve/

## 23.4 Receive Goods

POST /api/v1/procurement/goods-receipts/

The receiving operation must create inventory movements through the Inventory service.

---

# 24. FINANCE API

Finance endpoints require particularly strict permissions.

## 24.1 Financial Overview

GET /api/v1/finance/overview/

## 24.2 Chart of Accounts

GET  /api/v1/finance/accounts/
POST /api/v1/finance/accounts/

## 24.3 Expenses

GET  /api/v1/finance/expenses/
POST /api/v1/finance/expenses/

## 24.4 Journal Entries

GET /api/v1/finance/journals/
GET /api/v1/finance/journals/{journal_id}/
POST /api/v1/finance/journals/

## 24.5 Post Journal

POST /api/v1/finance/journals/{journal_id}/post/

Before posting, the server verifies:

- Journal lines exist.
- Debits equal credits.
- Accounts are valid.
- Currency is consistent.
- Financial period is open.
- Posting authority exists.
- Source transaction is valid.

## 24.6 Financial Reports

GET /api/v1/finance/reports/profit-and-loss/
GET /api/v1/finance/reports/balance-sheet/
GET /api/v1/finance/reports/cash-summary/

## 24.7 Customer Receivables

GET /api/v1/finance/receivables/

## 24.8 Supplier Payables

GET /api/v1/finance/payables/

Financial reports must use authoritative posted records and clearly identify their reporting period and assumptions.

---

# 25. ADMINISTRATION API

## 25.1 Tasks

GET    /api/v1/administration/tasks/
POST   /api/v1/administration/tasks/
GET    /api/v1/administration/tasks/{id}/
PATCH  /api/v1/administration/tasks/{id}/

## 25.2 Assign Task

POST /api/v1/administration/tasks/{id}/assign/

## 25.3 Complete Task

POST /api/v1/administration/tasks/{id}/complete/

## 25.4 Checklists

GET  /api/v1/administration/checklists/
POST /api/v1/administration/checklists/

---

# 26. NOTIFICATION API

## 26.1 List Notifications

GET /api/v1/notifications/

## 26.2 Mark as Read

POST /api/v1/notifications/{id}/read/

## 26.3 Mark All as Read

POST /api/v1/notifications/read-all/

Notifications are user-facing signals, not authoritative business records.

---

# 27. DOCUMENT AND FILE API

## 27.1 Upload

POST /api/v1/documents/upload/

## 27.2 List Documents

GET /api/v1/documents/

## 27.3 Document Details

GET /api/v1/documents/{document_id}/

## 27.4 Download

GET /api/v1/documents/{document_id}/download/

## 27.5 Delete

DELETE /api/v1/documents/{document_id}/

Deletion must respect retention, ownership and business record rules.

## 27.6 File Security

The API must validate:

- File size.
- File type.
- File extension.
- File content where practical.
- Storage location.
- User permission.

Uploaded files must not be automatically executed.

---

# 28. REPORTING API

## 28.1 Daily Sales

GET /api/v1/reports/daily-sales/

## 28.2 Inventory Summary

GET /api/v1/reports/inventory-summary/

## 28.3 Printing Jobs

GET /api/v1/reports/printing-jobs/

## 28.4 Cash Summary

GET /api/v1/reports/cash-summary/

## 28.5 Outstanding Customer Accounts

GET /api/v1/reports/customer-balances/

## 28.6 Report Parameters

Common parameters:

start_date
end_date
branch_id
currency_code
format

Reports must enforce business and branch access permissions.

---

# 29. AUDIT API

## 29.1 Audit Event List

GET /api/v1/audit/events/

## 29.2 Audit Event Details

GET /api/v1/audit/events/{event_id}/

Access is restricted to authorised users.

Audit records must not be editable through ordinary user endpoints.

---

# 30. CONFIGURATION API

## 30.1 Business Settings

GET   /api/v1/configuration/business/
PATCH /api/v1/configuration/business/

## 30.2 POS Settings

GET   /api/v1/configuration/pos/
PATCH /api/v1/configuration/pos/

## 30.3 Printing Settings

GET   /api/v1/configuration/printing/
PATCH /api/v1/configuration/printing/

## 30.4 User Preferences

GET   /api/v1/configuration/preferences/
PATCH /api/v1/configuration/preferences/

Configuration changes must be validated and audited where significant.

---

# 31. BACKGROUND TASK API

Some operations may take longer than a normal API request.

Examples:

- Large report generation.
- File processing.
- OCR.
- Document conversion.
- Large exports.
- Backup operations.

## 31.1 Create Task

POST /api/v1/tasks/

## 31.2 Retrieve Task

GET /api/v1/tasks/{task_id}/

## 31.3 Cancel Task

POST /api/v1/tasks/{task_id}/cancel/

## 31.4 Task Response

{
  "success": true,
  "data": {
    "task_id": "uuid",
    "status": "queued"
  }
}

The API must distinguish between an accepted background task and a completed operation.

---

# 32. EVENT AND INTEGRATION ARCHITECTURE

## 32.1 Internal Events

Business services should publish events after successful transactions.

Examples:

sale.completed
payment.received
inventory.stock_changed
order.created
printing_job.completed
purchase_order.received

## 32.2 Event Processing

Use a persistent event outbox for reliable event delivery.

## 32.3 Event Consumers

Potential consumers:

- Inventory.
- Finance.
- Notifications.
- Reporting.
- Audit.
- DIP.
- DAIS.

## 32.4 Event Reliability

Events must support:

- Unique identifiers.
- Idempotent processing.
- Retry.
- Failure recording.
- Correlation identifiers.
- Controlled replay.

## 32.5 External Integrations

External integrations must use approved API boundaries.

They must not receive unrestricted database access.

## 32.6 Versioning

Event schemas must be versioned independently where necessary.

---

# 33. API SECURITY

## 33.1 Transport Security

HTTPS is mandatory for networked production deployments.

## 33.2 Authentication

Protected endpoints require valid authentication.

## 33.3 Authorisation

Every operation must enforce server-side permissions.

## 33.4 Business Isolation

Every business-scoped query must be restricted to authorised business context.

## 33.5 Input Validation

All incoming data must be validated.

## 33.6 Rate Limiting

Apply limits to:

- Login.
- Password recovery.
- Expensive reports.
- Public endpoints.
- File uploads.
- External integrations.

## 33.7 Secrets

Never expose:

- Passwords.
- API secrets.
- Refresh tokens.
- Private signing keys.
- Database credentials.

## 33.8 AI Access

AI components must call approved services.

They must not bypass normal permissions or execute arbitrary database queries.

## 33.9 Audit

Sensitive API operations must produce audit records.

---

# 34. OFFLINE OPERATION

Doku V1 is designed to work locally.

The initial single-computer deployment uses a local Django backend and local database.

The desktop client communicates with that local backend.

## 34.1 Local Operation

The local application must not require internet access for core business operations.

## 34.2 Future Multi-Computer Operation

When multiple computers are introduced, the business may use a local server accessible over its network.

## 34.3 Synchronisation

Future cloud synchronisation must use explicit APIs and versioned events.

## 34.4 Conflict Handling

Financial and inventory conflicts must not be resolved by blindly choosing the latest timestamp.

Use domain-specific reconciliation.

## 34.5 Pending Operations

Offline clients must distinguish between:

- Saved locally.
- Submitted.
- Accepted by server.
- Completed.
- Failed.
- Awaiting reconciliation.

The interface must not display an operation as completed before authoritative confirmation.

---

# 35. API PERFORMANCE

## 35.1 Pagination

List endpoints must support pagination.

## 35.2 Filtering

Support controlled query parameters.

## 35.3 Search

Search must be scoped to the authorised business.

## 35.4 Query Efficiency

Use appropriate database indexes and avoid unnecessary repeated queries.

## 35.5 Response Size

Do not return large documents or unnecessary nested records in ordinary list responses.

## 35.6 Timeouts

Long-running tasks must use background processing rather than holding an HTTP request open indefinitely.

---

# 36. API VERSIONING

Version 1 uses:

/api/v1/

Breaking changes require a new API version or a controlled compatibility strategy.

Non-breaking additions should preserve existing client behaviour.

## 36.1 Compatibility

Desktop clients must be able to identify the API version they are communicating with.

## 36.2 Deprecation

Deprecated endpoints require:

- Documentation.
- Replacement endpoint.
- Deprecation notice.
- Migration period where practical.

---

# 37. API DOCUMENTATION

The project must maintain machine-readable OpenAPI documentation.

Documentation should include:

- Endpoint.
- HTTP method.
- Description.
- Authentication requirements.
- Required permissions.
- Path parameters.
- Query parameters.
- Request schema.
- Response schema.
- Error responses.
- Example requests.
- Example responses.

The API schema must be generated from the implemented API wherever practical.

This specification is the design reference, not a substitute for validating the final OpenAPI schema.

---

# 38. API TESTING

Required tests include:

1. Authentication.
2. Token/session expiry.
3. Permission enforcement.
4. Business isolation.
5. Branch access.
6. Request validation.
7. Response consistency.
8. Customer operations.
9. Product operations.
10. Inventory movements.
11. Sales transactions.
12. Payment idempotency.
13. Printing workflows.
14. Procurement workflows.
15. Financial posting.
16. Journal balancing.
17. Audit recording.
18. File upload security.
19. Background task processing.
20. API version compatibility.

## 38.1 Security Testing

Test attempts to:

- Access another business's records.
- Use another user's resource identifiers.
- Bypass approval requirements.
- Post unbalanced journals.
- Create duplicate payments.
- Modify posted financial records.
- Submit invalid workflow transitions.

---

# 39. API IMPLEMENTATION SEQUENCE

Phase 1:
API foundation, routing, authentication and error handling.

Phase 2:
Identity, organisation and permissions.

Phase 3:
Customers, products, services and suppliers.

Phase 4:
Inventory APIs.

Phase 5:
Sales, POS and payments.

Phase 6:
Orders and printing.

Phase 7:
Finance and reporting.

Phase 8:
Administration, notifications and documents.

Phase 9:
Events, background tasks and integration foundations.

Phase 10:
Security testing, performance testing and documentation.

---

# 40. API ACCEPTANCE CRITERIA

The API foundation is acceptable when:

- API routes follow consistent naming.
- Authentication works.
- Server-side permissions are enforced.
- Business isolation is tested.
- Request and response structures are documented.
- Validation errors are consistent.
- Financial operations are protected.
- Inventory changes use controlled services.
- Payment operations are idempotent.
- Long-running operations use background tasks.
- API documentation is generated.
- Automated tests cover critical operations.

---

# 41. FUTURE API EXPANSION

The API architecture must support future capabilities without requiring a complete redesign.

Potential future API domains:

- Creative Studio.
- Marketing.
- Website Presence Studio.
- Fleet and Logistics.
- Device Management.
- Security Centre.
- Live Video Communication.
- Doku Intelligence Platform.
- Doku Agent Studio.
- Doku Autonomous Intelligence System.
- Component Marketplace.
- Developer SDK.
- Multi-branch management.
- Enterprise administration.

These domains are not all part of Version 1 implementation.

---

# 42. FINAL API ARCHITECTURE

Doku Version 1 will use a versioned REST API built with Django REST Framework.

The API will provide a controlled interface between the KivyMD desktop application and the Django business services.

The API will enforce authentication, permissions, business isolation and validation.

Business rules will remain in backend services rather than being duplicated in the interface.

Financial and inventory operations will use controlled transactional workflows.

Persistent events will support reliable internal communication and future integrations.

The API will be designed for local-first operation while preserving compatibility with future web, mobile and cloud deployments.

**The Doku API is the communication contract that allows the entire Doku ecosystem to operate as one coordinated platform.**

---

END OF DOCUMENT

DOKUAI
DOKU V1 API SPECIFICATION
