
# DOKU V1
# USER INTERFACE AND SCREEN SPECIFICATION

Version: 1.0
Company: DokuAI
Product: Doku
Document Type: User Interface and Screen Specification
Target Release: Doku Version 1.0
Primary Interface: Local Browser Web Client (V1); KivyMD desktop port (paused)

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. Interface Design Objectives
3. Design Principles
4. Application Structure
5. Global Application Shell
6. Application Startup and Authentication
7. Business Setup and Onboarding
8. Main Dashboard
9. Navigation and Workspace Management
10. Product Catalogue Screens
11. Inventory Screens
12. Customer Management Screens
13. Point of Sale Screens
14. Financial Management Screens
15. Order Management Screens
16. Printing Job Management Screens
17. Supplier and Procurement Screens
18. Reporting Screens
19. Creative Studio Screens
20. Doku Assistant Interface
21. Administration Screens
22. Notification and Activity Centre
23. Search Interface
24. Dialogs and Reusable Interface Components
25. Forms and Data Tables
26. Interface States and Feedback
27. Responsive Layout and Window Management
28. Visual Design System
29. Accessibility and Interaction
30. Security and Permission-Based Interfaces
31. Navigation Map
32. Screen Inventory
33. Implementation Priorities
34. Interface Acceptance Criteria

---

# 1. INTRODUCTION

## 1.1 Purpose

This document defines the user interface of Doku Version 1.

It describes the screens, layouts, controls, navigation patterns and interactions required to deliver the first operational release.

It is intended to guide:

- KivyMD desktop development.
- Interface architecture.
- UI component development.
- Navigation implementation.
- Form and table design.
- User interaction design.
- UI testing.
- Future interface expansion.

## 1.2 Scope

This document covers the desktop interface for the initial single-computer Doku installation.

It does not define every future Doku interface.

Advanced detachable components, multiple-monitor orchestration, mobile applications and full web interfaces are reserved for later releases.

## 1.3 Interface Philosophy

Doku must feel like a unified business operating environment.

Users should not feel as though they are opening unrelated applications whenever they move from inventory to sales, finance or printing.

The interface must provide consistent navigation and interaction across all business functions.

---

# 2. INTERFACE DESIGN OBJECTIVES

The V1 interface must achieve the following objectives.

## 2.1 Operational Clarity

Users must quickly understand:

- Where they are.
- Which business function they are using.
- What information is displayed.
- What actions they can perform.
- What requires approval.
- What action should happen next.

## 2.2 Ease of Use

Common activities must be straightforward.

Examples:

- Registering a product.
- Processing a sale.
- Recording an expense.
- Receiving stock.
- Registering a printing job.
- Finding a customer.
- Generating a report.

## 2.3 Consistency

Similar operations must use similar interface patterns.

For example, product, customer and supplier records should share consistent:

- Search behaviour.
- Table structure.
- Record details.
- Creation forms.
- Editing behaviour.
- Archive controls.

## 2.4 Progressive Complexity

Doku must expose essential functions first.

Advanced configuration should not overwhelm ordinary users.

## 2.5 Business Context

The interface must display the active business context.

V1 may operate with one business and one location, but the architecture must preserve the ability to introduce multiple branches and organisations later.

---

# 3. DESIGN PRINCIPLES

## 3.1 Unified Environment

All enabled modules must operate within one application shell.

## 3.2 Role-Aware Interface

Users should see functions relevant to their assigned permissions.

Hiding an interface control is not a substitute for backend permission enforcement.

## 3.3 User-Controlled Workspace

The interface should allow users to navigate between business workspaces without losing important operational context.

## 3.4 Clear Information Hierarchy

Every screen should distinguish:

1. Screen identity.
2. Primary information.
3. Important actions.
4. Supporting information.
5. Secondary actions.

## 3.5 Predictable Interaction

Buttons, menus, dialogs, forms and tables should behave consistently.

## 3.6 Recovery

Where possible, the interface must preserve user input and provide a clear path to recover from errors.

---

# 4. APPLICATION STRUCTURE

The Doku desktop application is divided into five primary interface regions.

1. Navigation Panel.
2. Command Bar.
3. Main Workspace.
4. Activity and Notification Centre.
5. Doku Assistant Access.

These regions form the global application shell.

The application shell must remain consistent while the main workspace changes according to the selected module.

---

# 5. GLOBAL APPLICATION SHELL

## 5.1 Main Window

The main application window contains:

- Application title and window controls.
- Navigation panel.
- Command bar.
- Main workspace.
- Activity access.
- Assistant access.
- Connection and system status.

## 5.2 Navigation Panel

The navigation panel provides access to major business functions.

Initial navigation groups:

### Overview
- Command Centre.
- Business Dashboard.

### Business Operations
- Point of Sale.
- Orders.
- Printing Jobs.
- Inventory.
- Products and Services.
- Customers.
- Suppliers.
- Procurement.

### Financial Management
- Finance Overview.
- Cashbook.
- Expenses.
- Receivables.
- Payables.
- Financial Reports.

### Creative
- Creative Studio.
- Documents.
- Templates.

### Intelligence
- Doku Assistant.
- Business Insights.

### Administration
- Users and Roles.
- Business Settings.
- System Settings.
- Backup and Restore.
- Audit Activity.

Navigation requirements:

