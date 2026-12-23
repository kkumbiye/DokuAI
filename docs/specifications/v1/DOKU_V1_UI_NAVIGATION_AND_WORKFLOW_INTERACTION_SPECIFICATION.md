
# DOKU V1
# UI NAVIGATION AND WORKFLOW INTERACTION SPECIFICATION

Version: 1.0
Status: Baseline Specification
Company: DokuAI
Product: Doku
Release: V1.0
Primary Interface: KivyMD Desktop
Backend: Local Django REST API

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Introduction
2. Purpose and Scope
3. Design Principles
4. Application Navigation Architecture
5. Global Application Shell
6. Navigation Hierarchy
7. Navigation Registry and Route Management
8. Business Context Switching
9. Screen Transition Behaviour
10. Workspace and Component Interaction
11. Login and Initial Setup Workflow
12. Product Management Workflow
13. Inventory Receiving Workflow
14. Point of Sale Workflow
15. Cash Session Workflow
16. Customer Account Workflow
17. Printing Job Workflow
18. Quotation Workflow
19. Expense Management Workflow
20. Procurement Workflow
21. Backup and Restore Workflow
22. Search and Record Navigation
23. Dialogs, Modals and Overlays
24. Keyboard and Mouse Interaction
25. Notification and Activity Centre
26. Doku Assistant Interaction
27. Offline and Failure Interaction
28. Confirmation and Approval Behaviour
29. Accessibility and Focus Management
30. Interaction Logging and Privacy
31. Error Handling
32. V1 Acceptance Criteria
33. Future Interaction Capabilities
34. Final Interaction Architecture

---

# 1. INTRODUCTION

Doku is designed as a unified business operating environment rather than a collection of disconnected screens.

The navigation system must allow users to move naturally between business functions while maintaining the correct business context, user permissions and transaction state.

For example, a cashier should be able to:

1. Open the POS.
2. Find a product.
3. Add it to a sale.
4. Select a customer.
5. Accept payment.
6. Complete the sale.
7. Print a receipt.
8. Return to the POS without losing the operational context.

The experience should feel like one connected application.

---

# 2. PURPOSE AND SCOPE

## 2.1 Purpose

This specification defines the interaction architecture of Doku V1.

It establishes:

- Navigation behaviour.
- Screen transitions.
- Route management.
- Workspace interactions.
- User workflows.
- Dialog behaviour.
- Confirmation processes.
- Keyboard shortcuts.
- Search and filtering.
- Notifications.
- AI interaction.
- Offline behaviour.
- Error recovery.

## 2.2 V1 Scope

The initial implementation targets:

- One computer.
- One business.
- One branch.
- A local Django backend.
- A local database.
- KivyMD desktop interface.

Advanced multi-monitor component detachment and distributed workspaces are architectural extensions, not mandatory V1 features.

---

# 3. DESIGN PRINCIPLES

## 3.1 Consistent Navigation

Users should encounter the same navigation patterns throughout the application.

## 3.2 Predictable Behaviour

The same type of action should produce the same type of response.

For example:

- Opening a record displays its details.
- Editing a record enters edit mode.
- Saving confirms the result.
- Cancelling returns to the previous state.
- Deleting or archiving requires appropriate confirmation.

## 3.3 Context Preservation

Users should not lose important working context when navigating between related screens.

Examples:

- Returning to POS should preserve an unfinished cart where safe.
- Returning from a product detail screen should preserve the previous product list filters.
- Returning from a printing job should preserve the selected production queue.

## 3.4 Permission-Aware Interaction

The interface must reflect the user's authority, but the backend remains responsible for enforcing permissions.

## 3.5 Progressive Disclosure

Frequently used actions should be immediately visible.

Less frequently used configuration and advanced controls should remain accessible without overcrowding ordinary screens.

## 3.6 Recovery

Where an operation fails, Doku should provide a reasonable recovery path.

The user should not have to restart the entire application to recover from an ordinary workflow failure.

---

# 4. APPLICATION NAVIGATION ARCHITECTURE

Doku V1 uses a hierarchical navigation model.

The primary hierarchy is:

Application
    |
    +-- Global Navigation
    |
    +-- Business Workspace
            |
            +-- Business Module
                    |
                    +-- Module Screen
                            |
                            +-- Record Detail
                                    |
                                    +-- Record Action

Example:

Doku
    |
    +-- Business
            |
            +-- Inventory
                    |
                    +-- Product Catalogue
                            |
                            +-- Product Details
                                    |
                                    +-- Edit Product

