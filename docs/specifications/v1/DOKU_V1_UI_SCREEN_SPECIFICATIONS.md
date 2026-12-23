
# DOKU V1
# UI SCREEN SPECIFICATIONS

Version: 1.0
Status: Baseline Specification
Company: DokuAI
Product: Doku
Release: V1.0
Interface: Local browser web client (V1); KivyMD desktop port (paused)
Backend: Local Django REST API

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. Purpose and Scope
3. Screen Design Standards
4. Global Application Layout
5. Authentication Screens
6. Initial Business Setup Screens
7. Command Centre
8. Point of Sale Screens
9. Inventory Screens
10. Product Catalogue Screens
11. Customer Management Screens
12. Printing and Order Management Screens
13. Procurement Screens
14. Finance Screens
15. Reporting Screens
16. Creative Studio Screens
17. Administration Screens
18. Backup and Recovery Screens
19. Doku Assistant Interface
20. Shared Interface Components
21. Screen States and Behaviour
22. Responsive Layout Requirements
23. Screen Navigation Relationships
24. KivyMD Implementation Guidelines
25. UI Acceptance Criteria
26. V1 Screen Delivery Priorities
27. Future Screen Expansion
28. Final Screen Architecture

---

# 1. INTRODUCTION

Doku V1 requires a consistent desktop interface that allows business owners and employees to perform everyday business operations.

The application must not feel like a collection of independent forms.

Each screen must belong to a consistent visual and interaction system.

This specification defines the structure, content, controls, actions and behaviour of each major screen.

The document is intended to guide:

- UI design.
- KivyMD implementation.
- Screen development.
- Component reuse.
- Navigation integration.
- Functional testing.
- User acceptance testing.

---

# 2. PURPOSE AND SCOPE

## 2.1 Purpose

This specification defines the actual user-facing screens required for Doku V1.

Each screen description identifies:

1. Screen purpose.
2. Main layout.
3. Information displayed.
4. Input fields.
5. Available actions.
6. Navigation relationships.
7. Permission requirements.
8. Loading, empty and error states.
9. Acceptance requirements.

## 2.2 V1 Deployment

The initial target is a single-computer desktop application.

The interface must support:

- Resizable application windows.
- Mouse interaction.
- Keyboard interaction.
- Vertical and horizontal scrolling where appropriate.
- Clear information hierarchy.
- Consistent navigation.
- Reusable UI components.

## 2.3 Design Philosophy

Doku should feel like a modern business operating environment.

The interface should prioritise:

- Clarity.
- Practicality.
- Efficiency.
- Consistency.
- Readability.
- Operational awareness.
- Ease of learning.

The user should not need to understand the underlying technical architecture to operate the business.

---

# 3. SCREEN DESIGN STANDARDS

## 3.1 Shared Screen Structure

Most Doku screens should follow this structure:

SCREEN
|
+-- Screen Header
|     +-- Title
|     +-- Description
|     +-- Main Actions
|
+-- Search and Filters
|
+-- Main Content
|
+-- Secondary Information
|
+-- Status and Feedback

Not every screen requires every section.

The layout must adapt to the purpose of the screen.

## 3.2 Screen Header

A screen header should contain:

- Screen title.
- Optional description.
- Relevant action buttons.
- Optional status information.

Example:

Product Catalogue

Manage your products and services.

[Search Products] [Import] [Add Product]

## 3.3 Main Actions

Primary actions should be visually prominent.

Examples:

- Add Product.
- New Sale.
- Receive Stock.
- Create Printing Job.
- Record Expense.

Secondary actions should not compete visually with the primary action.

## 3.4 Data Tables

Data tables should support:

- Column headings.
- Row selection.
- Sorting where relevant.
- Pagination.
- Empty states.
- Loading states.
- Contextual actions.

Tables must avoid displaying unnecessary columns.

## 3.5 Forms

Forms should:

- Group related fields.
- Clearly identify required fields.
- Provide useful validation messages.
- Preserve input when validation fails.
- Distinguish editable and read-only information.

## 3.6 Status Indicators

Use consistent statuses across the application.

Examples:

- Draft.
- Pending.
- Active.
- Completed.
- Cancelled.
- Failed.
- Approved.
- Rejected.

Colour must not be the only method used to communicate status.

## 3.7 Screen Dimensions

The interface should adapt to the available window size.

Initial design testing should include:

- 1366 × 768.
- 1600 × 900.
- 1920 × 1080.

These are design test resolutions, not minimum hardware requirements.

The application must avoid clipping essential controls at smaller supported sizes.

---

# 4. GLOBAL APPLICATION LAYOUT

## 4.1 Main Application Shell

The global shell remains visible while users navigate between modules.

Conceptual layout:

+--------------------------------------------------------------+
| DOKU | Business Context | Search | Notifications | User      |
+----------------------+---------------------------------------+
|                      |                                       |
| Navigation Panel     | Main Workspace                       |
|                      |                                       |
| Command Centre       |                                       |
| Point of Sale        |                                       |
| Inventory            |                                       |
| Customers            |                                       |
| Printing & Orders    |                                       |
| Procurement          |                                       |
| Finance              |                                       |
| Reports              |                                       |
| Creative Studio      |                                       |
| Administration       |                                       |
|                      |                                       |
+----------------------+---------------------------------------+
| System Status | Local Service | Connection | Version         |
+--------------------------------------------------------------+