- Only enabled modules should appear.
- Access must respect permissions.
- Group headings should organise related modules.
- The navigation panel should support a compact mode where practical.
- The active module must be visually distinguishable.

## 5.3 Command Bar

The command bar appears above the main workspace.

It contains:

- Current workspace or screen title.
- Breadcrumb navigation where appropriate.
- Global search access.
- Quick action access.
- Notification access.
- User account menu.

Example:

Business Operations / Inventory / Stock Overview

The command bar must not become overloaded with controls.

## 5.4 Main Workspace

The main workspace displays the currently selected screen.

It must support:

- Dashboard layouts.
- Data tables.
- Forms.
- Transaction interfaces.
- Record details.
- Reports.
- Document editing.

## 5.5 Activity Centre

The activity centre provides access to:

- Notifications.
- Pending approvals.
- Recent business activity.
- Background task status.
- Important system events.

## 5.6 Doku Assistant

Doku Assistant must be accessible without interrupting the current business workflow.

In V1, it may open as a side panel or dedicated workspace.

---

# 6. APPLICATION STARTUP AND AUTHENTICATION

## 6.1 Startup Screen

Screen ID: SCR-001
Screen Name: Application Startup

Purpose:
Initialise Doku and verify the local application services.

Interface elements:

- Doku logo.
- Application version.
- Startup progress.
- Backend connection status.
- Database availability status.
- Error information when startup fails.

Behaviour:

1. Load application configuration.
2. Initialise the desktop environment.
3. Check local backend availability.
4. Verify required services.
5. Open authentication when ready.

The startup screen must not expose database credentials, secrets or internal stack traces.

## 6.2 Login Screen

Screen ID: SCR-002
Screen Name: User Login

Layout:

- Doku branding.
- Username or account field.
- Password field.
- Sign-in button.
- Password visibility control.
- Error message area.

Optional future features:

- Password recovery.
- Multiple business selection.
- Additional authentication factors.

Behaviour:

- Validate required fields.
- Submit authentication to the backend.
- Display meaningful errors.
- Prevent access when authentication fails.
- Open the authorised workspace after successful authentication.

## 6.3 Session Screen

Screen ID: SCR-003
Screen Name: Session and User Context

Displays:

- Signed-in user.
- Assigned role.
- Active business.
- Session status.

The user menu must provide:

- Profile.
- Change password.
- Lock application.
- Sign out.

---

# 7. BUSINESS SETUP AND ONBOARDING

## 7.1 Welcome Screen

Screen ID: SCR-004

Purpose:
Introduce Doku and guide the first-time administrator through initial setup.

Elements:

- Welcome message.
- Short description of Doku.
- Begin setup action.
- Existing business login option where applicable.

## 7.2 Business Information Screen

Screen ID: SCR-005

Fields:

- Business name.
- Business contact number.
- Email address.
- Physical address.
- Logo upload.
- Optional business description.

Actions:

- Continue.
- Save and exit.

## 7.3 Business Profile Selection

Screen ID: SCR-006

Purpose:
Select the business type.

V1 option:

- Stationery and Printing.

The interface should explain which business functions will be enabled by the selected profile.

Future profiles may include:

- General Retail.
- Trade Store.
- Supermarket.
- Wholesale.
- Hardware.
- Restaurant.
- Clothing Retail.

## 7.4 Regional Configuration

Screen ID: SCR-007

Fields:

- Currency.
- Date format.
- Number format.
- Timezone.
- Relevant financial settings.

Tax configuration must not be automatically assumed from a business profile.

## 7.5 Administrator Account

Screen ID: SCR-008

Fields:

- Full name.
- Username.
- Password.
- Confirm password.

The first administrator account must be established securely.

## 7.6 Initial Configuration Review

Screen ID: SCR-009

Displays:

- Business information.
- Selected profile.
- Regional settings.
- Administrator details.

Action:

- Complete Setup.

After successful setup, Doku opens the Command Centre.

---

# 8. MAIN DASHBOARD

## 8.1 Command Centre

Screen ID: SCR-010
Screen Name: Doku Command Centre

Purpose:
Provide a central overview of the business.

The Command Centre is the default landing screen for authorised business owners and administrators.

## 8.2 Layout

The initial V1 dashboard should use a practical grid layout.

Primary regions:

1. Business Identity.
2. Business Performance.
3. Operational Overview.
4. Inventory Attention.
5. Printing Jobs.
6. Financial Attention.
7. Notifications and Tasks.

## 8.3 Business Identity Panel

Displays:

- Business name.
- Business profile.
- Active user.
- Current date.
- System status.

## 8.4 Business Performance Panel

Displays selected performance indicators:

- Today's sales.
- Number of sales.
- Recorded expenses.
- Cash position where available.

Values must be calculated from authoritative business records.

## 8.5 Operational Overview Panel

Displays:

- Active orders.
- Active printing jobs.
- Pending work.
- Completed work.

## 8.6 Inventory Attention Panel

Displays:

- Low-stock products.
- Products requiring review.
- Recent stock adjustments.

## 8.7 Financial Attention Panel

Displays:

- Outstanding customer balances.
- Supplier balances.
- Pending financial approvals.

Only information authorised for the active user may be displayed.

## 8.8 Dashboard Behaviour

Users should be able to select a dashboard item to open its corresponding module or record list.

Dashboard values must show their reporting period.

The V1 dashboard should prioritise clarity over advanced visual effects.