## 4.1 Main Navigation Areas

Initial navigation destinations:

1. Command Centre.
2. Point of Sale.
3. Inventory.
4. Customers.
5. Printing and Orders.
6. Procurement.
7. Finance.
8. Reports.
9. Creative Studio.
10. Administration.
11. System Settings.

The visible destinations depend on enabled modules and user permissions.

## 4.2 Navigation Separation

Navigation must distinguish between:

- Business functions.
- Administrative functions.
- System functions.
- User preferences.

For example, changing receipt settings is a business configuration operation, while changing the application theme is a personal interface preference.

---

# 5. GLOBAL APPLICATION SHELL

The global application shell is the persistent interface surrounding individual business screens.

## 5.1 Navigation Panel

Responsibilities:

- Display primary modules.
- Display selected navigation destination.
- Expand and collapse navigation groups.
- Show module availability.
- Provide access to system areas.

V1 behaviour:

- Fixed navigation panel.
- Collapsible sidebar.
- Text and icons.
- Selected destination indicator.
- Scrollable navigation when required.

## 5.2 Command Bar

Responsibilities:

- Display current page title.
- Provide common actions.
- Support global search.
- Display business context.
- Provide access to user preferences.

Example:

Doku | Stationery & Printing | Search | Notifications | User

The command bar should remain consistent across modules.

## 5.3 Workspace Host

The Workspace Host displays the active screen or workspace.

V1 requirements:

- Display one primary active workspace.
- Support screen replacement and navigation history.
- Preserve relevant screen state.
- Support standard resizable application windows.

Advanced detachable components and multiple simultaneous independent windows are future capabilities.

## 5.4 Activity Centre

Responsibilities:

- Display recent activity.
- Display notifications.
- Display pending approvals.
- Display important system messages.

## 5.5 Doku Assistant

The Doku Assistant provides an optional conversational interface.

It may:

- Explain features.
- Help users locate functions.
- Prepare documents.
- Explain business reports.
- Suggest operational actions.

It must not bypass the normal authority and approval process.

---

# 6. NAVIGATION HIERARCHY

## 6.1 Command Centre

Primary sections:

- Business Overview.
- Today's Activity.
- Sales Summary.
- Inventory Attention.
- Printing Operations.
- Pending Approvals.
- Recent Activity.

Navigation destinations:

- Sales.
- Inventory.
- Orders.
- Finance.
- Reports.

## 6.2 Point of Sale

Primary screens:

- POS Terminal.
- Sales History.
- Returns and Refunds.
- Cash Sessions.
- Receipt History.

## 6.3 Inventory

Primary screens:

- Inventory Overview.
- Product Catalogue.
- Product Details.
- Stock Movements.
- Stock Receiving.
- Stock Adjustments.
- Stocktaking.
- Reorder Monitoring.

## 6.4 Customers

Primary screens:

- Customer List.
- Customer Details.
- Customer Transactions.
- Outstanding Balances.
- Customer Payments.

## 6.5 Printing and Orders

Primary screens:

- Printing Overview.
- Job Queue.
- Job Details.
- New Job.
- Quotations.
- Completed Jobs.
- Collection Tracking.

## 6.6 Procurement

Primary screens:

- Supplier List.
- Supplier Details.
- Purchase Orders.
- New Purchase Order.
- Goods Receiving.
- Supplier Balances.

## 6.7 Finance

Primary screens:

- Financial Overview.
- Cashbook.
- Expenses.
- Receivables.
- Payables.
- Accounting Records.
- Financial Reports.

## 6.8 Reports

Primary screens:

- Sales Reports.
- Inventory Reports.
- Financial Reports.
- Printing Reports.
- Business Activity Reports.

## 6.9 Administration

Primary screens:

- Business Profile.
- User Management.
- Roles and Permissions.
- Business Configuration.
- Audit Records.
- Backup and Recovery.

---

# 7. NAVIGATION REGISTRY AND ROUTE MANAGEMENT

## 7.1 Purpose

Doku must use a central navigation registry rather than implementing navigation independently inside every screen.

## 7.2 Route Definition

Each route should declare:

- Unique route identifier.
- Display name.
- Module.
- Screen implementation.
- Required permission.
- Navigation category.
- Supported parameters.
- Availability status.

Example conceptual route:

Route: inventory.products
Module: Inventory
Screen: ProductCatalogueScreen
Permission: inventory.view
Category: Inventory

## 7.3 Route Access

Before opening a protected route:

1. Identify the requested destination.
2. Check whether the module is enabled.
3. Check the current user's permissions.
4. Validate required business context.
5. Open the destination if access is permitted.

The backend must independently enforce all protected data access.

## 7.4 Navigation History

Doku should maintain navigation history.

Example:

Inventory Overview
    → Product Catalogue
        → Product Details
            → Edit Product

The user should be able to return through the previous screens without unnecessarily losing list filters or selection state.

## 7.5 Deep Links

V1 may support internal navigation references to specific records.

Examples:

- Open product details.
- Open a printing job.
- Open a customer account.
- Open a sales transaction.

Deep links must be validated against current user permissions.

## 7.6 Invalid Routes

If a route does not exist or is unavailable:

- Do not crash the application.
- Display an understandable message.
- Return the user to a safe destination.

---

# 8. BUSINESS CONTEXT SWITCHING

## 8.1 Purpose

Doku is intended to support multiple businesses, branches and organisational structures in future versions.

The context model must therefore be established from V1.

## 8.2 Context Elements

A business context may contain:

- Business.
- Branch.
- Department.
- User role.
- Operational environment.

## 8.3 V1 Behaviour

The initial installation normally has one business and one branch.

The current business identity should be visible in the interface.

## 8.4 Context Validation

When a user changes business context in a future multi-business deployment:

1. The interface requests the context change.
2. The backend validates access.
3. The application updates the active context.
4. Context-sensitive screens refresh.
5. Invalid selections are rejected.

## 8.5 Security Rule

Changing the displayed role or business context must never grant new permissions by itself.

---

# 9. SCREEN TRANSITION BEHAVIOUR

## 9.1 General Transition

Every screen transition should follow a predictable sequence:

1. User initiates navigation.
2. Doku validates the destination.
3. Doku checks whether the current screen has unsaved changes.
4. If necessary, the user is asked whether to save, discard or remain.
5. The destination is loaded.
6. The screen displays its appropriate state.

## 9.2 Loading States

Screens requiring backend data should display a loading state when necessary.

Loading indicators should:

- Communicate that an operation is in progress.
- Avoid unnecessary blocking.
- Prevent duplicate submission of the same action.
- Provide a timeout or recovery path where appropriate.

## 9.3 Empty States

An empty screen should explain why no information is available.

Examples:

- No products have been registered.
- No customers have been added.
- No printing jobs are currently available.
- No expenses have been recorded.

Where appropriate, provide a permitted action to create the first record.

## 9.4 Error States

A failed data request should display:

- What failed.
- Whether the existing screen data remains usable.
- Whether retry is possible.
- What the user should do next.

## 9.5 Unsaved Changes

When leaving an edited form:

Options:

- Save changes.
- Discard changes.
- Continue editing.

The application must not silently discard important user input.

---

# 10. WORKSPACE AND COMPONENT INTERACTION

## 10.1 V1 Workspace Model

The initial application uses a single primary workspace host.

Users can navigate between business screens without opening a separate desktop window for every operation.

## 10.2 Workspace Profiles

V1 may provide simple workspace profiles such as:

- Business Management.
- POS Operations.
- Printing Operations.
- Finance.

A profile may determine the preferred initial screen and visible navigation arrangement.

## 10.3 Component Boundaries

A component must not assume unrestricted access to another component's internal state.

Interactions should use approved interfaces or shared application services.

## 10.4 Future Expansion

The architecture should preserve the possibility of:

- Docked components.
- Floating components.
- Detachable windows.
- Multiple monitors.
- Saved layouts.
- AI-assisted workspace organisation.

These are not release blockers for V1.

---

# 11. LOGIN AND INITIAL SETUP WORKFLOW

## 11.1 Login

Workflow:

1. User opens Doku.
2. Login screen appears.
3. User enters credentials.
4. Backend validates credentials.
5. Session is established.
6. User permissions and business context are loaded.
7. Command Centre opens.

Failure cases:

- Invalid credentials.
- Inactive account.
- Local backend unavailable.
- Database unavailable.
- Session establishment failure.

The application must not reveal sensitive account information in authentication error messages.

## 11.2 Initial Business Setup

Workflow:

1. Start application.
2. Detect that setup is incomplete.
3. Display setup wizard.
4. Enter business information.
5. Select business profile.
6. Configure country, currency and time zone.
7. Create initial owner account.
8. Configure receipt information.
9. Configure initial payment methods.
10. Complete setup.
11. Open Command Centre.

Setup must validate required information before finalisation.

---