## 4.2 Navigation Panel

Required elements:

- Doku logo or wordmark.
- Command Centre.
- Business modules.
- Administration.
- Settings.
- Navigation collapse control.

The active module must be identifiable.

## 4.3 Command Bar

Required elements:

- Current screen title or breadcrumb.
- Global search entry.
- Notification access.
- User menu.
- Business identity/context.

## 4.4 Main Workspace

The main workspace hosts the selected screen.

It should support:

- Screen loading.
- Screen transitions.
- Navigation history.
- Context preservation.
- Consistent screen margins.

## 4.5 Bottom Status Area

The status area should communicate:

- Local backend status.
- Database/service status where appropriate.
- Internet status.
- Application version.

Internet disconnection must not automatically be presented as a failure of local business operations.

---

# 5. AUTHENTICATION SCREENS

## 5.1 Login Screen

Screen ID: AUTH-01

Purpose:

Authenticate a user before granting access to protected business functions.

Layout:

+------------------------------------------+
|                                          |
|                  DOKU                    |
|       Your Business Operating System     |
|                                          |
|              Welcome Back                |
|                                          |
|              Username                    |
|              [________________]          |
|                                          |
|              Password                    |
|              [________________]          |
|                                          |
|              [ Sign In ]                 |
|                                          |
|              Forgot Password?            |
|                                          |
+------------------------------------------+

Fields:

- Username or configured login identifier.
- Password.

Actions:

- Sign In.
- Show or hide password.
- Password recovery where configured.

States:

- Idle.
- Authenticating.
- Invalid credentials.
- Account inactive.
- Backend unavailable.
- Authentication successful.

Security:

- Never display passwords in logs.
- Do not reveal whether a specific account exists through detailed login errors.
- Protect authentication sessions.

## 5.2 Session Lock Screen

Screen ID: AUTH-02

Purpose:

Protect an active session when the user leaves the workstation.

Elements:

- Business identity.
- Current user.
- Password or approved reauthentication input.
- Unlock action.
- Switch user action where supported.

The screen must not expose sensitive business information while locked.

---

# 6. INITIAL BUSINESS SETUP SCREENS

## 6.1 Setup Welcome

Screen ID: SETUP-01

Purpose:

Introduce the initial Doku configuration process.

Elements:

- Doku introduction.
- Setup progress indicator.
- Estimated setup stages.
- Begin Setup action.

## 6.2 Business Information

Screen ID: SETUP-02

Fields:

- Business name.
- Business type.
- Address.
- Phone.
- Email.
- Country.
- Time zone.
- Currency.

Actions:

- Continue.
- Back.
- Save progress.

## 6.3 Business Profile Selection

Screen ID: SETUP-03

Available initial profiles:

- Stationery and Printing.
- General Retail.
- Trade Store.
- Other / Custom.

The initial release should provide the Stationery and Printing profile as the primary configuration.

## 6.4 Owner Account Setup

Screen ID: SETUP-04

Fields:

- Owner's display name.
- Username.
- Password.
- Password confirmation.

The system creates the initial business owner account.

## 6.5 Receipt Configuration

Screen ID: SETUP-05

Fields:

- Receipt business name.
- Contact details.
- Address.
- Receipt footer.
- Default receipt settings.

## 6.6 Setup Review

Screen ID: SETUP-06

Display a summary of entered information.

Actions:

- Edit section.
- Complete Setup.

After successful completion, open the Command Centre.

---

# 7. COMMAND CENTRE

Screen ID: DASH-01

Purpose:

Provide a central overview of business activity.

The Command Centre is the user's primary landing screen after login.

## 7.1 Layout

+--------------------------------------------------------------+
| Command Centre                              [Refresh]         |
| Your business at a glance                                    |
+--------------------------------------------------------------+
| Today's Sales | Transactions | Expenses | Outstanding        |
+--------------------------------------------------------------+
|                                                              |
| Sales Overview                    Operational Attention      |
| +----------------------------+    +-----------------------+  |
| | Sales chart                |    | Low stock             |  |
| |                            |    | Jobs awaiting pickup  |  |
| |                            |    | Pending approvals     |  |
| +----------------------------+    +-----------------------+  |
|                                                              |
+--------------------------------------------------------------+
| Recent Sales                    Recent Business Activity     |
| +----------------------------+  +-------------------------+ |
| | Transaction list           |  | Activity list           | |
| +----------------------------+  +-------------------------+ |
+--------------------------------------------------------------+

## 7.2 Business Summary Cards

Cards:

1. Today's Sales.
2. Sales Transactions.
3. Today's Expenses.
4. Outstanding Customer Balances.

Each card should display:

- Main value.
- Relevant label.
- Reporting period.
- Optional comparison to a previous period.

Values must come from authoritative business data.

## 7.3 Sales Overview

Display:

- Sales trend.
- Selected date range.
- Optional sales breakdown.

The chart must not imply that incomplete data is complete.

## 7.4 Operational Attention

Display:

- Low-stock products.
- Printing jobs in progress.
- Jobs awaiting collection.
- Pending approvals.
- Important system alerts.

Each item should link to its relevant module or record.