---

# 9. NAVIGATION AND WORKSPACE MANAGEMENT

## 9.1 Workspace Navigation

A user selecting a module from the navigation panel opens its corresponding workspace.

The interface should preserve appropriate navigation context.

## 9.2 Breadcrumbs

Where useful, breadcrumbs should show the current position.

Example:

Inventory > Products > Product Details

## 9.3 Workspace Profiles

V1 should support basic workspace profiles.

Suggested profiles:

- Business Management.
- Sales and POS.
- Inventory Management.
- Printing Operations.
- Finance.
- Creative Work.

## 9.4 Session Restoration

The application should remember appropriate user interface preferences.

Examples:

- Last active workspace.
- Window size.
- Navigation panel state.
- Selected display preferences.

Sensitive transaction data must not be exposed to another user through restored session state.

## 9.5 Advanced Workspace Features

Deferred:

- Detachable components.
- Freeform component positioning.
- Advanced multi-monitor management.
- Cross-device workspace synchronisation.

---

# 10. PRODUCT CATALOGUE SCREENS

## 10.1 Product List

Screen ID: SCR-011

Purpose:
Display registered products.

Layout:

- Screen title.
- Search field.
- Category filter.
- Status filter.
- Add Product button.
- Product table.

Table columns:

- Product Name.
- Product Code.
- Barcode.
- Category.
- Selling Price.
- Stock Quantity.
- Status.
- Actions.

Actions:

- View.
- Edit.
- Archive.

## 10.2 Add Product

Screen ID: SCR-012

Fields:

- Product name.
- Product code.
- Barcode.
- Category.
- Description.
- Purchase cost.
- Selling price.
- Track inventory toggle.
- Initial stock quantity where appropriate.

Actions:

- Save Product.
- Save and Add Another.
- Cancel.

Validation:

- Product name required.
- Product identifier uniqueness where configured.
- Valid monetary values.
- Non-negative quantities where applicable.

## 10.3 Product Details

Screen ID: SCR-013

Displays:

- Product identity.
- Pricing.
- Stock balance.
- Product category.
- Product status.
- Recent stock movements.
- Related sales where authorised.

Actions:

- Edit Product.
- Adjust Stock.
- View History.
- Archive.

## 10.4 Service Catalogue

Screen ID: SCR-014

Displays registered services.

Columns:

- Service Name.
- Category.
- Selling Price.
- Status.
- Actions.

Service creation must not require an inventory quantity.

---

# 11. INVENTORY SCREENS

## 11.1 Inventory Overview

Screen ID: SCR-015

Displays:

- Total tracked products.
- Current stock overview.
- Low-stock products.
- Recent stock movements.
- Inventory alerts.

## 11.2 Stock List

Screen ID: SCR-016

Columns:

- Product.
- Product Code.
- Current Quantity.
- Reorder Level.
- Stock Status.
- Last Movement.

Filters:

- Category.
- Low Stock.
- In Stock.
- Out of Stock.

## 11.3 Stock Receipt

Screen ID: SCR-017

Fields:

- Product.
- Quantity received.
- Supplier.
- Reference.
- Date.
- Notes.

Actions:

- Save Receipt.
- Cancel.

A successful receipt must create an inventory movement.

## 11.4 Stock Adjustment

Screen ID: SCR-018

Fields:

- Product.
- Current quantity.
- Adjustment type.
- Adjustment quantity.
- Reason.
- Notes.

Actions:

- Submit Adjustment.
- Cancel.

The interface must display the expected resulting quantity before submission.

## 11.5 Stocktake

Screen ID: SCR-019

Displays:

- Product.
- Recorded quantity.
- Counted quantity.
- Difference.
- Review status.

Actions:

- Enter Count.
- Review Discrepancies.
- Submit Stocktake.

Adjustments must follow the configured authority rules.

## 11.6 Stock Movement History

Screen ID: SCR-020

Columns:

- Date.
- Product.
- Movement Type.
- Quantity.
- Reference.
- Responsible User.

Movement details must be accessible without allowing ordinary users to rewrite historical records.

---

# 12. CUSTOMER MANAGEMENT SCREENS

## 12.1 Customer List

Screen ID: SCR-021

Columns:

- Customer Name.
- Phone.
- Email.
- Customer Type.
- Outstanding Balance.
- Status.

Actions:

- View.
- Edit.
- Archive.

## 12.2 Add Customer

Screen ID: SCR-022

Fields:

- Customer name.
- Phone.
- Email.
- Address.
- Customer type.
- Notes.

Actions:

- Save.
- Save and Add Another.
- Cancel.

## 12.3 Customer Profile

Screen ID: SCR-023

Sections:

1. Customer Information.
2. Sales History.
3. Printing Jobs.
4. Orders.
5. Outstanding Balance.
6. Notes.

Actions depend on permissions.

## 12.4 Customer Account

Screen ID: SCR-024

Displays:

- Opening balance where applicable.
- Transactions.
- Payments.
- Outstanding amount.

Financial figures must be traceable to their source transactions.

---

# 13. POINT OF SALE SCREENS

## 13.1 POS Main Screen

Screen ID: SCR-025

Purpose:
Provide a fast and simple sales interface.

Layout:

LEFT OR MAIN AREA:
- Product search.
- Category selection.
- Product selection results.