# 12. PRODUCT MANAGEMENT WORKFLOW

## 12.1 Create Product

Workflow:

1. Open Inventory.
2. Select Product Catalogue.
3. Select Add Product.
4. Enter product details.
5. Enter product identifier.
6. Select category.
7. Enter selling price.
8. Enter cost price if known.
9. Configure stock tracking.
10. Review information.
11. Save.
12. Display confirmation.
13. Return to product catalogue or open product details.

## 12.2 Edit Product

Workflow:

1. Search for product.
2. Open product details.
3. Select Edit.
4. Modify permitted fields.
5. Validate changes.
6. Save.
7. Display updated details.

Important rule:

Editing a product's current selling price must not silently rewrite historical sale prices.

## 12.3 Deactivate Product

Workflow:

1. Open product details.
2. Select Deactivate.
3. Display confirmation.
4. Explain any consequences.
5. Confirm.
6. Mark product inactive.
7. Preserve historical transactions.

---

# 13. INVENTORY RECEIVING WORKFLOW

## 13.1 Receiving Stock

Workflow:

1. Open Inventory.
2. Select Stock Receiving.
3. Select supplier.
4. Select existing purchase order or create an authorised receipt.
5. Add products.
6. Enter quantities received.
7. Enter accepted quantities.
8. Record damaged or missing quantities.
9. Review receipt.
10. Confirm receipt.
11. Backend validates transaction.
12. Inventory movements are created.
13. Stock balances update.
14. Receipt confirmation is displayed.

## 13.2 Receiving Validation

Before confirmation:

- Supplier must be valid where required.
- Product identifiers must be valid.
- Quantities must be valid.
- Accepted quantities must not exceed received quantities.
- Required approval must be present.

## 13.3 Failed Receiving

If the operation fails:

- No partial inventory update should be presented as successful.
- The user must be informed.
- The receipt must remain recoverable where possible.
- Retrying must not create duplicate stock movements.

---

# 14. POINT OF SALE WORKFLOW

## 14.1 Main POS Interaction

The POS should prioritise speed and clarity.

Suggested screen structure:

- Product search.
- Product selection area.
- Cart.
- Customer selection.
- Discount controls.
- Payment controls.
- Transaction summary.
- Complete Sale action.

## 14.2 Standard Cash Sale

Workflow:

1. Open POS.
2. Search for product.
3. Add product to cart.
4. Adjust permitted quantity.
5. Repeat for additional items.
6. Select customer or walk-in customer.
7. Review total.
8. Select payment method.
9. Enter payment amount.
10. Review change where applicable.
11. Confirm sale.
12. Backend validates authority, stock and payment.
13. Sale is committed.
14. Inventory is updated.
15. Financial records are created.
16. Receipt is generated.
17. User receives completion confirmation.

## 14.3 Sale Confirmation

Before completing a sale, display:

- Items.
- Quantities.
- Prices.
- Discounts.
- Total.
- Payment method.
- Amount received.
- Change or outstanding amount.

The confirmation must be clear enough to prevent accidental completion.

## 14.4 Sale Completion

After successful completion:

- Display receipt number.
- Display transaction result.
- Offer receipt printing.
- Provide a New Sale action.
- Preserve a link to the completed transaction.

The user must not be allowed to accidentally submit the same sale twice.

## 14.5 Interrupted Sale

If a sale is interrupted before completion:

- Preserve a draft or recoverable cart where practical.
- Clearly distinguish draft from completed sale.
- Do not deduct stock until the transaction is committed according to the sales rules.

---

# 15. CASH SESSION WORKFLOW

## 15.1 Open Cash Session

1. Open POS.
2. Select Open Cash Session.
3. Enter opening cash.
4. Review amount.
5. Confirm.
6. Session becomes active.

## 15.2 Close Cash Session

1. Select Close Cash Session.
2. Display expected cash.
3. Enter actual cash counted.
4. Calculate variance.
5. Request explanation if configured.
6. Confirm closure.
7. Record final session summary.

## 15.3 Cash Session Rules

- A user must have permission to open or close sessions.
- Closing a session must not delete its transactions.
- Cash variance must be visible to authorised users.
- A closed session must not be silently reopened or altered.

---

# 16. CUSTOMER ACCOUNT WORKFLOW

## 16.1 Create Customer

1. Open Customers.
2. Select Add Customer.
3. Enter customer information.
4. Validate required fields.
5. Save.
6. Open customer details.

## 16.2 Credit Sale