## 7.5 Recent Sales

Columns:

- Receipt number.
- Time.
- Customer.
- Total.
- Payment method.
- Status.

## 7.6 Recent Activity

Display important recent events.

Examples:

- Stock received.
- Sale completed.
- Expense recorded.
- Printing job updated.

## 7.7 Dashboard Behaviour

The dashboard should support:

- Refresh.
- Date selection where applicable.
- Role-aware information.
- Navigation into relevant records.

A dashboard card must not grant authority to perform an operation that the user cannot otherwise perform.

---

# 8. POINT OF SALE SCREENS

## 8.1 POS Terminal

Screen ID: POS-01

Purpose:

Provide a fast interface for processing customer sales.

This is one of the most important V1 screens.

### Layout

+----------------------------------------------------------------+
| POINT OF SALE                               [Sales History]     |
+--------------------------------+-------------------------------+
| Product Search                | Current Sale                  |
| [________________________]    |                               |
|                                | Customer                      |
| Product Results                | [Walk-in Customer       v]    |
|                                |                               |
| [Product A] [Add]              | Item          Qty     Total   |
| [Product B] [Add]              | Product A      2      20.00   |
| [Product C] [Add]              | Product B      1      15.00   |
|                                |                               |
|                                | ----------------------------- |
|                                | Subtotal              35.00  |
|                                | Discount               0.00  |
|                                | TOTAL                 35.00  |
|                                |                               |
|                                | [Clear Cart] [Proceed]        |
+--------------------------------+-------------------------------+

### Left Panel

Elements:

- Product search.
- Product category filters.
- Product result list.
- Product price.
- Stock availability where relevant.
- Add-to-cart action.

### Right Panel

Elements:

- Customer selector.
- Cart items.
- Quantity controls.
- Remove item action.
- Subtotal.
- Discount.
- Total.
- Clear cart.
- Proceed to payment.

### Cart Behaviour

When a product is added:

- Validate product availability.
- Add the item to the cart.
- Update the displayed total.
- Allow permitted quantity changes.

The displayed cart is a draft until the sale is successfully completed.

## 8.2 POS Payment Screen

Screen ID: POS-02

Purpose:

Review and complete payment.

Elements:

- Sale reference or draft identifier.
- Item summary.
- Subtotal.
- Discounts.
- Final total.
- Payment method.
- Amount received.
- Change.
- Customer account option where authorised.

Actions:

- Back to Sale.
- Confirm Payment.
- Cancel.

The final action should be labelled clearly, for example:

[Complete Sale]

The backend validates and commits the transaction.

## 8.3 Sale Completion Screen

Screen ID: POS-03

Display:

- Successful transaction status.
- Receipt number.
- Transaction total.
- Payment details.
- Change.
- Customer information where applicable.

Actions:

- Print Receipt.
- View Sale.
- New Sale.

The screen must distinguish a completed transaction from a failed transaction.

## 8.4 Sales History

Screen ID: POS-04

Table columns:

- Receipt number.
- Date.
- Customer.
- Total.
- Payment method.
- Cashier.
- Status.

Filters:

- Date range.
- Customer.
- Payment method.
- Transaction status.

Actions:

- View Sale.
- Print Receipt.
- Initiate Return or Refund, if authorised.

## 8.5 Return and Refund Screen

Screen ID: POS-05

Elements:

- Original receipt reference.
- Original transaction details.
- Items eligible for return.
- Return quantities.
- Return reason.
- Refund amount.
- Approval status.

Actions:

- Submit Return.
- Request Approval.
- Confirm Refund, where authorised.

The system must preserve the original sale and record the reversal separately.

## 8.6 Cash Session Screen

Screen ID: POS-06

Display:

- Session identifier.
- User.
- Opening cash.
- Cash received.
- Cash refunds.
- Cash withdrawals.
- Expected closing amount.
- Actual closing amount.
- Variance.

Actions:

- Open Session.
- Close Session.
- View Session History.

---

# 9. INVENTORY SCREENS

## 9.1 Inventory Overview

Screen ID: INV-01

Purpose:

Provide a summary of current inventory conditions.

Display cards:

- Total tracked products.
- Low-stock products.
- Out-of-stock products.
- Stock valuation where available.
- Recent stock movements.

Sections:

- Low-stock attention list.
- Recent receiving.
- Recent adjustments.
- Product movement summary.

## 9.2 Product Catalogue

Screen ID: INV-02

Layout:

+--------------------------------------------------------------+
| Product Catalogue                         [Add Product]       |
+--------------------------------------------------------------+
| Search Products [________________] [Category v] [Status v]    |
+--------------------------------------------------------------+
| Code   | Product Name | Category | Price | Stock | Status     |
|--------|--------------|----------|-------|-------|------------|
| P001   | Exercise Book| Books    | 5.00  | 120   | Active     |
| P002   | Blue Pen     | Pens     | 2.00  | 80    | Active     |
| P003   | A4 Paper     | Paper    | 0.50  | 15    | Low Stock  |
+--------------------------------------------------------------+

Actions:

- Add Product.
- Open Product.
- Edit Product.
- Deactivate Product.
- Export where authorised.

## 9.3 Add Product Screen

Screen ID: INV-03

Fields:

General Information:

- Product name.
- SKU/product code.
- Barcode.
- Category.
- Description.