RIGHT OR SECONDARY AREA:
- Current sale.
- Selected items.
- Quantities.
- Unit prices.
- Line totals.
- Subtotal.
- Discount where authorised.
- Grand total.

BOTTOM ACTION AREA:
- Hold Sale where supported.
- Clear Sale.
- Add Customer.
- Checkout.

The layout must adapt to smaller supported window sizes.

## 13.2 Product Selection

Users must be able to:

- Search by product name.
- Search by product code.
- Search by barcode where supported.
- Add a product to the current sale.
- Change quantity.
- Remove an item.

## 13.3 Current Sale Panel

Each line must display:

- Product name.
- Quantity.
- Unit price.
- Line total.

The total must update when quantities or permitted discounts change.

## 13.4 Checkout Screen

Screen ID: SCR-026

Displays:

- Sale items.
- Subtotal.
- Discount.
- Total.
- Amount paid.
- Outstanding balance.
- Payment method.

Actions:

- Confirm Payment.
- Record Partial Payment where permitted.
- Cancel Checkout.

The system must prevent invalid payment amounts.

## 13.5 Payment Confirmation

Screen ID: SCR-027

Displays:

- Transaction reference.
- Total amount.
- Payment received.
- Outstanding balance.
- Change where applicable.

Actions:

- Print Receipt.
- Save Receipt.
- New Sale.

A completed transaction must not be repeated because the user presses the confirmation button more than once.

## 13.6 Receipt Preview

Screen ID: SCR-028

Displays the business receipt layout.

Receipt information:

- Business name.
- Contact information where configured.
- Transaction reference.
- Date and time.
- Purchased items.
- Quantities.
- Prices.
- Total.
- Payment details.
- Outstanding balance where applicable.

## 13.7 Returns and Refunds

Screen ID: SCR-029

Users with permission may:

- Find original sale.
- Select returned items.
- Enter return reason.
- Review refund amount.
- Submit for required approval.

The original sale must remain traceable.

---

# 14. FINANCIAL MANAGEMENT SCREENS

## 14.1 Finance Overview

Screen ID: SCR-030

Displays:

- Recorded income.
- Recorded expenses.
- Cashbook balance.
- Customer balances.
- Supplier balances.
- Recent financial transactions.

The interface must clearly identify whether a displayed figure is a cash balance, sales total, outstanding balance or another financial measure.

## 14.2 Cashbook

Screen ID: SCR-031

Columns:

- Date.
- Reference.
- Description.
- Transaction Type.
- Money In.
- Money Out.
- Running Balance.

Actions:

- Record Receipt.
- Record Payment.
- View Transaction.

## 14.3 Record Expense

Screen ID: SCR-032

Fields:

- Description.
- Amount.
- Expense category.
- Payment method.
- Date.
- Supplier or payee where applicable.
- Reference.
- Notes.
- Attachment.

Actions:

- Save Expense.
- Cancel.

## 14.4 Record Receipt

Screen ID: SCR-033

Fields:

- Payer.
- Amount.
- Payment method.
- Date.
- Reference.
- Description.

## 14.5 Receivables

Screen ID: SCR-034

Displays:

- Customer.
- Transaction reference.
- Original amount.
- Amount paid.
- Outstanding amount.
- Due date where configured.

## 14.6 Payables

Screen ID: SCR-035

Displays:

- Supplier.
- Invoice reference.
- Original amount.
- Amount paid.
- Outstanding amount.
- Due date where configured.

## 14.7 Financial Transaction Details

Screen ID: SCR-036

Displays:

- Transaction reference.
- Transaction date.
- Amount.
- Related records.
- Responsible user.
- Posting status.
- Audit history where authorised.

Posted financial records must not expose ordinary editing or deletion actions.

Corrections must use controlled reversal or adjustment workflows.

---

# 15. ORDER MANAGEMENT SCREENS

## 15.1 Order List

Screen ID: SCR-037

Columns:

- Order Number.
- Customer.
- Order Date.
- Order Type.
- Total.
- Status.
- Responsible User.

Filters:

- Status.
- Date.
- Customer.
- Order Type.

## 15.2 Create Order

Screen ID: SCR-038

Fields:

- Customer.
- Order type.
- Required items or services.
- Quantities.
- Description.
- Requested completion date.
- Notes.

Actions:

- Save Draft.
- Submit Order.
- Cancel.

## 15.3 Order Details

Screen ID: SCR-039

Displays:

- Order information.
- Customer details.
- Items and services.
- Financial summary.
- Current status.
- Status history.

## 15.4 Order Status Management

Users with appropriate authority may progress orders through valid transitions.

The interface must not allow arbitrary status changes that bypass business rules.

---

# 16. PRINTING JOB MANAGEMENT SCREENS

## 16.1 Printing Operations Overview

Screen ID: SCR-040

Displays:

- Jobs received.
- Jobs awaiting approval.
- Jobs in production.
- Completed jobs.
- Jobs awaiting collection.

## 16.2 Printing Job List

Screen ID: SCR-041

Columns:

- Job Number.
- Customer.
- Job Description.
- Received Date.
- Required Date.
- Status.
- Amount.
- Actions.

## 16.3 Create Printing Job

Screen ID: SCR-042

Fields:

- Customer.
- Job description.
- Document or source file.
- Paper size.
- Colour mode.
- Number of pages where known.
- Number of copies.
- Finishing requirements.
- Additional instructions.