1. Open POS.
2. Add products.
3. Select customer.
4. Select account or credit payment option.
5. Validate credit authority and limits.
6. Display outstanding amount.
7. Confirm.
8. Record the sale and customer receivable.
9. Generate receipt or account transaction document.

Credit sales must not bypass configured authority limits.

## 16.3 Record Customer Payment

1. Open customer details.
2. Open outstanding balance.
3. Select Record Payment.
4. Enter payment amount.
5. Select payment method.
6. Allocate payment.
7. Review updated balance.
8. Confirm.
9. Save payment transaction.

---

# 17. PRINTING JOB WORKFLOW

## 17.1 Register Job

1. Open Printing and Orders.
2. Select New Job.
3. Select existing customer or create customer.
4. Enter job description.
5. Select services.
6. Enter quantities and specifications.
7. Add production notes.
8. Estimate price.
9. Save as received or quotation pending.

## 17.2 Quotation and Confirmation

1. Open job.
2. Review requested work.
3. Prepare quotation.
4. Present quotation to customer.
5. Record acceptance or rejection.
6. Confirm accepted job.
7. Move job into production queue.

## 17.3 Production

1. Open production queue.
2. Select job.
3. Review instructions.
4. Start production.
5. Update status.
6. Perform quality check.
7. Mark ready for collection.

## 17.4 Collection

1. Open jobs awaiting collection.
2. Select job.
3. Confirm collection or delivery.
4. Record outstanding payment or payment completion.
5. Complete job.
6. Preserve transaction history.

## 17.5 Production Failure

If production fails:

- The job must remain visible.
- The failure must be recorded where appropriate.
- The operator may return the job to production.
- The user must not falsely mark the job complete.

---

# 18. QUOTATION WORKFLOW

## 18.1 Create Quotation

1. Open Quotations.
2. Select New Quotation.
3. Select customer.
4. Add products or services.
5. Enter quantities.
6. Review pricing.
7. Set validity period where applicable.
8. Save.
9. Preview or export quotation.

## 18.2 Accept Quotation

1. Open quotation.
2. Record customer acceptance.
3. Validate quotation status.
4. Convert into an order or sale as appropriate.
5. Preserve original quotation reference.

## 18.3 Reject or Expire

A rejected or expired quotation must remain in historical records.

It must not be treated as a completed sale.

---

# 19. EXPENSE MANAGEMENT WORKFLOW

## 19.1 Record Expense

1. Open Finance.
2. Select Expenses.
3. Select Add Expense.
4. Enter description.
5. Select expense category.
6. Enter amount.
7. Select date.
8. Select payment method or cash account.
9. Attach supporting evidence if available.
10. Review.
11. Submit or post according to authority.
12. Display confirmation.

## 19.2 Expense Correction

Posted expenses must not be silently edited.

Corrections must use an authorised adjustment or reversal process.

---

# 20. PROCUREMENT WORKFLOW

## 20.1 Create Purchase Order

1. Open Procurement.
2. Select Purchase Orders.
3. Select New Purchase Order.
4. Select supplier.
5. Add products.
6. Enter requested quantities.
7. Review expected costs.
8. Submit for approval if required.
9. Confirm approved purchase order.

## 20.2 Receive Goods

1. Open purchase order.
2. Select Receive Goods.
3. Enter quantities received.
4. Record discrepancies.
5. Accept eligible quantities.
6. Confirm receipt.
7. Update inventory.
8. Update purchase order status.

## 20.3 Procurement Restrictions

Purchase order creation must not automatically:

- Increase stock.
- Record supplier payment.
- Mark goods as received.
- Create a completed financial payment.

Each operation must be represented by its own appropriate business transaction.

---

# 21. BACKUP AND RESTORE WORKFLOW

## 21.1 Create Backup

1. Open Administration.
2. Select Backup and Recovery.
3. Select Create Backup.
4. Display backup destination.
5. Confirm operation.
6. Perform backup.
7. Verify backup integrity.
8. Display result.
9. Record backup activity.

## 21.2 Restore Backup

1. Open Backup and Recovery.
2. Select Restore.
3. Select backup file.
4. Validate compatibility.
5. Verify backup integrity.
6. Display warning.
7. Request explicit confirmation.
8. Preserve current data through a recovery safeguard where practical.
9. Perform restoration.
10. Verify restored database and required files.
11. Display result.

## 21.3 Restore Restrictions

- Restoration requires appropriate authority.
- The application must not restore an unverified backup silently.
- The application must not delete current business data before validating the restore path.
- The system must provide a recovery procedure if restoration fails.