Pricing:

- Cost price.
- Selling price.

Inventory:

- Track stock toggle.
- Opening stock quantity.
- Reorder level.
- Unit of measurement.

Other:

- Product image.
- Active status.

Actions:

- Save Product.
- Cancel.

The form should distinguish required fields from optional fields.

## 9.4 Product Details Screen

Screen ID: INV-04

Sections:

- Product information.
- Pricing.
- Stock position.
- Stock movement history.
- Related transactions.

Actions:

- Edit Product.
- Adjust Stock.
- Receive Stock.
- Deactivate Product.

Historical sales prices must remain unchanged when current product pricing is edited.

## 9.5 Stock Receiving Screen

Screen ID: INV-05

Fields:

- Supplier.
- Purchase order reference.
- Receipt date.
- Products.
- Ordered quantity.
- Received quantity.
- Accepted quantity.
- Damaged quantity.
- Unit cost.
- Notes.

The interface should allow the operator to enter multiple received products.

Actions:

- Save Draft.
- Review Receipt.
- Confirm Receipt.

## 9.6 Stock Adjustment Screen

Screen ID: INV-06

Fields:

- Product.
- Current quantity.
- New quantity or adjustment quantity.
- Adjustment reason.
- Notes.

Actions:

- Submit Adjustment.
- Request Approval where necessary.

## 9.7 Stock Movement Screen

Screen ID: INV-07

Columns:

- Date.
- Product.
- Movement type.
- Quantity change.
- Reference.
- User.

Filters:

- Product.
- Movement type.
- Date range.

## 9.8 Stocktaking Screen

Screen ID: INV-08

Elements:

- Product list.
- System quantity.
- Counted quantity.
- Difference.
- Notes.

The system must not apply stock differences until the stocktake is reviewed and confirmed.

---

# 10. PRODUCT CATALOGUE SCREENS

Product management is an inventory sub-area but should remain reusable across POS, procurement and reporting.

## 10.1 Product Categories

Screen ID: PRD-01

Elements:

- Category list.
- Category name.
- Description.
- Product count.
- Active status.

Actions:

- Add Category.
- Edit Category.
- Deactivate Category.

## 10.2 Service Catalogue

Screen ID: PRD-02

Purpose:

Manage non-stock-tracked business services.

Fields:

- Service name.
- Service code.
- Category.
- Description.
- Unit.
- Selling price.
- Active status.

Examples:

- Black-and-white printing.
- Colour printing.
- Photocopying.
- Scanning.
- Document typing.

Actions:

- Add Service.
- Edit Service.
- Deactivate Service.

Services must be selectable from POS and printing order screens.

---

# 11. CUSTOMER MANAGEMENT SCREENS

## 11.1 Customer List

Screen ID: CRM-01

Columns:

- Customer name.
- Phone.
- Customer type.
- Outstanding balance.
- Last transaction.
- Status.

Actions:

- Add Customer.
- View Customer.
- Search.
- Filter.

## 11.2 Add Customer

Screen ID: CRM-02

Fields:

- Full name.
- Phone.
- Email.
- Address.
- Customer type.
- Notes.

Actions:

- Save.
- Cancel.

## 11.3 Customer Details

Screen ID: CRM-03

Sections:

1. Customer Information.
2. Account Summary.
3. Sales History.
4. Printing Orders.
5. Payments.
6. Notes.

Display:

- Total purchases.
- Outstanding balance.
- Recent transactions.

Actions:

- Edit Customer.
- New Sale.
- New Printing Job.
- Record Payment.

## 11.4 Customer Account Screen

Screen ID: CRM-04

Display:

- Opening balance where applicable.
- Credit sales.
- Payments.
- Adjustments.
- Current balance.

The balance must be calculated from recorded transactions.

## 11.5 Customer Payment Screen

Screen ID: CRM-05

Fields:

- Customer.
- Outstanding balance.
- Payment amount.
- Payment method.
- Payment reference.
- Allocation.

Actions:

- Review.
- Confirm Payment.

---

# 12. PRINTING AND ORDER MANAGEMENT SCREENS

## 12.1 Printing Overview

Screen ID: PRN-01

Display:

- Jobs received today.
- Jobs in production.
- Jobs awaiting approval.
- Jobs ready for collection.
- Completed jobs.

Sections:

- Production queue.
- Urgent jobs.
- Recent job activity.

## 12.2 Printing Job Queue

Screen ID: PRN-02

Columns:

- Job number.
- Customer.
- Job description.
- Received date.
- Required date.
- Current status.
- Assigned operator.

Filters:

- Status.
- Date.
- Customer.
- Assigned operator.

Actions:

- Open Job.
- Update Status.
- Create New Job.

## 12.3 New Printing Job

Screen ID: PRN-03

Sections:

Customer:

- Existing customer.
- New customer option.

Job Information:

- Job description.
- Service type.
- Quantity.
- Paper size where relevant.
- Colour mode where relevant.
- Copy count.
- Other production specifications.

Pricing:

- Estimated price.
- Discount where authorised.
- Quotation option.

Instructions:

- Customer instructions.
- Production notes.
- Required completion date.

Actions:

- Save Job.
- Create Quotation.
- Confirm Job where authorised.

## 12.4 Printing Job Details