Actions:

- Save Draft.
- Prepare Quotation.
- Submit Job.

## 16.4 Printing Quotation

Screen ID: SCR-043

Displays:

- Customer.
- Job specifications.
- Cost breakdown.
- Quoted price.
- Expected completion.
- Terms or notes.

Actions:

- Save Quotation.
- Print Quotation.
- Mark Awaiting Approval.

## 16.5 Production Queue

Screen ID: SCR-044

Purpose:
Allow printing operators to manage active jobs.

Suggested columns:

- Job Number.
- Customer.
- Description.
- Priority where configured.
- Status.
- Assigned Operator.
- Required Date.

Views:

- All Active Jobs.
- Awaiting Approval.
- In Production.
- Completed.
- Awaiting Collection.

## 16.6 Printing Job Details

Screen ID: SCR-045

Displays:

- Job information.
- Customer details.
- Source files.
- Quotation.
- Payment information.
- Production notes.
- Status history.

Actions:

- Update Status.
- Open Source File.
- Record Payment.
- Mark Completed.
- Mark Collected.

All actions must follow authorised workflow transitions.

---

# 17. SUPPLIER AND PROCUREMENT SCREENS

## 17.1 Supplier List

Screen ID: SCR-046

Columns:

- Supplier Name.
- Contact.
- Phone.
- Email.
- Outstanding Balance.
- Status.

## 17.2 Supplier Details

Screen ID: SCR-047

Displays:

- Supplier information.
- Purchase history.
- Invoices.
- Payments.
- Outstanding balance.

## 17.3 Purchase Order List

Screen ID: SCR-048

Columns:

- Purchase Order Number.
- Supplier.
- Date.
- Total.
- Status.

## 17.4 Create Purchase Order

Screen ID: SCR-049

Fields:

- Supplier.
- Products.
- Quantities.
- Expected costs.
- Notes.
- Expected delivery date.

Actions:

- Save Draft.
- Submit Purchase Order.

## 17.5 Goods Receiving

Screen ID: SCR-050

Displays:

- Purchase order.
- Ordered quantities.
- Received quantities.
- Outstanding quantities.
- Discrepancies.

Actions:

- Record Goods Received.
- Record Discrepancy.
- Complete Receipt.

Inventory must only increase by the quantity actually accepted through the receiving process.

---

# 18. REPORTING SCREENS

## 18.1 Reports Centre

Screen ID: SCR-051

Available reports:

- Daily Sales.
- Sales by Product.
- Inventory Summary.
- Stock Movement.
- Expenses.
- Cashbook Summary.
- Printing Jobs.
- Customer Balances.
- Supplier Balances.

## 18.2 Report Filters

Common filters:

- Start date.
- End date.
- Category.
- Status.
- Customer.
- Supplier.

Only relevant filters should appear for each report.

## 18.3 Report Display

A report should contain:

- Report title.
- Business name.
- Reporting period.
- Generation timestamp.
- Filter summary.
- Results.
- Totals where applicable.

## 18.4 Report Actions

- Refresh.
- Export where supported.
- Print.
- Return to Reports Centre.

## 18.5 Report Integrity

Reports must use authoritative business data.

A report must not present estimates as verified financial figures.

---

# 19. CREATIVE STUDIO SCREENS

## 19.1 Creative Studio Home

Screen ID: SCR-052

Displays:

- Create Document.
- Open Document.
- Templates.
- Recent Documents.
- Exported Files.

## 19.2 Document Editor

Screen ID: SCR-053

V1 layout:

TOP:
- Document title.
- Save.
- Undo and Redo where supported.
- Export.

MAIN:
- Editable document area.

SIDE OR SUPPORTING AREA:
- Basic formatting controls.
- Page settings.
- Template information.

## 19.3 Template Selection

Screen ID: SCR-054

Categories:

- Letters.
- Reports.
- Quotations.
- Business Documents.
- Promotional Documents.

## 19.4 PDF Export

Screen ID: SCR-055

Options:

- Document name.
- Destination.
- Page settings where supported.
- Export.

The application must confirm whether export succeeded.

## 19.5 Future Creative Interfaces

Reserved for later releases:

- Advanced graphic design canvas.
- Vector editor.
- Photo editor.
- Layer manager.
- AI Action Timeline.
- Live AI Creation workspace.
- Advanced detachable creative panels.

---

# 20. DOKU ASSISTANT INTERFACE

## 20.1 Assistant Panel

Screen ID: SCR-056

Purpose:
Provide contextual AI assistance.

Layout:

- Conversation area.
- User input.
- Send action.
- Response area.
- Loading state.
- Error state.

## 20.2 Contextual Assistance

The assistant may use authorised context such as:

- Current module.
- Current record.
- User's current task.
- Approved business information.

It must not automatically receive unrestricted access to all business records.

## 20.3 Action Suggestions

The assistant may recommend actions.

Examples:

- Review low stock.
- Prepare a business letter.
- Explain a sales report.
- Find a printing job.

Where an action changes business records, the system must apply ordinary permission and approval controls.

## 20.4 AI Failure

If the AI provider is unavailable:

- Display a clear explanation.
- Preserve the user's unsent input where possible.
- Allow retry.
- Keep other Doku modules operational.

---

# 21. ADMINISTRATION SCREENS

## 21.1 Administration Centre

Screen ID: SCR-057

Sections:

- Business Settings.
- Users.
- Roles and Permissions.
- System Settings.
- Backup and Restore.
- Audit Activity.

## 21.2 User List

Screen ID: SCR-058

Columns:

- Name.
- Username.
- Assigned Roles.
- Account Status.
- Last Activity where available and appropriate.

Actions:

- Add User.
- View User.
- Edit User.
- Deactivate User.

## 21.3 User Creation

Screen ID: SCR-059

Fields:

- Full Name.
- Username.
- Password.
- Assigned Roles.
- Account Status.

## 21.4 Roles and Permissions

Screen ID: SCR-060

Displays:

- Role Name.
- Description.
- Assigned Permissions.

The interface must make permission categories understandable.

High-impact permissions should be clearly distinguished.

## 21.5 Business Settings

Screen ID: SCR-061

Sections:

- Business Information.
- Regional Settings.
- Currency.
- Receipt Configuration.
- Inventory Settings.
- Printing Settings.
- Financial Settings.

## 21.6 System Settings

Screen ID: SCR-062

Sections:

- Application Preferences.
- Display Preferences.
- Storage.
- Local Service Status.
- Printer Configuration.
- Scanner Configuration.
- AI Provider Configuration.

Secrets must be stored securely and must not be displayed in plaintext after configuration.

## 21.7 Backup and Restore

Screen ID: SCR-063

Displays:

- Last successful backup.
- Backup location.
- Backup status.
- Available backups.

Actions:

- Create Backup.
- Verify Backup.
- Restore Backup.

Restoration must require explicit confirmation and appropriate authority.

## 21.8 Audit Activity

Screen ID: SCR-064

Displays:

- Date and time.
- User or system actor.
- Action.
- Related record.
- Result.

Filters:

- User.
- Action type.
- Date.
- Record reference.

---

# 22. NOTIFICATION AND ACTIVITY CENTRE

## 22.1 Notification Panel

Screen ID: SCR-065

Displays:

- New notifications.
- Read notifications.
- Important alerts.
- Pending approvals.

## 22.2 Notification Details

Screen ID: SCR-066

Displays:

- Notification title.
- Description.
- Timestamp.
- Related record.
- Recommended action where applicable.

## 22.3 Notification Behaviour

Users should be able to:

- Mark as read.
- Open related records.
- Review pending items.

Notifications must not disclose records the user is not authorised to access.

---

# 23. SEARCH INTERFACE

## 23.1 Global Search

Screen ID: SCR-067

Search categories:

- Products.
- Customers.
- Suppliers.
- Sales.
- Orders.
- Printing Jobs.

## 23.2 Search Results

Results should display:

- Record type.
- Main identifier.
- Relevant description.
- Status where applicable.

## 23.3 Search Permissions

Search must use the same business context and permission controls as the underlying modules.

---

# 24. DIALOGS AND REUSABLE INTERFACE COMPONENTS

Doku V1 should establish a small reusable UI component library.

## 24.1 Confirmation Dialog

Used for:

- Archiving records.
- Cancelling transactions.
- Destructive actions.
- Restoring backups.
- Important configuration changes.

Must display the action being confirmed.

## 24.2 Error Dialog

Must display:

- What failed.
- Whether data was saved.
- What the user can do next.

Technical details should be written to protected logs rather than exposed indiscriminately.

## 24.3 Success Feedback

Used after successful operations.

Examples:

- Product saved.
- Sale completed.
- Expense recorded.
- Backup created.

## 24.4 Form Components

Reusable controls:

- Text field.
- Numeric field.
- Currency field.
- Date field.
- Dropdown.
- Searchable dropdown.
- Checkbox.
- Switch.
- Multiline text field.
- File selector.

## 24.5 Data Components

Reusable elements:

- Data table.
- Status indicator.
- Summary card.
- Record header.
- Filter panel.
- Pagination controls.
- Empty-state panel.
- Loading indicator.

## 24.6 Reusability Rule

Common interface components must be implemented once and reused wherever appropriate.

Business-specific differences should be handled through configuration or specialised components, not unnecessary duplication.

---

# 25. FORMS AND DATA TABLES

## 25.1 Form Design

Forms should:

- Group related fields.
- Use clear labels.
- Identify required fields.
- Display validation errors beside relevant fields.
- Preserve user input after recoverable failures.
- Provide clear save and cancel actions.

## 25.2 Form Submission

During submission:

- Prevent accidental duplicate submission.
- Show progress where appropriate.
- Disable conflicting actions.
- Display success or failure.

## 25.3 Data Tables

Tables should support:

- Clear column headings.
- Sorting where useful.
- Filtering where useful.
- Search where useful.
- Pagination for larger datasets.
- Row actions based on permissions.

## 25.4 Empty States

An empty table must explain what is missing.

Example:

"No products have been registered yet."

Where appropriate, show an authorised action to create the first record.

## 25.5 Large Data Sets

The interface should use server-side pagination and filtering where appropriate rather than loading every business record into memory.

---

# 26. INTERFACE STATES AND FEEDBACK

Every major screen must account for the following states.

## 26.1 Loading

Display a loading indicator while information is being retrieved.

## 26.2 Empty

Explain when no records exist.

## 26.3 Success

Confirm successful completion.

## 26.4 Validation Error

Identify the field or action requiring correction.

## 26.5 Permission Error