---

# 22. SEARCH AND RECORD NAVIGATION

## 22.1 Global Search

Global search should help users locate permitted business records.

Possible search targets:

- Products.
- Customers.
- Suppliers.
- Sales.
- Printing jobs.
- Purchase orders.

V1 may implement search independently in each module before introducing a complete unified search service.

## 22.2 Search Behaviour

Search should support:

- Partial text matching.
- Identifiers.
- Product codes.
- Customer names.
- Transaction references.

## 22.3 Filters

Lists should support appropriate filters.

Examples:

- Date.
- Status.
- Category.
- Customer.
- Supplier.
- User.

## 22.4 Sorting

Lists should support relevant sorting options.

Examples:

- Newest first.
- Oldest first.
- Name.
- Price.
- Quantity.
- Status.

## 22.5 Pagination

Large datasets must use bounded result loading.

The application should preserve search and filter state when opening and returning from a record.

---

# 23. DIALOGS, MODALS AND OVERLAYS

## 23.1 Dialog Types

Doku should standardise:

- Information dialogs.
- Warning dialogs.
- Confirmation dialogs.
- Error dialogs.
- Form dialogs.
- Selection dialogs.
- Approval dialogs.

## 23.2 Confirmation Dialogs

Use confirmation dialogs for consequential actions.

Examples:

- Completing a sale.
- Approving a refund.
- Posting an expense.
- Confirming stock adjustment.
- Cancelling an active order.
- Restoring a backup.

## 23.3 Dialog Content

A confirmation dialog should explain:

- What will happen.
- Which record is affected.
- Any important consequences.
- What the user is confirming.

## 23.4 Dialog Buttons

Use clear action labels.

Preferred:

- Confirm Sale.
- Approve Refund.
- Restore Backup.
- Cancel Order.

Avoid ambiguous labels such as Yes and No when the action has financial or operational consequences.

## 23.5 Modal Behaviour

- Modal dialogs should not appear without a meaningful purpose.
- Important background information should remain understandable.
- Dialogs should support keyboard focus.
- Escape may close non-critical dialogs.
- Escape must not silently discard consequential operations.

---

# 24. KEYBOARD AND MOUSE INTERACTION

## 24.1 General Interaction

Doku V1 must support ordinary desktop interaction:

- Mouse navigation.
- Keyboard navigation.
- Text entry.
- Selection.
- Scrolling.
- Form submission.
- Dialog control.

## 24.2 Proposed Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| Ctrl + 1 | Command Centre |
| Ctrl + 2 | POS |
| Ctrl + 3 | Inventory |
| Ctrl + 4 | Customers |
| Ctrl + 5 | Printing and Orders |
| Ctrl + 6 | Finance |
| Ctrl + F | Search current module |
| Ctrl + S | Save current editable form |
| Ctrl + N | Create new record where supported |
| Ctrl + P | Print or open print preview where supported |
| Ctrl + Z | Undo supported draft editing |
| Escape | Close eligible dialog or cancel current interaction |
| F1 | Open contextual help |

Shortcuts must not conflict with standard text-editing behaviour.

The active screen must determine which actions are appropriate.

## 24.3 POS Keyboard Interaction

The POS should support efficient keyboard use.

Potential shortcuts:

- Focus product search.
- Add selected product.
- Remove selected cart item.
- Focus payment.
- Complete sale.

The final shortcut assignments must be tested against the actual KivyMD interface and common operating-system conventions.

## 24.4 Mouse Interaction

- Buttons must have clear click targets.
- Tables should support row selection.
- Double-click may open record details where consistent.
- Destructive actions must not be triggered by accidental double-clicks.

## 24.5 Shortcut Configuration

V1 may use fixed defaults.

Future versions may support user-configurable shortcuts.

---

# 25. NOTIFICATION AND ACTIVITY CENTRE

## 25.1 Notification Categories

- Operational.
- Inventory.
- Financial.
- Printing.
- Approval.
- System.
- Backup.
- AI service.

## 25.2 Notification Behaviour

Notifications should:

- Identify the event.
- Identify its time.
- Link to the relevant record where permitted.
- Respect access permissions.
- Avoid displaying sensitive information unnecessarily.

## 25.3 Pending Approvals

The Activity Centre should provide access to authorised pending approvals.

Examples:

- Refund requests.
- Stock adjustment requests.
- Purchase approvals.
- Expense approvals.

## 25.4 Activity History

Recent activity may include:

- Sales completed.
- Stock received.
- Jobs updated.
- Expenses recorded.
- Users added.
- Backups created.

Activity history and security audit records are related but distinct.

The Activity Centre is a user-facing operational view. The audit system is the authoritative record of important actions.

---

# 26. DOKU ASSISTANT INTERACTION

## 26.1 Assistant Access

The assistant should be accessible from the global application shell.

## 26.2 Supported V1 Interactions

Examples:

- "How do I add a product?"
- "Show me today's sales."
- "Help me prepare a quotation."
- "Explain why this product is low in stock."
- "Help me write a business letter."

## 26.3 Action Proposals

When the assistant proposes a business action, it should display:

- Proposed action.
- Target record.
- Relevant values.
- Expected result.
- Required authority.
- Confirmation requirement.

## 26.4 Execution

The assistant must not bypass the normal business services.

A permitted AI-assisted action follows:

1. Interpret request.
2. Identify relevant context.
3. Prepare proposed action.
4. Validate user permissions.
5. Display preview.
6. Obtain approval where required.
7. Execute through the authorised business service.
8. Validate the result.
9. Report the outcome.

## 26.5 AI Failure

If the assistant is unavailable:

- Business modules remain accessible.
- Ordinary workflows remain functional.
- Users receive a clear availability message.

---

# 27. OFFLINE AND FAILURE INTERACTION

## 27.1 Connection Status

The interface should distinguish:

- Local backend available.
- Local backend unavailable.
- Internet unavailable.
- AI provider unavailable.
- External integration unavailable.

Internet loss must not be confused with local database failure.

## 27.2 Local Backend Failure

If the local backend is unavailable:

1. Display a connection warning.
2. Prevent new operations that require durable backend transactions.
3. Preserve recoverable user input where possible.
4. Offer a retry mechanism.
5. Restore normal operations when the backend becomes available.

## 27.3 External Service Failure

If an external service is unavailable:

- Identify the unavailable capability.
- Keep unrelated local functions available.
- Avoid repeatedly blocking the user.
- Allow a controlled retry.

## 27.4 Transaction Retry

Retryable operations must use suitable idempotency protection.

The application must not create duplicate sales, payments or stock movements because a user pressed a button again after a timeout.

## 27.5 Unsaved Input Recovery

Where practical, forms should preserve draft input after:

- A temporary connection failure.
- A recoverable validation error.
- Accidental navigation.
- A recoverable application interruption.

Sensitive data must not be stored in an unsafe temporary location.

---

# 28. CONFIRMATION AND APPROVAL BEHAVIOUR

## 28.1 Confirmation Levels

### Level 1: Ordinary Action

Examples:

- Open screen.
- Search records.
- View details.

No confirmation required.

### Level 2: Reversible Change

Examples:

- Edit a draft.
- Change a non-critical preference.

Save confirmation may be sufficient.

### Level 3: Consequential Business Action

Examples:

- Complete a sale.
- Confirm stock receiving.
- Submit a purchase order.

Display a review or confirmation step.

### Level 4: Restricted or Sensitive Action

Examples:

- Approve a refund.
- Post a financial adjustment.
- Restore a database.
- Change user permissions.

Require appropriate permission and explicit confirmation.

## 28.2 Approval Requests

Approval requests must contain enough information for an authorised person to make an informed decision.

## 28.3 Approval Separation

Where required by business policy, the user requesting an action must not approve their own request.

This separation must be enforced by backend authority rules.

## 28.4 Approval History

The system should record:

- Requesting user.
- Approving or rejecting user.
- Decision.
- Time.
- Reason where applicable.

---

# 29. ACCESSIBILITY AND FOCUS MANAGEMENT

## 29.1 Keyboard Accessibility

Users must be able to navigate important screens using the keyboard.

## 29.2 Focus Indicators

The active input or selected control must be visually identifiable.

## 29.3 Logical Focus Order

The tab order should follow the natural workflow of the screen.

For example, a POS payment form should move through:

Payment Method
    → Amount Received
    → Reference
    → Review
    → Confirm

## 29.4 Validation Focus

When validation fails, focus should move to the first relevant invalid field where practical.

## 29.5 Visual Accessibility

The application should provide:

- Readable text.
- Clear contrast.
- Distinguishable statuses.
- Consistent icon meanings.
- Scalable interface elements.

Colour must not be the only method used to communicate a status.

---

# 30. INTERACTION LOGGING AND PRIVACY

## 30.1 Operational Events

The system may record important events such as:

- Transaction completion.
- Approval.
- Stock adjustment.
- Backup.
- Restore.
- Permission changes.

## 30.2 UI Telemetry

V1 should not require detailed tracking of every mouse movement or keystroke.

## 30.3 Sensitive Information

Logs must avoid unnecessarily recording:

- Passwords.
- Authentication tokens.
- Full payment credentials.
- Sensitive customer information.
- Private document contents.

## 30.4 Transparency

Business owners and authorised administrators must be able to understand the types of operational activities being recorded.

Audit logging must not become covert employee monitoring.

---

# 31. ERROR HANDLING

## 31.1 Error Categories

- Validation error.
- Permission error.
- Network error.
- Local service error.
- Database error.
- Hardware error.
- External provider error.
- Unexpected application error.

## 31.2 User Messages

Messages should be understandable.

Example:

Poor:
"HTTP 500 Internal Server Error."

Preferred:
"The sale could not be completed because the local business service encountered an error. No completed sale has been recorded. Please retry or contact your administrator."

## 31.3 Technical Diagnostics

Detailed technical information should be available in protected logs.

The user interface should not expose secrets, internal tokens or sensitive implementation information.

## 31.4 Recovery

Every critical workflow must have a documented failure and recovery path.

---

# 32. V1 ACCEPTANCE CRITERIA

## 32.1 Navigation

- Users can access enabled modules.
- Restricted screens are protected.
- Navigation history works.
- Unsaved changes are handled safely.
- Invalid routes do not crash the application.

## 32.2 POS

- Products can be added to a cart.
- Quantities and totals update correctly.
- Payment information is validated.
- Completed sales are not duplicated.
- Receipts can be generated.
- Refunds follow authority rules.

## 32.3 Inventory

- Products can be located.
- Stock receiving works.
- Stock adjustments are authorised.
- Stock movements are traceable.
- Failed operations do not leave partial stock updates.

## 32.4 Printing

- Jobs can be registered.
- Quotations can be prepared.
- Job statuses can be updated.
- Production failures are visible.
- Collection can be recorded.

## 32.5 Finance

- Expenses can be recorded.
- Customer balances can be reviewed.
- Financial transactions remain traceable.
- Posted financial records cannot be silently overwritten.

## 32.6 System

- Local service failure is communicated.
- Internet failure does not unnecessarily disable local business functions.
- Backup and restore workflows are controlled.
- Keyboard and mouse navigation work.
- Error messages are understandable.

## 32.7 AI

- Assistant actions follow normal authority rules.
- AI failure does not disable essential business functions.
- AI-generated suggestions remain distinguishable from verified business records.

---

# 33. FUTURE INTERACTION CAPABILITIES

The following interaction capabilities are part of the broader Doku vision but are not mandatory for V1.

## 33.1 Advanced Workspace Management

- Detachable components.
- Floating panels.
- Multiple independent windows.
- Multi-monitor movement.
- Saved multi-monitor arrangements.
- AI-assisted workspace organisation.

## 33.2 Conversational Navigation

Users may eventually say:

- "Open the inventory receiving screen."
- "Show me customers with outstanding balances."
- "Move the printing queue to my second monitor."

## 33.3 Intelligent Workflow Assistance

Doku may eventually:

- Recommend next actions.
- Identify workflow bottlenecks.
- Detect incomplete operations.
- Prepare approval requests.
- Coordinate authorised tasks.

## 33.4 Autonomous Operations

Advanced DAIS agents may eventually coordinate approved operational workflows.

All autonomy must remain governed by business permissions, authority limits and human oversight.

---

# 34. FINAL INTERACTION ARCHITECTURE

Doku V1 must provide a consistent navigation and interaction environment that connects its business functions.

The architecture is built around:

1. A persistent global application shell.
2. Centralised navigation management.
3. Permission-aware routes.
4. Predictable screen transitions.
5. Connected business workflows.
6. Standardised dialogs and confirmations.
7. Reliable transaction feedback.
8. Recoverable errors.
9. Local-first operation.
10. Controlled AI assistance.

The purpose is to make Doku feel like one intelligent business operating environment.

A user should be able to move from a customer record to a sale, from a sale to a receipt, from a stock movement to a supplier transaction, and from a printing job to its payment without losing context or compromising the integrity of the business records.

Doku must make complex business operations understandable, consistent and manageable.

END OF DOCUMENT

DOKUAI
DOKU V1 UI NAVIGATION AND WORKFLOW INTERACTION SPECIFICATION