Screen ID: PRN-04

Sections:

1. Job Summary.
2. Customer Information.
3. Requested Services.
4. Production Specifications.
5. Quotation and Pricing.
6. Payment Status.
7. Production History.
8. Files and Attachments.

Actions depend on current status and user permissions.

Examples:

- Edit Draft.
- Confirm Job.
- Add Production Note.
- Start Production.
- Complete Quality Check.
- Mark Ready for Collection.
- Record Collection.
- Cancel Job.

## 12.5 Production Screen

Screen ID: PRN-05

Purpose:

Give printing operators a focused production interface.

Display:

- Active job.
- Production instructions.
- Specifications.
- Required quantities.
- Production notes.
- Status.

Actions:

- Start Production.
- Pause or mark as blocked where supported.
- Record Rework.
- Complete Production.
- Submit for Quality Check.

## 12.6 Jobs Awaiting Collection

Screen ID: PRN-06

Columns:

- Job number.
- Customer.
- Completion date.
- Total amount.
- Amount paid.
- Outstanding amount.
- Collection status.

Actions:

- View Job.
- Record Payment.
- Record Collection.

---

# 13. PROCUREMENT SCREENS

## 13.1 Supplier List

Screen ID: SUP-01

Columns:

- Supplier name.
- Contact.
- Phone.
- Outstanding balance.
- Status.

Actions:

- Add Supplier.
- View Supplier.
- Search.

## 13.2 Supplier Details

Screen ID: SUP-02

Sections:

- Supplier information.
- Purchase history.
- Purchase orders.
- Goods received.
- Outstanding balances.
- Payments.

## 13.3 Add Supplier

Screen ID: SUP-03

Fields:

- Supplier name.
- Contact person.
- Phone.
- Email.
- Address.
- Notes.

## 13.4 Purchase Orders

Screen ID: PUR-01

Columns:

- Purchase order number.
- Supplier.
- Order date.
- Expected total.
- Received status.
- Approval status.

Actions:

- New Purchase Order.
- Open Order.
- Receive Goods.
- Cancel Order where authorised.

## 13.5 Create Purchase Order

Screen ID: PUR-02

Sections:

- Supplier.
- Products.
- Quantities.
- Unit costs.
- Expected total.
- Delivery information.
- Notes.

Actions:

- Save Draft.
- Submit for Approval.
- Confirm Order where authorised.

Creating the purchase order must not change stock balances.

## 13.6 Goods Receiving

Screen ID: PUR-03

The receiving interface should link the supplier purchase order to the inventory receiving process.

Display:

- Ordered quantities.
- Previously received quantities.
- Current received quantities.
- Outstanding quantities.
- Discrepancies.

Actions:

- Record Goods Received.
- Review.
- Confirm Receipt.

---

# 14. FINANCE SCREENS

## 14.1 Finance Overview

Screen ID: FIN-01

Display cards:

- Cash position.
- Recorded income.
- Recorded expenses.
- Outstanding receivables.
- Outstanding payables.

Sections:

- Cash flow summary.
- Recent transactions.
- Expense categories.
- Customer balances.

All financial figures must be derived from authoritative financial records.

## 14.2 Cashbook

Screen ID: FIN-02

Columns:

- Date.
- Reference.
- Description.
- Money received.
- Money paid.
- Balance.
- Transaction category.

Actions:

- Record Income.
- Record Expense.
- View Transaction.

## 14.3 Expense List

Screen ID: FIN-03

Columns:

- Expense reference.
- Date.
- Description.
- Category.
- Amount.
- Status.
- Recorded by.

Actions:

- Add Expense.
- View Expense.
- Export where authorised.

## 14.4 Add Expense

Screen ID: FIN-04

Fields:

- Description.
- Category.
- Amount.
- Date.
- Payment method.
- Reference.
- Supporting document.

Actions:

- Save Draft.
- Submit.
- Post where authorised.

## 14.5 Receivables

Screen ID: FIN-05

Display:

- Customer.
- Outstanding balance.
- Last payment.
- Oldest outstanding transaction.
- Account status.

Actions:

- Open Customer.
- Record Payment.
- View Account History.

## 14.6 Payables

Screen ID: FIN-06

Display:

- Supplier.
- Outstanding balance.
- Last payment.
- Outstanding transaction details.

Actions:

- Open Supplier.
- Record Supplier Payment.

## 14.7 Accounting Overview

Screen ID: FIN-07

V1 should provide a basic accounting foundation.

Sections:

- Accounts.
- Journal entries.
- Financial periods.
- Trial balance where supported.
- Financial reports.

The interface must clearly distinguish posted entries from drafts.

## 14.8 Financial Reports

Screen ID: FIN-08

Initial reports:

- Income and expenditure summary.
- Cash summary.
- Receivables.
- Payables.
- Trial balance where supported.

Financial reports must communicate the selected reporting period and relevant data limitations.

---

# 15. REPORTING SCREENS

## 15.1 Reports Overview

Screen ID: REP-01

Display available report categories:

- Sales.
- Inventory.
- Finance.
- Printing.
- Business Activity.

## 15.2 Sales Report

Screen ID: REP-02

Controls:

- Start date.
- End date.
- Payment method.
- User.
- Transaction status.

Output:

- Total sales.
- Number of transactions.
- Sales breakdown.
- Transaction list.

## 15.3 Inventory Report

Screen ID: REP-03

Output:

- Current stock.
- Low-stock items.
- Out-of-stock items.
- Stock movement summary.
- Stock valuation where available.

## 15.4 Printing Report

Screen ID: REP-04

Output:

- Jobs received.
- Jobs completed.
- Jobs cancelled.
- Jobs awaiting collection.
- Revenue from printing services where supported.

## 15.5 Report Export

Screen ID: REP-05

Actions:

- Export PDF.
- Export CSV.
- Print where supported.

The export process must respect report permissions and provide an explicit success or failure result.

---

# 16. CREATIVE STUDIO SCREENS

Creative Studio V1 should provide a practical starting point for business document creation.

Advanced professional creative functionality is deferred.

## 16.1 Creative Studio Home

Screen ID: CRE-01

Display:

- Create Document.
- Open Existing Document.
- Templates.
- Recent Documents.

## 16.2 Document Editor

Screen ID: CRE-02

Main areas:

- Document toolbar.
- Editing canvas.
- Formatting controls.
- Page navigation.
- Save status.

Basic capabilities:

- Enter and edit text.
- Apply basic formatting.
- Insert supported images.
- Manage pages.
- Export PDF.

## 16.3 Template Library

Screen ID: CRE-03

Initial template categories:

- Business letters.
- Reports.
- Notices.
- Quotations.
- Applications.
- General documents.

## 16.4 Document Export

Screen ID: CRE-04

Display:

- Export format.
- Page settings.
- Destination.
- Export progress.
- Result.

V1 must support PDF export for the supported document workflow.

---

# 17. ADMINISTRATION SCREENS

## 17.1 Administration Overview

Screen ID: ADM-01

Display:

- Business information.
- User management.
- Roles and permissions.
- Configuration.
- Audit records.
- Backup and recovery.

## 17.2 User Management

Screen ID: ADM-02

Columns:

- User.
- Username.
- Assigned roles.
- Account status.
- Last login where available.

Actions:

- Create User.
- Edit User.
- Assign Roles.
- Deactivate User.

## 17.3 Create User

Screen ID: ADM-03

Fields:

- Display name.
- Username.
- Password setup.
- Assigned role.
- Account status.

## 17.4 Roles and Permissions

Screen ID: ADM-04

Display:

- Role name.
- Description.
- Permission groups.
- Assigned users.

Actions:

- Create Role.
- Edit Permissions.
- Assign Users.

Permission changes must require appropriate authority and must be audited.

## 17.5 Business Settings

Screen ID: ADM-05

Sections:

- Business profile.
- Contact information.
- Currency.
- Time zone.
- Receipt settings.
- Payment methods.
- Business preferences.

## 17.6 Audit Records

Screen ID: ADM-06

Columns:

- Timestamp.
- User or system actor.
- Action.
- Record type.
- Reference.
- Result.

Access must be restricted.

---

# 18. BACKUP AND RECOVERY SCREENS

## 18.1 Backup Overview

Screen ID: BKP-01

Display:

- Last successful backup.
- Backup location.
- Verification status.
- Backup history.
- Backup configuration.

Actions:

- Create Backup.
- Restore Backup.
- Open Backup Location where supported.

## 18.2 Create Backup

Screen ID: BKP-02

Display:

- Backup destination.
- Data included.
- Estimated operation status.
- Confirmation.

## 18.3 Restore Backup

Screen ID: BKP-03

Display:

- Selected backup.
- Backup date.
- Compatibility.
- Integrity verification.
- Current data warning.

Require explicit confirmation.

## 18.4 Backup History

Screen ID: BKP-04

Columns:

- Backup reference.
- Date.
- Size.
- Destination.
- Verification result.
- Status.

---

# 19. DOKU ASSISTANT INTERFACE

Screen ID: AI-01

Purpose:

Provide conversational help across the application.

## 19.1 Assistant Panel

The assistant may appear as a side panel within the global application shell.

Elements:

- Conversation history.
- Message input.
- Send action.
- Stop generation where supported.
- Context information.
- Suggested prompts.

## 19.2 Contextual Assistance

When opened from a particular screen, the assistant may receive permitted contextual information.

Examples:

From Inventory:

"Explain this product's stock position."

From Finance:

"Explain this cash summary."

From Printing:

"Help me prepare a quotation."

## 19.3 Action Preview

When an AI suggestion proposes a business operation, display:

- Proposed operation.
- Target record.
- Values to be changed.
- Expected result.
- Required approval.

## 19.4 AI Output

AI-generated information must be clearly distinguishable from verified business records.

AI must not silently alter financial, inventory or customer records.

---

# 20. SHARED INTERFACE COMPONENTS

The following components should be reusable across screens.

## 20.1 Data Table

Used for:

- Products.
- Customers.
- Suppliers.
- Sales.
- Orders.
- Expenses.
- Reports.

## 20.2 Search Field

Used for record search and selection.

## 20.3 Filter Bar

Provides screen-specific filtering.

## 20.4 Summary Card

Used for dashboard and operational summaries.

## 20.5 Status Badge

Displays a record's current state.

## 20.6 Form Section

Groups related input fields.

## 20.7 Confirmation Dialog