Explain that the user is not authorised to perform the requested action.

## 26.6 Connection Error

Indicate whether the local backend or an external service is unavailable.

## 26.7 Offline State

Display local operational status and distinguish local functionality from online-only functionality.

## 26.8 Unexpected Failure

Preserve recoverable input and provide a safe retry or return path.

---

# 27. RESPONSIVE LAYOUT AND WINDOW MANAGEMENT

## 27.1 Supported Window Behaviour

V1 must support:

- Window resizing.
- Maximised window.
- Practical minimum window size.
- Scrollable content.
- Adaptation to available width.

## 27.2 Layout Behaviour

When the window becomes narrower:

- Navigation may collapse.
- Secondary panels may stack.
- Tables may provide horizontal scrolling or simplified columns.
- Forms may change from multi-column to single-column layouts.

## 27.3 Minimum Resolution

The supported minimum display resolution must be established through pilot hardware testing.

The interface must not assume every business has a large monitor.

## 27.4 Future Multi-Monitor Support

The architecture should avoid unnecessary assumptions that all components must remain inside one fixed screen.

Advanced detachable windows and multi-monitor layouts remain future capabilities.

---

# 28. VISUAL DESIGN SYSTEM

## 28.1 Visual Identity

Doku must establish a consistent visual language.

It should communicate:

- Professionalism.
- Clarity.
- Intelligence.
- Reliability.
- Simplicity.

## 28.2 Colour System

The interface should define semantic colours for:

- Primary actions.
- Secondary actions.
- Success.
- Warning.
- Error.
- Information.
- Neutral content.
- Disabled controls.

Colour must never be the only way to communicate status.

## 28.3 Typography

Use a consistent type hierarchy:

- Application and workspace titles.
- Section headings.
- Subheadings.
- Body text.
- Labels.
- Supporting text.
- Table content.

Typography must remain readable at supported display scaling.

## 28.4 Spacing

Use consistent spacing for:

- Screen margins.
- Cards.
- Forms.
- Tables.
- Dialogs.
- Navigation groups.

## 28.5 Icons

Icons must be consistent and understandable.

Important actions should use an icon with a text label where clarity would otherwise suffer.

## 28.6 Themes

V1 should support:

- Light theme.
- Dark theme.
- System preference where practical.

Theme changes must not affect permissions or business behaviour.

---

# 29. ACCESSIBILITY AND INTERACTION

## 29.1 Keyboard Interaction

Common actions should support keyboard navigation.

The application should define predictable keyboard focus behaviour.

## 29.2 Input Validation

Users must receive clear feedback for invalid input.

## 29.3 Focus

The current focused control should be visually distinguishable.

## 29.4 Readability

The interface must not rely on small text or low-contrast controls.

## 29.5 Interaction Consistency

Buttons, menus, forms and dialogs must follow common patterns across the application.

---

# 30. SECURITY AND PERMISSION-BASED INTERFACES

## 30.1 Permission-Aware Navigation

Users must not be presented with unrestricted access to administrative or financial modules.

## 30.2 Permission-Aware Actions

Actions must be displayed or disabled according to the user's permissions.

## 30.3 Backend Enforcement

All important operations must still be authorised by the backend.

The desktop interface is not a security boundary.

## 30.4 Sensitive Information

Sensitive financial, customer and administrative information must only be displayed to authorised users.

## 30.5 Session Locking

Where the application is locked or the user signs out, protected business information must not remain accessible through the previous user's interface state.

---

# 31. NAVIGATION MAP

The initial V1 navigation structure is:

DOKU
|
+-- Command Centre
|
+-- Business Operations
|   |
|   +-- POS
|   +-- Orders
|   +-- Printing Jobs
|   +-- Inventory
|   +-- Products and Services
|   +-- Customers
|   +-- Suppliers
|   +-- Procurement
|
+-- Finance
|   |
|   +-- Finance Overview
|   +-- Cashbook
|   +-- Expenses
|   +-- Receivables
|   +-- Payables
|   +-- Reports
|
+-- Creative Studio
|   |
|   +-- Documents
|   +-- Templates
|
+-- Intelligence
|   |
|   +-- Doku Assistant
|   +-- Business Insights
|
+-- Administration
    |
    +-- Users and Roles
    +-- Business Settings
    +-- System Settings
    +-- Backup and Restore
    +-- Audit Activity

The exact visibility of each navigation item depends on enabled modules and user permissions.

---

# 32. SCREEN INVENTORY

The following table establishes the initial V1 screen inventory.

| ID | Screen | Priority |
|---|---|---|
| SCR-001 | Application Startup | P0 |
| SCR-002 | User Login | P0 |
| SCR-003 | Session and User Context | P0 |
| SCR-004 | Welcome | P0 |
| SCR-005 | Business Information | P0 |
| SCR-006 | Business Profile Selection | P0 |
| SCR-007 | Regional Configuration | P0 |
| SCR-008 | Administrator Account | P0 |
| SCR-009 | Initial Configuration Review | P0 |
| SCR-010 | Command Centre | P1 |
| SCR-011 | Product List | P0 |
| SCR-012 | Add Product | P0 |
| SCR-013 | Product Details | P1 |
| SCR-014 | Service Catalogue | P1 |
| SCR-015 | Inventory Overview | P1 |
| SCR-016 | Stock List | P0 |
| SCR-017 | Stock Receipt | P0 |
| SCR-018 | Stock Adjustment | P0 |
| SCR-019 | Stocktake | P1 |
| SCR-020 | Stock Movement History | P1 |
| SCR-021 | Customer List | P0 |
| SCR-022 | Add Customer | P0 |
| SCR-023 | Customer Profile | P1 |
| SCR-024 | Customer Account | P1 |
| SCR-025 | POS Main Screen | P0 |
| SCR-026 | Checkout | P0 |
| SCR-027 | Payment Confirmation | P0 |
| SCR-028 | Receipt Preview | P0 |
| SCR-029 | Returns and Refunds | P1 |
| SCR-030 | Finance Overview | P1 |
| SCR-031 | Cashbook | P0 |
| SCR-032 | Record Expense | P0 |
| SCR-033 | Record Receipt | P1 |
| SCR-034 | Receivables | P1 |
| SCR-035 | Payables | P1 |
| SCR-036 | Financial Transaction Details | P1 |
| SCR-037 | Order List | P1 |
| SCR-038 | Create Order | P1 |
| SCR-039 | Order Details | P1 |
| SCR-040 | Printing Operations Overview | P1 |
| SCR-041 | Printing Job List | P0 |
| SCR-042 | Create Printing Job | P0 |
| SCR-043 | Printing Quotation | P1 |
| SCR-044 | Production Queue | P1 |
| SCR-045 | Printing Job Details | P1 |
| SCR-046 | Supplier List | P1 |
| SCR-047 | Supplier Details | P1 |
| SCR-048 | Purchase Order List | P2 |
| SCR-049 | Create Purchase Order | P2 |
| SCR-050 | Goods Receiving | P1 |
| SCR-051 | Reports Centre | P1 |
| SCR-052 | Creative Studio Home | P2 |
| SCR-053 | Document Editor | P2 |
| SCR-054 | Template Selection | P2 |
| SCR-055 | PDF Export | P2 |
| SCR-056 | Doku Assistant | P2 |
| SCR-057 | Administration Centre | P1 |
| SCR-058 | User List | P0 |
| SCR-059 | User Creation | P0 |
| SCR-060 | Roles and Permissions | P0 |
| SCR-061 | Business Settings | P0 |
| SCR-062 | System Settings | P1 |
| SCR-063 | Backup and Restore | P0 |
| SCR-064 | Audit Activity | P1 |
| SCR-065 | Notification Panel | P2 |
| SCR-066 | Notification Details | P2 |
| SCR-067 | Global Search | P1 |

Priority definitions:

P0: Essential for safe core operations and release.
P1: Important to the intended V1 experience.
P2: Optional or deferrable if development constraints require it.

A screen's priority does not override the priority of individual product requirements. For example, a basic POS workflow is P0 even if some optional POS interface improvements are deferred.

---

# 33. IMPLEMENTATION PRIORITIES

The interface should be developed in the following order.

## Stage 1: Desktop Foundation

- Application startup.
- Login.
- Main application shell.
- Navigation panel.
- Command bar.
- Main workspace.
- Common dialogs.
- Reusable forms and tables.

## Stage 2: Business Setup and Identity

- Onboarding.
- Business configuration.
- User management.
- Roles and permissions.

## Stage 3: Core Business Records

- Product catalogue.
- Inventory.
- Customers.
- Suppliers.

## Stage 4: Daily Operations

- POS.
- Checkout.
- Receipts.
- Printing jobs.
- Orders.
- Goods receiving.

## Stage 5: Finance and Reporting

- Cashbook.
- Expenses.
- Receivables.
- Payables.
- Reports.
- Command Centre.

## Stage 6: Supporting Capabilities

- Creative Studio.
- Doku Assistant.
- Notifications.
- Advanced search.
- Interface refinements.

## Stage 7: Hardening

- Responsive layouts.
- Accessibility.
- Error states.
- Permission-aware UI.
- Performance testing.
- User acceptance testing.

---

# 34. INTERFACE ACCEPTANCE CRITERIA

The V1 interface is accepted when:

1. The application launches reliably.
2. Users can authenticate.
3. Business setup can be completed.
4. Navigation works across enabled modules.
5. Role-specific access is represented correctly.
6. Product and inventory screens support their required workflows.
7. POS supports a complete sale.
8. Financial screens display traceable information.
9. Printing job screens support the required production workflow.
10. Supplier and procurement screens support their implemented operations.
11. Reports display correct source data.
12. Backup and restoration screens perform their authorised operations.
13. Errors and offline conditions are understandable.
14. Forms validate user input.
15. The interface remains usable at supported window sizes.
16. Critical operations cannot be completed by bypassing backend authority controls.
17. Representative business users can complete the required acceptance scenarios.

---

# FINAL INTERFACE DEFINITION

Doku V1 must provide one consistent desktop environment through which users can operate their business.

The application shell establishes the common experience.

Business modules provide specialised operational screens.

Reusable components maintain consistency.

The backend remains authoritative for business rules, data integrity and permissions.

The interface must be designed for actual daily business use, not merely for visual demonstration.

Doku's long-term vision includes movable components, multiple monitors, intelligent workspaces and deeply integrated AI assistance. V1 establishes the interface foundation while keeping those capabilities architecturally possible.

END OF DOCUMENT

DOKUAI
DOKU V1 USER INTERFACE AND SCREEN SPECIFICATION