Used for consequential actions.

## 20.8 Notification Item

Displays activity and operational messages.

## 20.9 Record Detail Header

Displays:

- Record identifier.
- Main title.
- Current status.
- Available actions.

## 20.10 Loading and Empty State

Reusable components for loading, no-data and failure conditions.

All shared components must follow:

DOKU_V1_UI_COMPONENT_LIBRARY_AND_DESIGN_SYSTEM_SPECIFICATION.md

---

# 21. SCREEN STATES AND BEHAVIOUR

Every data-driven screen must account for appropriate operating states.

## 21.1 Loading

Display when data is being retrieved.

## 21.2 Loaded

Display the retrieved information.

## 21.3 Empty

Explain why no records are available.

## 21.4 Validation Error

Identify invalid fields and explain the required correction.

## 21.5 Permission Denied

Explain that the operation is restricted.

## 21.6 Backend Unavailable

Explain that the required local service is unavailable.

## 21.7 Operation Failed

Identify the failed action and provide an appropriate recovery path.

## 21.8 Operation Completed

Confirm successful completion and provide relevant next actions.

## 21.9 Offline

Distinguish internet unavailability from local application or database failure.

---

# 22. RESPONSIVE LAYOUT REQUIREMENTS

## 22.1 General

The application must adapt to supported window dimensions.

## 22.2 Navigation Panel

The navigation panel should support collapsing to create more workspace.

## 22.3 Data Tables

When horizontal space is limited:

- Prioritise important columns.
- Allow horizontal scrolling where appropriate.
- Keep essential actions accessible.

## 22.4 Forms

Forms should rearrange into appropriate vertical layouts when required.

## 22.5 POS

The POS must preserve access to the cart total and payment actions.

These controls should not disappear because the application window is resized.

## 22.6 Accessibility

The interface must support readable scaling and logical keyboard focus.

---

# 23. SCREEN NAVIGATION RELATIONSHIPS

The major screen relationships are:

Command Centre
    |
    +-- POS
    |     +-- Payment
    |     +-- Sale Completion
    |     +-- Sales History
    |     +-- Returns
    |
    +-- Inventory
    |     +-- Product Catalogue
    |     |     +-- Product Details
    |     |     +-- Edit Product
    |     +-- Stock Receiving
    |     +-- Stock Adjustment
    |     +-- Stocktaking
    |
    +-- Customers
    |     +-- Customer Details
    |     +-- Account History
    |     +-- Customer Payment
    |
    +-- Printing
    |     +-- Job Queue
    |     +-- New Job
    |     +-- Job Details
    |     +-- Production
    |     +-- Collection
    |
    +-- Procurement
    |     +-- Suppliers
    |     +-- Purchase Orders
    |     +-- Goods Receiving
    |
    +-- Finance
    |     +-- Cashbook
    |     +-- Expenses
    |     +-- Receivables
    |     +-- Payables
    |
    +-- Reports
    |
    +-- Creative Studio
    |
    +-- Administration
          +-- Users
          +-- Roles
          +-- Business Settings
          +-- Audit
          +-- Backup

Navigation must preserve relevant context when users move between related screens.

---

# 24. KIVYMD IMPLEMENTATION GUIDELINES

## 24.1 Screen Architecture

Screens should be implemented as modular UI units.

A screen should not independently implement:

- Authentication.
- Permission enforcement.
- Database access.
- Financial calculations.
- Inventory transaction logic.

These responsibilities belong to approved application and backend services.

## 24.2 Suggested Screen Package Structure

apps/
  desktop/
    modules/
      dashboard/
        screens/
          command_centre_screen.py
        components/
        services/

      pos/
        screens/
          pos_terminal_screen.py
          payment_screen.py
          sale_completion_screen.py
          sales_history_screen.py
        components/
        services/

      inventory/
        screens/
          inventory_overview_screen.py
          product_catalogue_screen.py
          product_details_screen.py
          stock_receiving_screen.py
          stock_adjustment_screen.py
        components/
        services/

      customers/
        screens/
        components/
        services/

      printing/
        screens/
        components/
        services/

      procurement/
        screens/
        components/
        services/

      finance/
        screens/
        components/
        services/

      reports/
        screens/
        components/
        services/

      creative/
        screens/
        components/
        services/

      administration/
        screens/
        components/
        services/

## 24.3 Screen Responsibilities

Each screen should be responsible for:

- Displaying relevant information.
- Collecting user input.
- Managing local presentation state.
- Invoking approved application services.
- Displaying results and errors.

It must not become the owner of business rules.

## 24.4 API Communication

Screens should use the central desktop API client.

The UI must not directly access the business database.

## 24.5 Reusable Components

Common components should be implemented in the shared UI package.

Suggested location:

packages/
  doku_ui/
    components/
    layouts/
    forms/
    tables/
    dialogs/
    feedback/
    themes/

## 24.6 Separation of Responsibilities

Recommended flow:

KivyMD Screen
    |
    v
Desktop Application Service
    |
    v
API Client
    |
    v
Django REST API
    |
    v
Backend Domain Service
    |
    v
Database

This preserves the architectural boundary between presentation and business logic.

---

# 25. UI ACCEPTANCE CRITERIA

## 25.1 Global Shell

- Navigation panel is consistent.
- Command bar is accessible.
- Active screen is identifiable.
- Application status is visible.
- Navigation does not crash the application.

## 25.2 Authentication

- Login works.
- Invalid credentials are handled.
- Session locking works where implemented.
- Protected screens require authentication.

## 25.3 Command Centre

- Dashboard loads.
- Summary values match business records.
- Operational alerts navigate correctly.
- User permissions are respected.

## 25.4 POS

- Products can be searched.
- Items can be added and removed.
- Totals update correctly.
- Payment screen displays the correct total.
- Successful sales produce confirmation.
- Failed sales are not displayed as completed.

## 25.5 Inventory

- Products can be created.
- Product details can be viewed.
- Stock receiving works.
- Stock adjustments are controlled.
- Stock movement history is available.

## 25.6 Customer Management

- Customers can be created.
- Customer details can be viewed.
- Sales history is available.
- Account balances are displayed accurately.
- Payments can be recorded by authorised users.

## 25.7 Printing

- Printing jobs can be created.
- Job details are accessible.
- Production status can be updated.
- Collection can be recorded.
- Failed printing operations are handled.

## 25.8 Finance

- Expenses can be recorded.
- Cashbook is accessible.
- Receivables and payables are displayed.
- Financial information is traceable.

## 25.9 Administration

- Users can be managed.
- Roles and permissions are accessible to authorised users.
- Business configuration is available.
- Audit records are protected.

## 25.10 Recovery

- Backup screens are available.
- Restore requires confirmation.
- Failed operations are communicated.
- The application preserves recoverable user input where practical.

---

# 26. V1 SCREEN DELIVERY PRIORITIES

Screens should be implemented in dependency order.

## Phase 1: Application Foundation

1. Login Screen.
2. Initial Setup Screens.
3. Global Application Shell.
4. Navigation Panel.
5. Command Centre.

## Phase 2: Core Business Data

6. Product Catalogue.
7. Add Product.
8. Product Details.
9. Product Categories.
10. Service Catalogue.
11. Customer List.
12. Add Customer.
13. Customer Details.

## Phase 3: Inventory

14. Inventory Overview.
15. Stock Receiving.
16. Stock Adjustments.
17. Stock Movements.
18. Stocktaking.

## Phase 4: Sales

19. POS Terminal.
20. Payment Screen.
21. Sale Completion.
22. Sales History.
23. Returns and Refunds.
24. Cash Session.

## Phase 5: Finance

25. Finance Overview.
26. Cashbook.
27. Expense List.
28. Add Expense.
29. Receivables.
30. Payables.
31. Accounting Overview.

## Phase 6: Printing and Procurement

32. Printing Overview.
33. Printing Job Queue.
34. New Printing Job.
35. Job Details.
36. Production Screen.
37. Collection Screen.
38. Supplier Management.
39. Purchase Orders.
40. Goods Receiving.

## Phase 7: Reports and Administration

41. Reports Overview.
42. Sales Reports.
43. Inventory Reports.
44. Printing Reports.
45. User Management.
46. Roles and Permissions.
47. Business Settings.
48. Audit Records.
49. Backup and Recovery.

## Phase 8: Creative and AI

50. Creative Studio Home.
51. Document Editor.
52. Template Library.
53. Document Export.
54. Doku Assistant.

This sequence is a delivery priority, not a requirement to build every screen before testing the preceding modules.

Each completed module should be tested as an integrated workflow.

---

# 27. FUTURE SCREEN EXPANSION

The following screens are recognised as future Doku capabilities.

## 27.1 Advanced Business Management

- Business Growth Advisor.
- Organisation Manager.
- Multi-Branch Management.
- Workforce Management.
- Advanced Business Intelligence.

## 27.2 Creative Studio

- Graphic Design Workspace.
- Advanced Photo Editing.
- Vector Design.
- Video Production.
- Live AI Creation Workspace.
- AI Action Timeline.

## 27.3 Intelligence

- Agent Studio.
- Doku Task Centre.
- DAIS Control Centre.
- Model Management.
- Intelligence Administration.

## 27.4 System Management

- Advanced Device Manager.
- System Guardian.
- File Intelligence.
- Peripheral Management.
- Advanced Security Centre.

## 27.5 Enterprise

- Fleet and Logistics Centre.
- Live Video Communication.
- CCTV Management.
- Multi-Branch Operations.
- Enterprise Administration.

These future screens should use the same shared Doku design system.

---

# 28. FINAL SCREEN ARCHITECTURE

Doku V1 will be delivered through a unified desktop application shell containing a collection of connected business screens.

Each screen must:

- Serve a clear business purpose.
- Follow the Doku design system.
- Use approved application services.
- Respect permissions.
- Preserve business data integrity.
- Provide clear user feedback.
- Support appropriate error recovery.
- Integrate with the central navigation architecture.

The interface must make everyday business operations understandable and efficient.

The Command Centre provides business awareness.

The operational screens enable users to perform work.

The administrative screens provide controlled configuration.

The Creative Studio supports document production.

The Doku Assistant provides optional intelligent assistance.

Together, these screens form the first practical user-facing implementation of the Doku business operating environment.

END OF DOCUMENT

DOKUAI
DOKU V1 UI SCREEN SPECIFICATIONS
