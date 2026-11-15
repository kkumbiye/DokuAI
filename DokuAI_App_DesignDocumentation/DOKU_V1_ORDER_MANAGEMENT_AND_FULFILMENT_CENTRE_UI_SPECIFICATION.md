# **Next document: Order Management & Fulfilment Centre**

This specification establishes the shared order lifecycle across Doku. It connects POS, Printing, Inventory, Procurement, Finance, Customer Centre and Operations without duplicating the specialised workflows already defined in those centres.

**Filename:** `DOKU_V1_ORDER_MANAGEMENT_AND_FULFILMENT_CENTRE_UI_SPECIFICATION.md`

````
# Doku V1 — Order Management & Fulfilment Centre UI Specification

**Document ID:** DOKU-V1-UI-ORD-001  
**Product:** Doku  
**Division:** Doku Business Environment  
**Document Type:** Desktop UI Design Specification  
**Version:** 1.0  
**Status:** Design Specification  
**Platform:** Windows Desktop (KivyMD)  
**Backend:** Local Django + Django REST Framework  
**Architecture:** Doku Platform Core Architecture (DPCA) and Doku Platform Integration Architecture (DPIA)  
**Primary Audience:** Business owners, managers, sales personnel, order coordinators, fulfilment staff and authorised administrators.

---

# 1. Document Purpose

## 1.1 Purpose

This document defines the user interface and interaction design for the Doku V1 Order Management & Fulfilment Centre.

The Centre provides a unified environment for managing customer orders throughout their lifecycle, from initial enquiry and quotation through order confirmation, processing, fulfilment, payment coordination, collection or delivery, and after-sales handling.

It acts as the shared operational layer connecting the business functions responsible for completing customer orders.

The Centre must support different business operating models, including:

- Retail businesses.
- Stationery and printing businesses.
- Wholesale suppliers.
- Supermarkets.
- Hardware and building materials businesses.
- Clothing retailers.
- Restaurants and food businesses.
- General service businesses.
- Businesses operating multiple branches.
- Businesses offering a combination of products and services.

The Centre must be configurable according to the active Business Profile.

## 1.2 Core Design Principle

An order is a business commitment that may involve several departments, systems, employees, resources and activities.

Doku must provide one coherent view of that commitment.

For example, a customer order from a stationery and printing business may involve:

1. A customer requests 500 printed flyers.
2. A quotation is prepared.
3. The customer accepts the quotation.
4. The order is confirmed.
5. Paper and other required materials are checked.
6. A printing job is created.
7. Production is scheduled.
8. The printing operator completes the job.
9. Quality assurance is performed.
10. The customer is notified.
11. Payment is collected.
12. The completed order is handed over.
13. The order is closed.

The customer should not have to navigate multiple unrelated systems to understand the status of their order.

The business should not have to manually reconstruct an order's progress from separate records.

Doku must provide a unified order record with specialised operational activities linked to it.

## 1.3 Relationship with Other Doku Centres

The Order Management & Fulfilment Centre does not replace the specialised centres.

| Doku Centre | Responsibility |
|---|---|
| POS Terminal | Retail sales, checkout, payment collection and receipts |
| Printing Centre | Print job intake, file inspection, production and print-specific quality control |
| Inventory Centre | Product catalogue, stock availability, reservations and stock movements |
| Procurement Centre | Supplier purchasing and replenishment |
| Customer Centre | Customer profiles, relationships, history and communication |
| Finance Centre | Invoices, receivables, payments, refunds and financial records |
| Operations Centre | Operational coordination, task allocation and workflow monitoring |
| Administration & Workforce Centre | Employees, responsibilities and workforce administration |
| Fleet & Logistics Centre | Delivery planning and vehicle-related fulfilment where enabled |
| Business Intelligence Centre | Order performance, fulfilment analysis and business reporting |

The Order Management Centre coordinates the overall lifecycle and provides a shared operational view.

---

# 2. Product Objectives

## 2.1 Primary Objectives

The Centre must:

1. Provide a unified order register.
2. Support different order types and business profiles.
3. Manage quotations and customer order confirmation.
4. Track order progress across departments.
5. Coordinate picking, packing, production and service delivery.
6. Display product and service availability.
7. Identify stock and resource dependencies.
8. Track deadlines and expected completion dates.
9. Coordinate quality assurance and customer approval.
10. Connect orders to invoices, payments and outstanding balances.
11. Coordinate collection and delivery.
12. Support cancellations, returns, refunds and after-sales cases.
13. Maintain a complete order activity history.
14. Identify delayed, blocked and at-risk orders.
15. Allow authorised employees to manage their assigned responsibilities.
16. Provide business owners and managers with order performance visibility.

## 2.2 Operational Goals

The Centre should reduce:

- Lost customer orders.
- Forgotten customer commitments.
- Unrecorded quotations.
- Delayed fulfilment.
- Incorrect order quantities.
- Missing stock and material dependencies.
- Poor communication between departments.
- Unauthorised order changes.
- Incomplete customer handovers.
- Disputes over order status.
- Unrecorded cancellations and refunds.

## 2.3 Non-Goals

The Centre is not intended to become:

- A replacement POS interface.
- A replacement printing production interface.
- A replacement inventory management interface.
- A replacement accounting system.
- A replacement procurement system.
- A full fleet management application.

It coordinates these functions through shared order records and service integrations.

---

# 3. Design Principles

## 3.1 One Order Identity

Every order must have a unique, persistent order identifier.

The identifier must remain stable throughout the order lifecycle.

Example:

`ORD-2026-000125`

The identifier must be searchable throughout Doku.

## 3.2 Unified Order Record

An order must maintain a shared record containing:

- Order identity.
- Customer identity.
- Order type.
- Order origin.
- Ordered products and services.
- Quantities.
- Prices.
- Discounts.
- Taxes where configured.
- Fulfilment requirements.
- Responsible employees.
- Branch or business location.
- Financial references.
- Operational status.
- Expected completion date.
- Activity history.
- Supporting documents.
- Approval records.

Specialised centres may maintain their own detailed records, but those records must reference the shared order identity.

## 3.3 Workflow-Aware Interface

The interface must adapt to the order's current stage.

A newly received order requires different actions from an order awaiting collection.

Doku must display relevant actions rather than presenting every possible operation simultaneously.

## 3.4 Human-Controlled Decisions

AI may:

- Identify delayed orders.
- Recommend task assignments.
- Suggest completion dates.
- Detect missing information.
- Recommend alternative stock.
- Identify fulfilment risks.
- Draft customer notifications.

AI must not independently:

- Approve unauthorised discounts.
- Change agreed prices without authority.
- Cancel customer commitments.
- Issue refunds.
- Approve its own financial actions.
- Override stock controls.
- Release restricted orders.
- Change employee permissions.

Actions with financial, contractual or operational consequences must follow the applicable Authority and Approval policies.

## 3.5 Progressive Complexity

The interface must support:

- Simple mode for small businesses.
- Professional mode for growing businesses.
- Advanced mode for larger organisations.

The underlying order model remains consistent.

---

# 4. Global Centre Layout

## 4.1 Centre Structure

The Order Management & Fulfilment Centre uses the established Doku desktop shell.

Its primary regions are:

1. Centre Navigation Panel.
2. Centre Header.
3. Order Command Bar.
4. Main Workspace.
5. Contextual Information Panel.
6. Doku Intelligence Panel.
7. Notification and Activity Integration.

## 4.2 Centre Navigation Panel

Navigation items:

| Navigation Item | Purpose |
|---|---|
| Order Overview | Summary of current order activity |
| All Orders | Complete order register |
| My Orders | Orders assigned to the current employee |
| Quotations | Draft and issued quotations |
| Awaiting Confirmation | Quotations and orders requiring customer confirmation |
| Processing | Orders currently being processed |
| Fulfilment | Picking, packing, production and service delivery |
| Quality Assurance | Orders awaiting inspection or approval |
| Ready for Collection | Completed orders awaiting customer collection |
| Delivery | Orders requiring delivery |
| Completed | Successfully fulfilled orders |
| Exceptions | Blocked, delayed and at-risk orders |
| Returns & After-Sales | Returns, refunds, complaints and service cases |
| Order Reports | Operational reports and analysis |
| Settings | Order workflow and Centre configuration |

Navigation visibility must respect user permissions and the active Business Profile.

## 4.3 Centre Header

The header displays:

- Centre name.
- Active organisation.
- Active branch.
- Current business context.
- Order status summary.
- Search access.
- View selector.
- Filter controls.
- Refresh and synchronisation status.

## 4.4 Order Command Bar

The command bar provides context-aware actions.

Primary actions:

- Create Order.
- Create Quotation.
- Find Customer.
- Search Orders.
- Import Orders.
- Export Orders.
- Assign Orders.
- Print Order Documents.
- Refresh.

Actions requiring elevated permissions must be hidden or disabled according to the user's authority.

---

# 5. Order Overview Dashboard

## 5.1 Purpose

The Order Overview is the Centre's operational landing page.

It provides a consolidated view of orders requiring attention and orders progressing through the business.

## 5.2 Dashboard Layout

The dashboard contains the following zones.

### Zone A — Order Performance

Display:

- Total orders today.
- Orders this week.
- Orders this month.
- Confirmed orders.
- Completed orders.
- Cancelled orders.
- Outstanding orders.

Values must be calculated from authoritative order records.

### Zone B — Order Pipeline

Display the number of orders in each major lifecycle stage.

Example:

| Stage | Count |
|---|---:|
| Quotation | 12 |
| Awaiting Confirmation | 5 |
| Confirmed | 18 |
| Processing | 14 |
| Quality Assurance | 4 |
| Ready for Collection | 9 |
| Out for Delivery | 3 |
| Completed | 42 |

Selecting a stage opens the corresponding filtered order register.

### Zone C — Orders Requiring Attention

Display:

- Overdue orders.
- Orders approaching deadlines.
- Orders awaiting customer approval.
- Orders blocked by stock shortages.
- Orders awaiting employee assignment.
- Orders awaiting quality assurance.
- Orders awaiting payment.
- Orders awaiting collection.
- Orders with unresolved exceptions.

Each item must provide a direct route to the affected order.

### Zone D — Recent Orders

Display the most recently created or updated orders.

### Zone E — Fulfilment Workload

Display:

- Orders awaiting processing.
- Orders currently in production.
- Orders awaiting picking.
- Orders awaiting packing.
- Orders awaiting quality assurance.
- Orders ready for collection.
- Orders awaiting delivery.

### Zone F — Financial Overview

Display order-related financial indicators:

- Confirmed order value.
- Quoted value.
- Amount invoiced.
- Amount received.
- Outstanding balances.
- Refunds pending.
- Orders awaiting payment.

These figures are summaries, not replacements for Finance Centre accounting records.

### Zone G — Doku Intelligence Briefing

Doku may highlight:

- Unusual order volume.
- Increasing fulfilment delays.
- Frequent stock-related order interruptions.
- Orders at risk of missing their deadlines.
- Unusually high cancellation rates.
- Repeated customer complaints.
- Fulfilment capacity constraints.

Each intelligence finding must include supporting evidence and a link to the relevant records.

## 5.3 Dashboard Views

The dashboard supports:

- Overview.
- Sales Orders.
- Fulfilment.
- Production.
- Customer Service.
- Financial Commitments.
- Exceptions.

The selected view must respect user permissions.

---

# 6. Unified Order Register

## 6.1 Purpose

The Order Register is the primary interface for finding and managing customer orders.

It must support high-volume order management without becoming visually overwhelming.

## 6.2 Register Layout

The register uses a structured data table.

Recommended columns:

| Column | Description |
|---|---|
| Order ID | Unique order identifier |
| Customer | Customer or organisation |
| Order Type | Retail, wholesale, printing, service, etc. |
| Date Created | Order creation date |
| Required Date | Requested completion date |
| Branch | Responsible branch |
| Order Value | Current agreed order value |
| Payment Status | Financial payment position |
| Fulfilment Status | Operational progress |
| Assigned To | Responsible employee |
| Priority | Normal, urgent or critical |
| Last Updated | Latest order activity |

Users may customise visible columns.

## 6.3 Register Controls

Provide:

- Search.
- Advanced filtering.
- Sorting.
- Column visibility.
- Column ordering.
- Saved filters.
- Bulk selection.
- Bulk assignment.
- Export.
- Pagination or virtualised loading.

## 6.4 Search

Search must support:

- Order ID.
- Customer name.
- Customer phone number.
- Product or service.
- Invoice reference.
- Quotation reference.
- Printing job reference.
- Employee assignment.
- Delivery reference.

Search results must respect the user's data access permissions.

## 6.5 Filters

Filters include:

- Date range.
- Order type.
- Order status.
- Fulfilment status.
- Payment status.
- Customer.
- Branch.
- Department.
- Employee.
- Priority.
- Delivery or collection.
- Overdue status.
- Exception status.

Multiple filters may be combined.

## 6.6 Saved Views

Users may save frequently used register configurations.

Examples:

- My Active Orders.
- Orders Due Today.
- Overdue Orders.
- Printing Orders.
- Wholesale Orders.
- Awaiting Payment.
- Ready for Collection.
- Branch Orders.

Saved views are personal by default.

Authorised users may publish organisation-wide views.

---

# 7. Order Creation

## 7.1 Purpose

The Order Creation workflow provides a consistent way to register customer commitments.

Orders may originate from:

- Direct customer requests.
- POS transactions.
- Printing Centre.
- Wholesale enquiries.
- Customer Centre.
- Online channels when enabled.
- Imported records.
- Approved integrations.
- Internal staff entry.

The system must preserve the original source of an order.

## 7.2 Creation Entry Points

The user may initiate order creation from:

- Order Management Centre.
- Customer Centre.
- POS Terminal.
- Printing Centre.
- Global Command Bar.
- Approved external integration.

When initiated from another Centre, Doku should carry forward relevant context.

For example, an order created from a customer profile should automatically reference that customer.

## 7.3 Order Creation Wizard

The creation process should use progressive steps.

### Step 1 — Customer

Fields:

- Existing customer.
- Create new customer.
- Walk-in customer.
- Organisation or business customer.
- Customer contact.
- Phone number.
- Email where available.
- Delivery address.
- Customer reference.

Customer selection must link to the Customer Centre record.

Doku must avoid silently creating duplicate customer records.

### Step 2 — Order Type

Available types depend on the active Business Profile.

Examples:

- Retail.
- Wholesale.
- Printing.
- Service.
- Delivery.
- Custom.
- Mixed products and services.

A business may support more than one type.

### Step 3 — Products and Services

Allow users to add:

- Products.
- Services.
- Custom line items where authorised.
- Labour or service charges.
- Delivery charges.
- Additional fees.

Each line item must contain:

- Item reference where available.
- Description.
- Quantity.
- Unit.
- Unit price.
- Discount.
- Tax configuration where applicable.
- Line total.

Products and services must reference the Universal Product and Service View.

### Step 4 — Fulfilment Requirements

Fields may include:

- Fulfilment method.
- Required completion date.
- Requested collection date.
- Requested delivery date.
- Delivery address.
- Special instructions.
- Production requirements.
- Packaging requirements.
- Customer approval requirements.

Available fields must adapt to the order type.

### Step 5 — Assignment

Optional assignment fields:

- Responsible employee.
- Department.
- Branch.
- Fulfilment team.
- Priority.

Assignment does not automatically grant additional permissions.

### Step 6 — Review

Display:

- Customer details.
- Order items.
- Quantities.
- Prices.
- Discounts.
- Charges.
- Estimated totals.
- Fulfilment instructions.
- Required date.
- Order source.
- Assignment.

The user must review the complete order before submission.

### Step 7 — Save or Confirm

Available actions:

- Save Draft.
- Save as Quotation.
- Submit for Approval.
- Confirm Order.
- Cancel.

The available actions depend on the user's authority and whether the customer has accepted the commitment.

## 7.4 Draft Orders

Draft orders:

- Are not confirmed customer commitments.
- May be edited by authorised users.
- Must be distinguishable from confirmed orders.
- Must have an activity history.
- Must not reserve stock unless a specific authorised reservation action is performed.

## 7.5 Order Validation

Before saving or confirming, Doku must validate:

- Customer information.
- Product and service references.
- Quantities.
- Price values.
- Discount authority.
- Required fulfilment information.
- Branch and department context.
- Duplicate submission risks.
- Applicable workflow requirements.

Validation errors must explain how to correct the problem.

---

# 8. Quotation Management

## 8.1 Purpose

The Quotation workspace manages proposed prices and customer offers before an order becomes a confirmed commitment.

## 8.2 Quotation Register

Columns:

- Quotation ID.
- Customer.
- Date issued.
- Expiry date.
- Quotation value.
- Status.
- Prepared by.
- Approval status.
- Linked order.

## 8.3 Quotation Statuses

Suggested statuses:

- Draft.
- Awaiting Internal Approval.
- Approved.
- Issued.
- Viewed.
- Accepted.
- Rejected.
- Expired.
- Converted to Order.
- Withdrawn.

## 8.4 Quotation Details

Display:

- Customer information.
- Quoted products and services.
- Quantities.
- Unit prices.
- Discounts.
- Charges.
- Estimated tax.
- Total quotation value.
- Validity period.
- Terms and conditions.
- Delivery or collection requirements.
- Notes.
- Prepared-by information.

## 8.5 Quotation Actions

- Edit Draft.
- Request Approval.
- Approve.
- Generate PDF.
- Print.
- Send to Customer through an enabled communication channel.
- Record Customer Acceptance.
- Record Customer Rejection.
- Revise.
- Duplicate.
- Withdraw.
- Convert to Order.

## 8.6 Quotation Conversion

When a quotation is accepted:

1. Doku verifies that it is still valid.
2. The accepted quotation is preserved.
3. An order is created using the agreed quotation details.
4. The order references the originating quotation.
5. Required fulfilment workflows are initiated.
6. The quotation status changes to Converted to Order.

The system must not silently modify agreed quotation values during conversion.

Any changes must be explicitly recorded and authorised.

---

# 9. Order Details Workspace

## 9.1 Purpose

The Order Details workspace is the central record for a specific customer order.

It must provide a complete view of the order without requiring users to open every related Centre.

## 9.2 Layout

Recommended regions:

**Header**
- Order ID.
- Customer.
- Order status.
- Fulfilment status.
- Payment status.
- Priority.
- Required date.

**Main Content**
- Order summary.
- Items and services.
- Fulfilment progress.
- Assignment.
- Financial summary.
- Customer instructions.

**Contextual Panel**
- Customer information.
- Related documents.
- Related operational records.
- Doku Intelligence.
- Recent activity.

## 9.3 Order Tabs

| Tab | Content |
|---|---|
| Overview | Main order information |
| Items | Products and services |
| Fulfilment | Processing and completion |
| Tasks | Assigned activities |
| Financials | Quotes, invoices, payments and balances |
| Customer | Customer details and relevant history |
| Documents | Supporting files and generated documents |
| Communication | Customer communication history where enabled |
| Activity | Complete order activity timeline |
| Related Records | Linked POS, printing, inventory and other records |

## 9.4 Order Summary

Display:

- Order identifier.
- Customer.
- Order type.
- Order source.
- Creation date.
- Required completion date.
- Current branch.
- Responsible employee.
- Total agreed value.
- Payment position.
- Fulfilment method.
- Current status.

## 9.5 Order Items

Each line item displays:

- Item name.
- Description.
- Quantity ordered.
- Quantity fulfilled.
- Quantity outstanding.
- Unit price.
- Discount.
- Line total.
- Fulfilment status.

Where partial fulfilment is enabled, the interface must distinguish fulfilled and outstanding quantities.

## 9.6 Related Records

The workspace may display links to:

- POS transaction.
- Quotation.
- Invoice.
- Payment.
- Printing job.
- Inventory reservation.
- Stock movement.
- Purchase request.
- Delivery record.
- Return.
- Refund.
- Customer support case.

Related records must retain their own authoritative identities.

---

# 10. Order Lifecycle and Status Management

## 10.1 Purpose

The lifecycle model provides a consistent way to understand order progress.

Different order types may use different workflows, but they must share a common high-level lifecycle.

## 10.2 Proposed High-Level Lifecycle

```text
ENQUIRY
   |
   v
QUOTATION
   |
   v
CUSTOMER CONFIRMATION
   |
   v
ORDER CONFIRMED
   |
   v
FULFILMENT PLANNING
   |
   v
PROCESSING
   |
   v
QUALITY ASSURANCE
   |
   v
READY FOR HANDOVER
   |
   v
COLLECTION / DELIVERY
   |
   v
COMPLETED
   |
   v
AFTER-SALES
````

Not every order requires every stage.

For example, a normal retail POS transaction may move directly from sale to completed.

A custom printing order may require production and quality assurance.

## **10.3 Proposed Order Statuses**

| Status                | Meaning                                    |
| --------------------- | ------------------------------------------ |
| Draft                 | Order is being prepared                    |
| Quotation             | Customer offer is being prepared           |
| Awaiting Confirmation | Customer acceptance is required            |
| Awaiting Approval     | Internal approval is required              |
| Confirmed             | Customer commitment has been accepted      |
| Planning              | Fulfilment requirements are being arranged |
| Processing            | Work is underway                           |
| On Hold               | Processing is temporarily paused           |
| Partially Fulfilled   | Some items have been completed             |
| Quality Assurance     | Completed work is being checked            |
| Ready for Collection  | Customer can collect the order             |
| Awaiting Delivery     | Delivery is being arranged                 |
| Out for Delivery      | Order has been dispatched                  |
| Completed             | Required fulfilment has been completed     |
| Cancelled             | Order has been cancelled                   |
| Closed                | Administrative lifecycle has been closed   |

These statuses are proposed defaults. Business Profiles may define additional specialised states.

## **10.4 Separate Status Dimensions**

Doku must not use one status field to represent every aspect of an order.

At minimum, the interface must distinguish:

**Order Status**

- Draft.
- Confirmed.
- On Hold.
- Cancelled.
- Completed.
- Closed.

**Fulfilment Status**

- Not Started.
- Planning.
- Processing.
- Partially Fulfilled.
- Quality Assurance.
- Ready.
- Dispatched.
- Fulfilled.

**Payment Status**

- Not Invoiced.
- Unpaid.
- Partially Paid.
- Paid.
- Overpaid.
- Refund Pending.
- Refunded.
- Financial Exception.

**Approval Status**

- Not Required.
- Pending.
- Approved.
- Rejected.
- Withdrawn.

This separation prevents misleading situations.

For example, an order can be fully paid but not yet fulfilled.

An order can also be fully fulfilled but still have an outstanding balance.

## **10.5 Status Transition Rules**

Every status transition must be validated by the backend.

The system must check:

- Whether the transition is allowed.
- Whether required information exists.
- Whether approvals are complete.
- Whether the user has authority.
- Whether related workflows are ready.
- Whether the transition has already been processed.

The UI must display clear reasons when a transition is blocked.

## **10.6 On-Hold Orders**

When an order is placed on hold, the user must provide:

- Reason.
- Responsible person.
- Expected review date where appropriate.
- Relevant notes.

Possible reasons:

- Customer requested delay.
- Stock shortage.
- Awaiting supplier.
- Awaiting payment.
- Awaiting approval.
- Equipment failure.
- Production issue.
- Delivery issue.

Resuming an order must be recorded in the activity history.

# **11. Fulfilment Planning**

## **11.1 Purpose**

Fulfilment Planning coordinates the work required to complete an order.

It determines:

- What must be done.
- Which resources are required.
- Which department is responsible.
- Who will perform the work.
- What dependencies exist.
- When the work should be completed.

## **11.2 Fulfilment Overview**

Display:

- Order requirements.
- Required items.
- Required services.
- Available stock.
- Reserved stock.
- Stock shortages.
- Required materials.
- Production dependencies.
- Responsible department.
- Assigned employees.
- Planned completion date.

## **11.3 Fulfilment Methods**

The system should support:

- Immediate retail fulfilment.
- Picking and packing.
- Production.
- Printing.
- Customisation.
- Service delivery.
- Customer collection.
- Business delivery.
- External fulfilment integration.

The available methods depend on the Business Profile.

## **11.4 Fulfilment Plan**

A fulfilment plan may contain several tasks.

Example:

```
Order ORD-2026-000125

1. Verify customer requirements
2. Check material availability
3. Reserve paper stock
4. Create printing job
5. Prepare production schedule
6. Print materials
7. Inspect finished output
8. Package completed order
9. Notify customer
10. Record collection
```

Each task must support:

- Task identifier.
- Description.
- Assigned employee.
- Responsible department.
- Priority.
- Due date.
- Dependencies.
- Status.
- Completion notes.
- Supporting documents.

Tasks must integrate with the Operations Centre and Task Inbox.

## **11.5 Dependency Management**

Doku must identify tasks that cannot proceed until another activity is complete.

Example:

A printing task cannot start if required paper is unavailable.

A delivery cannot be dispatched if the order has not passed required quality checks.

A customer handover may require payment or an authorised credit arrangement.

Blocked tasks must show the blocking reason.

## **11.6 Planning Recommendations**

Doku Intelligence may recommend:

- Task allocation.
- Production scheduling.
- Alternative stock.
- Supplier replenishment.
- Deadline adjustments.
- Workload balancing.

Recommendations must be distinguishable from confirmed operational decisions.

# **12. Stock Reservation and Availability**

## **12.1 Purpose**

The Order Management Centre must provide visibility into whether products and materials required by an order are available.

Inventory remains authoritative for stock quantities and stock movements.

## **12.2 Availability Display**

For each stock-controlled line item, display:

- On-hand quantity.
- Available quantity.
- Reserved quantity.
- Required quantity.
- Outstanding quantity.
- Expected replenishment where known.

## **12.3 Stock Reservation**

Where enabled, an authorised user may reserve stock for an order.

The interface must show:

- Quantity requested.
- Quantity available.
- Quantity reserved.
- Reservation location.
- Reservation expiry or review date where configured.

## **12.4 Reservation Rules**

The UI must distinguish:

- Stock on hand.
- Available stock.
- Reserved stock.
- Allocated stock.
- Stock awaiting receipt.

The system must prevent duplicate reservations and over-allocation.

Reservation and release operations must be processed through Inventory services.

## **12.5 Stock Shortages**

When required stock is unavailable:

1. Display the shortage.
2. Identify affected order items.
3. Show available alternatives where configured.
4. Show expected replenishment information where available.
5. Offer an authorised purchase request workflow.
6. Record the selected resolution.

Doku must not automatically substitute products without appropriate customer and business approval.

# **13. Picking and Packing**

## **13.1 Purpose**

The Picking and Packing workspace supports businesses that fulfil orders by selecting and preparing physical goods.

It may be used by:

- Retailers.
- Wholesale suppliers.
- Supermarkets.
- Hardware businesses.
- Stationery businesses.
- Other stock-based operations.

## **13.2 Picking Queue**

Display:

- Order ID.
- Customer.
- Branch.
- Picking priority.
- Required date.
- Number of items.
- Assigned picker.
- Picking status.

## **13.3 Picking Workspace**

The picking screen displays:

- Order items.
- Required quantities.
- Storage location.
- Available quantity.
- Picked quantity.
- Outstanding quantity.
- Item notes.

Each item may be marked:

- Not Started.
- Picked.
- Partially Picked.
- Unavailable.
- Exception.

## **13.4 Picking Confirmation**

Picking confirmation must record:

- Employee.
- Date and time.
- Quantity picked.
- Source location.
- Any shortage.
- Relevant notes.

The system must prevent a user from marking more items as picked than the available authorised quantity.

## **13.5 Packing Workspace**

Display:

- Picked items.
- Packing status.
- Package count.
- Packaging materials.
- Weight or dimensions where applicable.
- Special handling instructions.
- Customer delivery or collection method.

## **13.6 Packing Completion**

The user may:

- Confirm package preparation.
- Record package count.
- Attach packing notes.
- Print packing slips.
- Generate package labels where supported.
- Mark the order ready for handover.

## **13.7 V1 Scope**

Basic picking and packing workflows should be supported where required.

Advanced warehouse optimisation, barcode-directed picking and complex multi-warehouse wave picking may be deferred.

# **14. Production and Service Fulfilment**

## **14.1 Purpose**

This section coordinates work that must be produced or performed before an order can be completed.

Examples:

- Printing.
- Document production.
- Graphic design.
- Customised products.
- Repair services.
- Special orders.
- Assembly.
- Other configured services.

## **14.2 Production Overview**

Display:

- Order ID.
- Production reference.
- Work description.
- Required quantity.
- Planned start.
- Expected completion.
- Responsible team.
- Current production status.
- Dependencies.
- Priority.

## **14.3 Specialised Centre Integration**

The Order Management Centre must link to the appropriate specialised workspace.

For printing:

- Open Printing Job.
- View file inspection.
- View production settings.
- View print queue.
- View production progress.
- View print-specific quality assurance.

For other configured production activities:

\- Open the relevant production or service component.

The Order Management Centre should not duplicate detailed production controls.

## **14.4 Production Progress**

The order-level view should show a concise progress summary.

Example:

```
Printing Job: PRN-2026-000045

Status: In Production
Required Quantity: 500
Completed Quantity: 320
Outstanding Quantity: 180
Expected Completion: 3:30 PM
Responsible Employee: Assigned Operator
```

## **14.5 Production Exceptions**

Display:

- Equipment failure.
- Material shortage.
- Production delay.
- Incorrect output.
- Customer-requested changes.
- Rework requirement.

Exceptions must be linked to the relevant operational record.

# **15. Quality Assurance**

## **15.1 Purpose**

Quality Assurance ensures that an order meets the applicable requirements before customer handover.

Not all orders require formal quality checks.

Business Profiles and order types determine when QA is necessary.

## **15.2 QA Queue**

Display:

- Order ID.
- Customer.
- Order type.
- QA requirement.
- Responsible employee.
- Submission date.
- Required completion date.
- Current QA status.

## **15.3 QA Workspace**

The interface should display:

- Original customer requirements.
- Order items.
- Required quantities.
- Completed quantities.
- Relevant production or picking records.
- Inspection checklist.
- Supporting files.
- Previous QA results.

## **15.4 Inspection Outcomes**

Suggested outcomes:

- Passed.
- Passed with Notes.
- Failed.
- Rework Required.
- Awaiting Customer Approval.

## **15.5 QA Checklist**

The checklist must adapt to the business activity.

Example for printing:

- Correct document.
- Correct page count.
- Correct paper size.
- Correct orientation.
- Correct colour settings.
- Correct quantity.
- Acceptable print quality.
- Correct finishing.
- Correct packaging.

Example for wholesale goods:

- Correct products.
- Correct quantities.
- Acceptable condition.
- Packaging intact.
- Required accessories included.

## **15.6 Failed QA**

When QA fails:

1. Record the failure reason.
2. Identify affected items.
3. Assign corrective work.
4. Return the relevant task to processing.
5. Preserve the original inspection record.
6. Reinspect after correction.

Failed QA must not be silently overwritten by a later successful result.

# **16. Customer Approval and Order Changes**

## **16.1 Purpose**

Some orders require customer approval before work proceeds.

Examples:

- Design proofs.
- Customised products.
- Special quotations.
- Production samples.
- Changes to specifications.

## **16.2 Approval Queue**

Display:

- Order ID.
- Customer.
- Approval type.
- Submitted date.
- Approval deadline.
- Current status.
- Responsible employee.

## **16.3 Approval Actions**

Where supported, authorised employees may:

- Record customer approval.
- Record customer rejection.
- Request clarification.
- Submit a revised version.
- Record approval notes.

Customer approval may be recorded through:

- In-person confirmation.
- Signed document.
- Approved digital channel.
- Other configured evidence.

The system must record the method and evidence of approval.

## **16.4 Order Amendments**

An amendment may include:

- Quantity changes.
- Product substitutions.
- Specification changes.
- Price changes.
- Delivery changes.
- Completion date changes.
- Customer instruction changes.

The amendment interface must show:

- Original value.
- Proposed value.
- Reason.
- Requesting person.
- Approval requirement.
- Approval status.
- Effective date.

The system must preserve the previous agreed order state.

It must not overwrite the historical commitment without an auditable amendment.

# **17. Invoicing and Payment Coordination**

## **17.1 Purpose**

The Order Management Centre provides visibility into financial obligations associated with an order.

Finance Centre remains authoritative for financial records and calculations.

## **17.2 Financial Summary**

Display:

- Agreed order value.
- Invoiced amount.
- Amount paid.
- Outstanding balance.
- Credit applied.
- Refund amount.
- Payment status.

## **17.3 Financial Actions**

Depending on permissions and integration, users may:

- Create Invoice.
- View Invoice.
- Record Payment.
- Open POS Checkout.
- View Payment History.
- Request Refund.
- View Customer Balance.
- Open Finance Centre.

These actions must invoke the relevant financial services.

## **17.4 Deposits and Partial Payments**

Where supported, the interface must display:

- Required deposit.
- Deposit received.
- Remaining amount.
- Payment milestones.
- Due dates.

Partial payment must not automatically imply fulfilment completion.

## **17.5 Customer Credit**

For customers with authorised credit arrangements, display:

- Credit account status.
- Available credit where supported.
- Existing balance.
- New order exposure.
- Applicable credit terms.

Credit decisions must follow the business's authority rules.

## **17.6 Financial Consistency**

The Centre must not independently calculate authoritative accounting balances.

It must consume financial values from Finance services.

Any discrepancy must be presented as a financial exception requiring investigation.

# **18. Collection and Handover**

## **18.1 Purpose**

This workspace manages completed orders awaiting collection by the customer.

## **18.2 Collection Queue**

Display:

- Order ID.
- Customer.
- Contact details.
- Completion date.
- Collection deadline.
- Package count.
- Payment status.
- Collection status.

## **18.3 Collection Verification**

Before handover, the interface should display:

- Customer identity or authorised representative.
- Order details.
- Quantity and package summary.
- Payment requirement.
- Outstanding balance.
- Special handover instructions.

Where required, the employee must verify that the person collecting the order is authorised.

## **18.4 Collection Confirmation**

The confirmation process records:

- Order ID.
- Collecting person.
- Employee handling handover.
- Date and time.
- Quantity or package count handed over.
- Payment confirmation reference where relevant.
- Signature or evidence where enabled.
- Handover notes.

## **18.5 Collection Status**

Suggested statuses:

- Awaiting Collection.
- Collection Scheduled.
- Partially Collected.
- Collected.
- Collection Exception.

## **18.6 Uncollected Orders**

Doku may identify orders that remain uncollected beyond a configured period.

The system may recommend a customer notification.

It must not automatically dispose of, cancel or otherwise release customer property without an approved policy and authorised action.

# **19. Delivery Management Integration**

## **19.1 Purpose**

This workspace coordinates orders that must be delivered.

Fleet & Logistics Centre remains responsible for advanced vehicle, driver and route management.

## **19.2 Delivery Queue**

Display:

- Order ID.
- Customer.
- Delivery address.
- Required date.
- Delivery priority.
- Delivery status.
- Assigned driver.
- Assigned vehicle where applicable.
- Dispatch status.

## **19.3 Delivery Information**

Display:

- Customer contact.
- Delivery address.
- Location instructions.
- Packages.
- Delivery charges.
- Special handling.
- Delivery time window.
- Proof-of-delivery requirement.

## **19.4 Delivery Statuses**

Suggested statuses:

- Delivery Required.
- Awaiting Scheduling.
- Scheduled.
- Ready for Dispatch.
- Dispatched.
- Out for Delivery.
- Delivered.
- Failed Delivery.
- Returned to Business.

## **19.5 Proof of Delivery**

Where enabled, record:

- Recipient.
- Date and time.
- Employee or driver.
- Signature.
- Photo evidence.
- Delivery notes.
- Failed delivery reason.

Evidence must be handled according to the business's privacy and retention policies.

## **19.6 Delivery Exceptions**

Examples:

- Incorrect address.
- Customer unavailable.
- Vehicle breakdown.
- Damaged package.
- Failed handover.
- Delivery delay.

The exception must link to the order and any relevant logistics record.

## **19.7 V1 Scope**

The first release should support basic delivery assignment and status tracking where required.

Advanced GPS tracking, automatic route optimisation and fleet telematics belong to the future Fleet & Logistics Centre.

# **20. Returns, Refunds and After-Sales**

## **20.1 Purpose**

The Centre must provide a unified way to manage issues that arise after an order has been placed or completed.

## **20.2 After-Sales Workspace**

Navigation:

- Return Requests.
- Approved Returns.
- Refund Requests.
- Exchanges.
- Complaints.
- Warranty Cases.
- Service Follow-ups.

Only relevant categories should appear for the active Business Profile.

## **20.3 Return Request**

Fields:

- Original order.
- Customer.
- Item or service.
- Quantity.
- Reason.
- Date requested.
- Condition.
- Supporting evidence.
- Requested resolution.

## **20.4 Return Reasons**

Examples:

- Incorrect product.
- Damaged product.
- Defective product.
- Incorrect quantity.
- Customer changed mind.
- Service quality issue.
- Order specification issue.
- Other.

## **20.5 Return Assessment**

Display:

- Original order details.
- Original transaction.
- Item condition.
- Return policy.
- Warranty information where applicable.
- Requested resolution.
- Assessment notes.

## **20.6 Return Outcomes**

Possible outcomes:

- Accepted.
- Rejected.
- Partial Acceptance.
- Exchange Approved.
- Repair Required.
- Refund Requested.
- Further Investigation Required.

## **20.7 Refund Workflow**

The UI may initiate a refund request through Finance or POS services.

It must display:

- Original payment.
- Refund amount requested.
- Refund reason.
- Approval status.
- Refund transaction reference.
- Completion status.

Refunds must not be recorded as completed until the authoritative financial service confirms the transaction.

## **20.8 Exchange Workflow**

An exchange must reference:

- Original order.
- Returned item.
- Replacement item.
- Quantity.
- Price difference.
- Additional payment or refund.
- Approval.
- New fulfilment requirement.

## **20.9 Complaints and Service Cases**

The interface must support:

- Complaint description.
- Customer expectations.
- Assigned employee.
- Investigation notes.
- Resolution.
- Follow-up date.
- Customer communication history.
- Closure reason.

## **20.10 After-Sales History**

All cases must remain linked to the original order and customer record.

The system must preserve the history of the original transaction.

# **21. Order Exceptions and Risk Management**

## **21.1 Purpose**

The Exceptions workspace identifies orders that cannot progress normally or may fail to meet customer commitments.

## **21.2 Exception Categories**

- Stock shortage.
- Supplier delay.
- Missing customer information.
- Awaiting approval.
- Production delay.
- Failed quality assurance.
- Payment issue.
- Customer dispute.
- Delivery failure.
- Equipment failure.
- Employee assignment issue.
- Data synchronisation issue.
- External integration failure.

## **21.3 Exception Register**

Columns:

- Exception ID.
- Order ID.
- Customer.
- Exception type.
- Severity.
- Detected date.
- Responsible person.
- Expected resolution.
- Current status.

## **21.4 Exception Details**

Display:

- Description.
- Related order.
- Root cause where known.
- Affected items.
- Operational impact.
- Financial impact where available.
- Responsible person.
- Resolution plan.
- Activity history.

## **21.5 Exception Resolution**

Possible actions:

- Assign.
- Escalate.
- Place Order on Hold.
- Request Approval.
- Create Task.
- Contact Customer.
- Open Related Centre.
- Record Resolution.
- Close Exception.

## **21.6 Risk Indicators**

Doku Intelligence may identify:

- Orders approaching deadlines.
- Orders with no recent activity.
- Orders blocked by dependencies.
- Repeated production failures.
- High-value orders at risk.
- Repeated customer complaints.
- Unusual cancellation patterns.

Predictions must include their evidence and uncertainty.

# **22. Order Activity Timeline and Audit History**

## **22.1 Purpose**

Every order must maintain a chronological history of significant actions.

## **22.2 Activity Events**

Examples:

- Order created.
- Customer assigned.
- Quotation issued.
- Quotation accepted.
- Order confirmed.
- Order amended.
- Discount approved.
- Stock reserved.
- Fulfilment task created.
- Employee assigned.
- Production started.
- QA completed.
- Invoice issued.
- Payment recorded.
- Order dispatched.
- Order collected.
- Order completed.
- Return requested.
- Refund approved.

## **22.3 Timeline Display**

Each event should show:

- Event description.
- Actor.
- Date and time.
- Source Centre.
- Related record.
- Relevant notes.
- Approval reference where applicable.

## **22.4 Audit Requirements**

The system must preserve:

- Original values.
- Updated values.
- Actor identity.
- Timestamp.
- Reason for sensitive changes.
- Approval record.
- Source service.

Historical records must not be silently overwritten.

The UI must distinguish ordinary activity entries from security-relevant audit records.

# **23. Order Documents and Attachments**

## **23.1 Purpose**

The Centre provides access to documents associated with orders.

## **23.2 Supported Documents**

Examples:

- Quotations.
- Order confirmations.
- Invoices.
- Receipts.
- Packing slips.
- Delivery notes.
- Customer specifications.
- Design proofs.
- Approval evidence.
- Return forms.
- Warranty documents.
- Supporting photographs.

## **23.3 Document Management**

Users may:

- View.
- Preview.
- Download.
- Print.
- Attach.
- Replace where authorised.
- Generate.
- Export.

## **23.4 File Security**

Files must:

- Be stored using approved Doku file management services.
- Be checked according to security policy.
- Respect file access permissions.
- Be linked to the relevant order.
- Maintain appropriate version history.

Doku must not execute customer-provided files automatically.

## **23.5 Document Generation**

Generated documents must use approved templates and authoritative order data.

Examples:

- Quotation PDF.
- Order confirmation.
- Packing slip.
- Collection receipt.
- Delivery note.
- Return confirmation.

Financial documents must use Finance Centre services where required.

# **24. Customer Communication**

## **24.1 Purpose**

The Centre provides visibility into customer communication associated with an order.

It does not replace the full Customer Centre or future Communication & Collaboration Centre.

## **24.2 Communication Events**

Examples:

- Quotation sent.
- Quotation accepted.
- Order confirmation sent.
- Production update sent.
- Customer approval requested.
- Completion notification sent.
- Collection reminder sent.
- Delivery update sent.
- After-sales response sent.

## **24.3 Communication Channels**

Channels may include:

- In-person communication records.
- Phone call records.
- Email.
- SMS.
- Supported messaging integrations.
- Customer portal notifications where available.

Availability depends on configured providers.

## **24.4 Communication History**

Display:

- Date and time.
- Channel.
- Sender.
- Recipient.
- Message category.
- Delivery status where supported.
- Related document.
- Employee responsible.

## **24.5 Communication Permissions**

Users must only access communication records permitted by their role.

Sensitive customer information must not be exposed unnecessarily.

## **24.6 Customer Notification Suggestions**

Doku may suggest notifications when:

- An order is delayed.
- A quotation is nearing expiry.
- Production is completed.
- An order is ready for collection.
- Delivery has been dispatched.
- Additional customer information is required.

Sending communications must respect business approval and channel configuration.

# **25. Order Assignment and Workforce Coordination**

## **25.1 Purpose**

The Centre must provide a clear view of responsibility for each order.

## **25.2 Assignment Types**

An order may be assigned to:

- An individual employee.
- A department.
- A team.
- A branch.
- A fulfilment group.

## **25.3 Assignment Interface**

Display:

- Assigned employee.
- Assigned department.
- Assigned branch.
- Assignment date.
- Due date.
- Assignment status.
- Workload indicators where available.

## **25.4 Reassignment**

Authorised users may reassign orders.

The system must record:

- Previous assignment.
- New assignment.
- Reason.
- Person making the change.
- Timestamp.

## **25.5 Responsibility Model**

Order responsibility must not imply unlimited authority.

For example:

An employee may be responsible for completing an order but may not have authority to:

- Approve a discount.
- Change the agreed price.
- Issue a refund.
- Approve customer credit.
- Cancel a high-value order.

These controls remain under Doku Authority Service.

## **25.6 My Orders**

The My Orders view displays:

- Orders assigned to the employee.
- Orders requiring action.
- Tasks due today.
- Overdue tasks.
- Blocked orders.
- Recently completed orders.

# **26. Multi-Branch Order Management**

## **26.1 Purpose**

The Centre must support organisations operating multiple branches.

## **26.2 Branch Context**

Every order must identify its responsible business context.

Relevant fields:

- Organisation.
- Legal entity where applicable.
- Branch.
- Department.
- Order source.
- Responsible employee.

## **26.3 Cross-Branch Orders**

Where authorised, orders may be:

- Created at one branch.
- Fulfilled at another branch.
- Collected at a different branch.
- Delivered from a different location.

The system must preserve the distinction between:

- Originating branch.
- Responsible branch.
- Fulfilment branch.
- Collection branch.
- Delivery branch.

## **26.4 Cross-Branch Transfers**

Where stock or fulfilment resources must move between branches, the Centre should link to the appropriate Inventory or Logistics workflow.

It must not treat a cross-branch transfer as a simple stock quantity change.

## **26.5 Management Views**

Authorised managers may view:

- Orders by branch.
- Outstanding orders.
- Fulfilment delays.
- Branch workload.
- Order value.
- Customer commitments.
- Cross-branch fulfilment activity.

Access must respect organisation hierarchy and Authority rules.

# **27. Order Intelligence**

## **27.1 Purpose**

Doku Intelligence provides contextual assistance across the order lifecycle.

It must use authoritative order and operational records.

## **27.2 Intelligence Capabilities**

### **Order Monitoring**

Identify:

- Delayed orders.
- Inactive orders.
- Orders approaching deadlines.
- Unassigned orders.
- Orders with unresolved exceptions.

### **Fulfilment Analysis**

Identify:

- Repeated bottlenecks.
- Slow processing stages.
- Stock-related delays.
- Production capacity issues.
- Delivery delays.

### **Customer Intelligence**

Where authorised, identify:

- Repeat orders.
- Customer order patterns.
- Outstanding customer commitments.
- Frequent complaints.
- Customer communication requirements.

### **Financial Intelligence**

Highlight:

- High-value outstanding orders.
- Orders with unusual discount levels.
- Orders awaiting payment.
- Refund exceptions.
- Potential financial inconsistencies.

AI must not replace authoritative accounting calculations.

### **Workload Intelligence**

Recommend:

- Task reassignment.
- Workload balancing.
- Priority changes.
- Escalation.

Recommendations must be explainable.

## **27.3 Conversational Commands**

Examples:

- "Show all orders due today."
- "Find orders that are overdue."
- "Which orders are waiting for stock?"
- "Show my active orders."
- "Which orders are ready for collection?"
- "Find orders awaiting customer approval."
- "Show all outstanding wholesale orders."
- "Summarise today's fulfilment problems."
- "Which orders are at risk of missing their deadlines?"

## **27.4 AI Action Restrictions**

Doku may prepare proposed actions.

It must not execute consequential actions without the required authority.

Examples:

- Reassigning work may require managerial permission.
- Cancelling an order requires appropriate approval.
- Issuing a refund requires financial authority.
- Changing agreed prices requires approval.
- Sending external communications must follow configured communication permissions.

## **27.5 Intelligence Evidence**

Every important recommendation should provide:

- Affected order.
- Evidence.
- Data period.
- Relevant operational events.
- Assumptions.
- Confidence or uncertainty.
- Recommended next step.

# **28. Reports and Analytics**

## **28.1 Purpose**

The Centre provides operational reporting and connects to Business Intelligence Centre for deeper analysis.

## **28.2 Standard Reports**

Suggested reports:

1. Daily Order Summary.
2. Weekly Order Summary.
3. Monthly Order Summary.
4. Orders by Status.
5. Orders by Customer.
6. Orders by Branch.
7. Orders by Employee.
8. Orders by Type.
9. Fulfilment Performance.
10. Overdue Orders.
11. Cancelled Orders.
12. Outstanding Orders.
13. Orders Awaiting Collection.
14. Delivery Performance.
15. Returns and Refunds.
16. Customer Order History.

## **28.3 Performance Metrics**

Potential metrics:

- Total orders.
- Confirmed orders.
- Completed orders.
- Average fulfilment time.
- On-time fulfilment rate.
- Order cancellation rate.
- Partial fulfilment rate.
- Return rate.
- Average order value.
- Outstanding order value.
- Average time awaiting customer approval.

Metric definitions must be consistent and documented.

## **28.4 Report Filters**

- Date range.
- Branch.
- Department.
- Employee.
- Customer.
- Order type.
- Fulfilment method.
- Status.

## **28.5 Export**

Supported formats should follow the shared Doku export framework.

Potential formats:

- PDF.
- CSV.
- XLSX.

Export operations must respect permissions and privacy policies.

# **29. Notifications and Task Integration**

## **29.1 Notification Events**

The Centre should publish or consume events for:

- New order.
- Order confirmed.
- Quotation accepted.
- Approval required.
- Assignment received.
- Deadline approaching.
- Order overdue.
- Stock shortage.
- Production completed.
- QA failed.
- QA passed.
- Payment recorded.
- Order ready for collection.
- Delivery dispatched.
- Delivery completed.
- Return requested.
- Refund decision.
- Order exception.

## **29.2 Notification Delivery**

Notifications must integrate with:

- Notification & Activity Centre.
- Task Inbox.
- Operations Centre.
- Doku Assistant.

## **29.3 Notification Controls**

Users may configure permitted notification preferences.

Business-critical notifications must follow organisation policy and cannot be silently suppressed where they are required for accountability.

## **29.4 Task Integration**

Order-related tasks must link directly to the relevant order.

Completing a task must update the appropriate workflow through authorised services.

A task completion must not automatically imply that the entire order is complete.

# **30. Settings and Configuration**

## **30.1 Purpose**

The Order Management settings area controls Centre-specific behaviour.

## **30.2 Configuration Categories**

### **General Settings**

- Order numbering.
- Default order type.
- Default branch.
- Default priority.
- Order search settings.

### **Workflow Settings**

- Enabled statuses.
- Permitted transitions.
- Required approvals.
- Default task templates.
- Fulfilment workflow templates.
- Required QA stages.

### **Quotation Settings**

- Default validity period.
- Quotation templates.
- Approval thresholds.
- Revision rules.

### **Fulfilment Settings**

- Default fulfilment methods.
- Collection settings.
- Delivery settings.
- Picking and packing requirements.
- Reservation rules.

### **Financial Integration**

- Invoice requirements.
- Deposit rules.
- Payment milestones.
- Credit visibility.
- Refund approval requirements.

Financial rules must remain governed by Finance services and Authority policies.

### **Notification Settings**

- Event subscriptions.
- Escalation rules.
- Deadline alerts.
- Customer notification templates.

### **Branch Settings**

- Branch-level order assignment.
- Cross-branch fulfilment.
- Branch-specific numbering where permitted.
- Branch-level visibility.

## **30.3 Configuration Authority**

Configuration changes must follow Doku Authority Service.

The system must record important configuration changes.

# **31. Permissions and Access Control**

## **31.1 General Principle**

Access must be governed by Identity, Organisation and Authority services.

The Centre must not implement an independent permission system that bypasses Doku Platform Core.

## **31.2 Suggested Roles**

These are role templates, not fixed system identities.

| Role                     | Typical Responsibilities                         |
| ------------------------ | ------------------------------------------------ |
| Business Owner           | Full business oversight and authorised approvals |
| Business Manager         | Order oversight and operational coordination     |
| Sales Officer            | Customer orders and quotations                   |
| Order Coordinator        | Order administration and workflow coordination   |
| Fulfilment Officer       | Picking, packing and fulfilment                  |
| Production Operator      | Assigned production activities                   |
| Quality Officer          | Quality inspection                               |
| Cashier                  | Payment and POS-related actions                  |
| Delivery Coordinator     | Delivery preparation and assignment              |
| Customer Service Officer | Customer enquiries and after-sales               |
| Branch Manager           | Branch order oversight                           |
| Auditor                  | Read-only authorised review                      |

## **31.3 Permission Categories**

Permissions should distinguish:

- View Orders.
- Create Orders.
- Edit Draft Orders.
- Confirm Orders.
- Cancel Orders.
- Amend Confirmed Orders.
- Create Quotations.
- Approve Quotations.
- Issue Quotations.
- Assign Orders.
- Reassign Orders.
- Reserve Stock.
- Manage Fulfilment.
- Confirm Picking.
- Confirm Packing.
- Submit QA.
- Approve QA.
- Confirm Collection.
- Manage Delivery.
- Request Refund.
- Approve Refund.
- View Financial Information.
- Export Order Data.
- Manage Order Configuration.

## **31.4 Separation of Duties**

Where appropriate, the system should prevent a user from approving their own sensitive transaction.

Examples:

- A quotation requiring approval should be approved by an authorised person other than its preparer where separation of duties is configured.
- A refund request may require a separate approver.
- A high-value order amendment may require managerial approval.

## **31.5 Visibility and Action Permissions**

The ability to view an order does not automatically grant permission to change it.

The ability to complete a task does not automatically grant authority to approve its financial consequences.

# **32. Offline Operation and Synchronisation**

## **32.1 Purpose**

Doku V1 must support local-first operation.

The Order Management Centre should remain usable during temporary internet interruptions.

## **32.2 Offline Capabilities**

Depending on the active deployment and local configuration, users should be able to:

- View locally available orders.
- Create draft orders.
- Update permitted local records.
- View cached customer information.
- Record local fulfilment activity.
- Prepare quotations.
- Continue eligible workflows.

## **32.3 Restricted Offline Actions**

Some actions may require online or authoritative validation.

Examples:

- External payment confirmation.
- External customer communication.
- Cloud-dependent integrations.
- Centralised approval.
- Cross-branch coordination when remote data is unavailable.

The UI must clearly indicate when an action is unavailable offline.

## **32.4 Synchronisation Status**

Display:

- Local changes pending.
- Last successful synchronisation.
- Synchronisation in progress.
- Synchronisation failure.
- Conflict requiring resolution.

## **32.5 Conflict Handling**

The system must not silently overwrite conflicting order changes.

Potential conflicts include:

- Two users changing the same order.
- Customer amendment after production starts.
- Conflicting assignments.
- Branch-level changes.
- Duplicate order submissions.

Conflict resolution must use the relevant service's domain rules.

## **32.6 Idempotency**

Repeated submission of the same request must not create duplicate orders, duplicate payments or duplicate fulfilment records.

The backend must implement appropriate idempotency controls.

# **33. Data Model and UI Concepts**

The UI must consume authoritative data through Doku APIs.

The following concepts are proposed for implementation alignment.

## **33.1 Core Entities**

| Entity                    | Purpose                                |
| ------------------------- | -------------------------------------- |
| Order                     | Main customer commitment               |
| OrderLine                 | Product or service line                |
| OrderType                 | Business-specific order classification |
| OrderStatus               | High-level lifecycle state             |
| FulfilmentStatus          | Fulfilment progress                    |
| PaymentStatus             | Financial position                     |
| Quotation                 | Proposed customer offer                |
| QuotationLine             | Quoted product or service              |
| OrderAmendment            | Auditable order change                 |
| FulfilmentPlan            | Planned activities                     |
| FulfilmentTask            | Individual work item                   |
| StockReservationReference | Link to inventory reservation          |
| PickingRecord             | Picking activity reference             |
| PackingRecord             | Packing activity reference             |
| ProductionReference       | Link to production record              |
| QualityInspection         | QA record                              |
| CustomerApproval          | Approval evidence                      |
| CollectionRecord          | Customer handover record               |
| DeliveryReference         | Link to delivery record                |
| ReturnRequest             | Return case                            |
| RefundReference           | Financial refund reference             |
| ExchangeRecord            | Exchange activity                      |
| OrderException            | Operational exception                  |
| OrderAttachment           | Document reference                     |
| OrderCommunication        | Communication reference                |
| OrderActivity             | Lifecycle activity                     |
| OrderAssignment           | Responsibility assignment              |

These concepts do not require all records to be stored in one database table or one Django application.

Service ownership must follow DPCA and DPIA.

## **33.2 Order Identity**

Every order must have:

- Internal immutable identifier.
- Human-readable order number.
- Organisation identifier.
- Branch context.
- Creation timestamp.
- Originating service or channel.

Human-readable numbering may be configurable.

The immutable identifier remains the authoritative reference.

## **33.3 Financial References**

The order must reference financial records rather than duplicating financial authority.

Examples:

- Invoice ID.
- Payment ID.
- Refund ID.
- POS transaction ID.
- Customer account reference.

## **33.4 Related Operational References**

The order may reference:

- Inventory reservations.
- Printing jobs.
- Production tasks.
- Procurement requests.
- Delivery records.
- Customer support cases.

Related records must maintain their own ownership and lifecycle.

# **34. API and Service Integration**

## **34.1 Integration Principle**

The Centre must communicate with backend services through documented Doku APIs.

KivyMD UI components must not directly manipulate database records.

## **34.2 Required Integrations**

| Service                        | Responsibility                         |
| ------------------------------ | -------------------------------------- |
| Identity Service               | User identity                          |
| Organisation Service           | Business and branch context            |
| Authority Service              | Permissions and approvals              |
| Data Service                   | Authoritative business data access     |
| Configuration Service          | Workflow configuration                 |
| Customer Service               | Customer records                       |
| Product and Inventory Services | Product and stock information          |
| POS Service                    | Sales and payment references           |
| Printing Service               | Printing job references                |
| Finance Service                | Invoices, payments and refunds         |
| Procurement Service            | Purchasing dependencies                |
| Operations Service             | Tasks and workflow coordination        |
| Notification Service           | Alerts and notifications               |
| Document Service               | Order documents and attachments        |
| Trust Service                  | Audit and integrity                    |
| Synchronisation Service        | Offline and multi-node synchronisation |
| Intelligence Gateway           | AI-assisted analysis                   |

## **34.3 API Operations**

Proposed logical operations:

```
GET    /api/v1/orders/
POST   /api/v1/orders/
GET    /api/v1/orders/{order_id}/
PATCH  /api/v1/orders/{order_id}/

POST   /api/v1/orders/{order_id}/confirm/
POST   /api/v1/orders/{order_id}/cancel/
POST   /api/v1/orders/{order_id}/hold/
POST   /api/v1/orders/{order_id}/resume/

GET    /api/v1/orders/{order_id}/activity/
GET    /api/v1/orders/{order_id}/fulfilment/
GET    /api/v1/orders/{order_id}/financials/
GET    /api/v1/orders/{order_id}/documents/

POST   /api/v1/orders/{order_id}/assign/
POST   /api/v1/orders/{order_id}/amendments/
POST   /api/v1/orders/{order_id}/exceptions/

GET    /api/v1/quotations/
POST   /api/v1/quotations/
GET    /api/v1/quotations/{quotation_id}/
POST   /api/v1/quotations/{quotation_id}/issue/
POST   /api/v1/quotations/{quotation_id}/accept/
POST   /api/v1/quotations/{quotation_id}/convert/

GET    /api/v1/fulfilment/queue/
GET    /api/v1/fulfilment/exceptions/
GET    /api/v1/fulfilment/collection/
GET    /api/v1/fulfilment/delivery/

POST   /api/v1/orders/{order_id}/collection/
POST   /api/v1/orders/{order_id}/delivery/

GET    /api/v1/returns/
POST   /api/v1/returns/
GET    /api/v1/returns/{return_id}/
POST   /api/v1/returns/{return_id}/decision/
```

These are logical API proposals. Final endpoints must be reconciled with the existing Doku V1 API Specification and service ownership.

## **34.4 Event Integration**

Potential events:

```
order.created
order.updated
order.confirmed
order.cancelled
order.held
order.resumed
order.amended
order.assigned

quotation.created
quotation.issued
quotation.accepted
quotation.rejected
quotation.expired
quotation.converted

fulfilment.started
fulfilment.progressed
fulfilment.blocked
fulfilment.completed

stock.reservation_created
stock.reservation_released
stock.shortage_detected

production.started
production.completed

quality.inspection_passed
quality.inspection_failed

invoice.issued
payment.received
refund.completed

collection.ready
collection.completed

delivery.scheduled
delivery.dispatched
delivery.completed
delivery.failed

return.requested
return.approved
return.rejected

order.exception_created
order.exception_resolved
```

Events must be versioned, authenticated, idempotently processed and delivered using the established DPIA mechanisms.

## **34.5 Workflow Reliability**

Cross-service workflows must account for:

- Service unavailability.
- Duplicate events.
- Delayed responses.
- Partial completion.
- Retries.
- Cancellation.
- Recovery.
- Auditability.

The system should use persistent workflow state and appropriate saga-style coordination where operations span multiple services.

# **35. UI Component Architecture**

## **35.1 Reusable Components**

Suggested reusable UI components:

| Component                   | Purpose                      |
| --------------------------- | ---------------------------- |
| OrderSummaryCard            | Compact order overview       |
| OrderStatusIndicator        | Order status                 |
| FulfilmentStatusIndicator   | Fulfilment status            |
| PaymentStatusIndicator      | Payment status               |
| ApprovalStatusIndicator     | Approval state               |
| OrderDataTable              | Order register               |
| OrderTimeline               | Activity history             |
| OrderItemTable              | Products and services        |
| OrderProgressPanel          | Lifecycle progress           |
| FulfilmentTaskList          | Assigned fulfilment work     |
| OrderAssignmentPanel        | Employee and team assignment |
| CustomerSummaryPanel        | Customer details             |
| OrderFinancialSummary       | Financial overview           |
| OrderExceptionCard          | Exception information        |
| QuotationPreview            | Quotation preview            |
| PickingChecklist            | Picking interface            |
| PackingChecklist            | Packing interface            |
| QualityChecklist            | QA interface                 |
| CollectionConfirmationPanel | Handover interface           |
| DeliveryStatusPanel         | Delivery summary             |
| ReturnCasePanel             | Returns and after-sales      |
| OrderDocumentViewer         | Document access              |
| OrderActivityFeed           | Recent order events          |

## **35.2 Component Behaviour**

Components must:

- Respect theme settings.
- Support accessibility.
- Follow the Doku Design System.
- Respect Workspace Manager behaviour.
- Support relevant resizing.
- Display loading and error states.
- Support keyboard interaction.
- Avoid embedding business authority rules in presentation logic.

## **35.3 Detachable Components**

Where appropriate, users may detach:

- Order Details.
- Fulfilment Queue.
- Order Timeline.
- Picking Queue.
- QA Queue.
- Exceptions.
- Doku Intelligence.

Detached components must retain the same permissions and business context.

Moving a component to another monitor must not change its authority or data access.

# **36. Workspace Manager Integration**

The Centre must support the established Doku workspace model.

## **36.1 Suggested Workspace Profiles**

### **Order Coordination Workspace**

- Order Register.
- Order Details.
- Order Timeline.
- Assignment Panel.
- Doku Assistant.

### **Fulfilment Workspace**

- Fulfilment Queue.
- Fulfilment Tasks.
- Stock Availability.
- Production Progress.
- Exceptions.

### **Picking and Packing Workspace**

- Picking Queue.
- Order Items.
- Storage Location Information.
- Packing Checklist.

### **Quality Assurance Workspace**

- QA Queue.
- Inspection Checklist.
- Order Requirements.
- Supporting Documents.

### **Customer Handover Workspace**

- Ready for Collection.
- Delivery Queue.
- Payment Status.
- Handover Confirmation.

### **Managerial Oversight Workspace**

- Order Overview.
- Fulfilment Performance.
- Overdue Orders.
- Exceptions.
- Workforce Workload.
- Financial Commitments.

## **36.2 Workspace Behaviour**

Users may:

- Save workspace layouts.
- Create personal layouts.
- Share approved layouts.
- Open multiple order records.
- Compare order progress.
- Detach components.
- Restore previous sessions.

Shared workspace layouts must never grant permissions.

# **37. Accessibility and Usability**

The Centre must follow the Doku Accessibility and Inclusive Design specification.

Requirements include:

- Keyboard navigation.
- Clear focus indicators.
- Screen reader-compatible labels where supported.
- Accessible status descriptions.
- Adjustable text size.
- Appropriate contrast.
- Scalable layouts.
- Clear error messages.
- Consistent interaction patterns.
- Non-colour status indicators.

Order status must never depend on colour alone.

The interface must support users with varying levels of computer experience.

# **38. Performance Requirements**

The Centre should be designed for businesses with growing order volumes.

Requirements:

1. Avoid loading every order record into memory.
2. Use server-side filtering and pagination.
3. Support efficient order search.
4. Use indexed fields for common queries.
5. Load detailed order information on demand.
6. Avoid unnecessary repeated API calls.
7. Support asynchronous report generation.
8. Use background processing for lengthy operations.
9. Cache permitted read-only reference data.
10. Provide clear loading and failure states.

Initial performance targets must be validated during implementation.

Suggested targets for a normal local deployment:

| Operation                      | Initial Target    |
| ------------------------------ | ----------------- |
| Open Order Overview            | Under 3 seconds   |
| Load first order register page | Under 2 seconds   |
| Open order details             | Under 2 seconds   |
| Apply common filters           | Under 2 seconds   |
| Search an order by identifier  | Under 1.5 seconds |

Targets assume a properly indexed database and ordinary local hardware. They are engineering targets, not guarantees.

# **39. Error and Recovery States**

The UI must handle:

- Order not found.
- Customer record unavailable.
- Permission denied.
- Invalid order data.
- Duplicate submission.
- Invalid status transition.
- Stock reservation failure.
- Finance service unavailable.
- Printing service unavailable.
- Synchronisation conflict.
- Network interruption.
- Document unavailable.
- Workflow processing failure.

Errors must explain:

1. What happened.
2. Whether the order was changed.
3. Whether the operation may be retried.
4. Whether user action is required.
5. Where the user can investigate further.

The interface must not report success before the authoritative service confirms the operation.

# **40. Security and Privacy**

The Centre must comply with the Doku Security Implementation Specification.

Requirements include:

- Authenticated user access.
- Organisation and branch isolation.
- Role-based and attribute-based access.
- Authority validation on the backend.
- Secure API communication.
- Auditable sensitive operations.
- Protected customer information.
- Controlled document access.
- Secure attachment handling.
- Session management.
- Data export restrictions.
- Offline data protection.
- No unauthorised cross-branch visibility.

## **40.1 Customer Data Protection**

Customer information must only be displayed where necessary for the user's responsibilities.

Sensitive customer information must not be included unnecessarily in:

- Notifications.
- Logs.
- AI prompts.
- Exported reports.
- Diagnostic records.

## **40.2 AI Privacy**

AI requests must pass through the Doku Intelligence and Privacy Gateway architecture.

Customer documents, contact information and business order details must not be transferred to external model providers without applicable authorisation and privacy controls.

Doku Prime must not receive unrestricted private customer business data.

# **41. V1 Implementation Scope**

The Centre must be delivered in stages.

## **41.1 V1 Core Features**

The first release should include:

- Order Overview.
- Unified Order Register.
- Order search and filtering.
- Order creation.
- Customer linkage.
- Product and service line items.
- Basic quotation management.
- Quotation-to-order conversion.
- Order details workspace.
- Basic order lifecycle.
- Order status management.
- Order assignment.
- Order activity history.
- Basic fulfilment progress.
- Printing job linkage.
- Inventory availability visibility.
- Basic stock reservation integration where supported.
- Invoice and payment visibility.
- Collection status.
- Basic order exceptions.
- Basic document attachments.
- Role-based access.
- Audit integration.
- Offline-compatible local order operations.

## **41.2 V1 Features Where Practical**

- Basic picking and packing.
- Basic quality assurance.
- Basic customer approval recording.
- Basic delivery assignment.
- Return request registration.
- Refund request integration.
- Order performance reports.
- Doku Intelligence order summaries.

These features should be implemented according to the initial business pilot's actual needs.

## **41.3 Deferred Features**

The following should not block the initial V1 release:

- Advanced multi-warehouse picking.
- Automated warehouse optimisation.
- Advanced delivery route optimisation.
- Real-time GPS fleet tracking.
- Complex manufacturing execution.
- Supplier-managed fulfilment portals.
- Customer self-service order portals.
- Advanced e-commerce order ingestion.
- Multi-party contractual workflows.
- Complex warranty management.
- Advanced automated returns processing.
- Fully autonomous order orchestration.
- Cross-enterprise order networks.

The architecture should retain integration points for future expansion.

# **42. Initial Stationery and Printing Business Workflow**

The initial Doku pilot should demonstrate a complete customer order lifecycle.

## **42.1 Example: Custom Printing Order**

A customer requests 500 printed flyers.

### **Stage 1 — Customer Enquiry**

The employee opens Order Management and creates a quotation.

The customer and requested printing service are selected.

### **Stage 2 — Quotation**

The employee enters:

- Flyer dimensions.
- Quantity.
- Paper requirements.
- Colour requirements.
- Finishing requirements.
- Required completion date.

The quotation is generated and presented to the customer.

### **Stage 3 — Customer Acceptance**

The customer accepts the quotation.

The quotation is converted into a confirmed order.

### **Stage 4 — Fulfilment Planning**

Doku checks required materials and creates the necessary fulfilment activities.

If paper is unavailable, the order displays a stock exception.

### **Stage 5 — Printing Job**

The Printing Centre creates or links a printing job.

The Order Management Centre displays its progress.

### **Stage 6 — Production**

The printing operator performs the work inside Printing Centre.

Production progress is reflected in the order.

### **Stage 7 — Quality Assurance**

The completed flyers are inspected.

If the inspection fails, corrective work is created.

### **Stage 8 — Financial Completion**

The Finance Centre records the applicable invoice and payment.

The Order Management Centre displays the resulting financial status.

### **Stage 9 — Customer Notification**

The customer is notified that the order is ready.

### **Stage 10 — Collection**

The customer collects the completed order.

The employee records the handover.

### **Stage 11 — Completion**

The order is marked completed after the required fulfilment conditions are satisfied.

The complete activity history remains available.

## **42.2 Example Workflow Diagram**

```
Customer Enquiry
       |
       v
Create Quotation
       |
       v
Customer Accepts?
       |
       +------ No ------> Revise / Reject / Expire
       |
      Yes
       |
       v
Confirm Order
       |
       v
Check Stock and Requirements
       |
       +------ Stock Shortage
       |          |
       |          v
       |     Resolve Shortage
       |          |
       +----------+
       |
       v
Create Printing Job
       |
       v
Production
       |
       v
Quality Assurance
       |
       +------ Failed
       |          |
       |          v
       |        Rework
       |          |
       +----------+
       |
       v
Ready for Collection
       |
       v
Payment / Financial Verification
       |
       v
Customer Handover
       |
       v
Order Completed
```

# **43. Acceptance Criteria**

The Centre is considered ready for its V1 release when the following requirements are met.

## **43.1 Order Management**

- Users can create orders.
- Orders receive unique identifiers.
- Orders can be searched and filtered.
- Customer records are linked correctly.
- Products and services can be added.
- Order details are accessible.
- Order changes are recorded.
- Order statuses follow valid transitions.

## **43.2 Quotations**

- Users can create quotations.
- Quotations can be reviewed and issued.
- Customer acceptance can be recorded.
- Accepted quotations can be converted into orders.
- Quotation history is preserved.

## **43.3 Fulfilment**

- Orders can be assigned.
- Fulfilment tasks can be created.
- Operational progress is visible.
- Printing jobs can be linked.
- Stock availability can be viewed.
- Exceptions can be recorded.
- Completed fulfilment can be recognised.

## **43.4 Financial Integration**

- Invoices can be linked.
- Payment status is visible.
- Outstanding balances are displayed from Finance services.
- Refund requests can be linked.
- Financial authority remains with Finance and Authority services.

## **43.5 Collection and Delivery**

- Completed orders can enter the collection queue.
- Collection can be recorded.
- Delivery status can be tracked where enabled.
- Handover records are preserved.

## **43.6 Security**

- Users only see authorised orders.
- Sensitive actions require authority.
- Important changes are audited.
- Customer documents are protected.
- Branch restrictions are enforced.
- AI cannot bypass approval rules.

## **43.7 Reliability**

- Duplicate order submissions are prevented.
- Invalid transitions are rejected.
- Offline status is clearly displayed.
- Synchronisation conflicts are not silently overwritten.
- Failed operations provide understandable feedback.

# **44. Proposed UI Decision Register**

The following items are design proposals requiring formal review.

They are not automatically approved architectural decisions.

| ID         | Proposed Decision                                          | Rationale                          |
| ---------- | ---------------------------------------------------------- | ---------------------------------- |
| ORD-UI-001 | Establish one unified order register                       | Consistent order visibility        |
| ORD-UI-002 | Use one immutable order identity                           | Reliable cross-centre references   |
| ORD-UI-003 | Separate order, fulfilment and payment statuses            | Prevent ambiguous lifecycle states |
| ORD-UI-004 | Support configurable order types                           | Universal business applicability   |
| ORD-UI-005 | Support quotation-to-order conversion                      | Preserve customer agreement        |
| ORD-UI-006 | Use one shared order details workspace                     | Reduce fragmented navigation       |
| ORD-UI-007 | Integrate fulfilment tasks with Operations Centre          | Unified work coordination          |
| ORD-UI-008 | Integrate stock availability with Inventory Centre         | Authoritative inventory control    |
| ORD-UI-009 | Link printing jobs rather than duplicate printing controls | Preserve specialised workflows     |
| ORD-UI-010 | Support order amendments with historical versions          | Maintain accountability            |
| ORD-UI-011 | Support partial fulfilment                                 | Reflect real business operations   |
| ORD-UI-012 | Provide a dedicated order exception workspace              | Improve operational visibility     |
| ORD-UI-013 | Provide basic collection and delivery workflows            | Complete customer handover         |
| ORD-UI-014 | Link returns and refunds to original orders                | Preserve transaction history       |
| ORD-UI-015 | Provide order-level financial summaries                    | Improve operational visibility     |
| ORD-UI-016 | Use configurable QA requirements                           | Support different business types   |
| ORD-UI-017 | Provide order-level communication history                  | Improve customer service           |
| ORD-UI-018 | Support branch-aware order fulfilment                      | Enable multi-branch operations     |
| ORD-UI-019 | Support local-first order operations                       | Maintain business continuity       |
| ORD-UI-020 | Require backend authority validation                       | Prevent UI-only security           |
| ORD-UI-021 | Provide evidence-based order intelligence                  | Improve operational decisions      |
| ORD-UI-022 | Support saved order and fulfilment workspaces              | Improve employee productivity      |
| ORD-UI-023 | Preserve cross-service activity references                 | Maintain traceability              |
| ORD-UI-024 | Implement the Centre incrementally                         | Protect V1 delivery scope          |

# **45. Final Design Position**

The Doku V1 Order Management & Fulfilment Centre is the shared operational environment for managing customer commitments across the business.

Its responsibility is to maintain a coherent order lifecycle while coordinating specialised business services.

The Centre must establish a reliable connection between:

- Customers.
- Quotations.
- Orders.
- Products and services.
- Inventory.
- Procurement.
- Production.
- Quality assurance.
- Finance.
- Collection.
- Delivery.
- Returns.
- After-sales service.
- Employees.
- Business intelligence.

It must provide business owners with visibility into customer commitments and provide employees with clear responsibilities and actionable workflows.

The Centre must remain configurable, role-aware, offline-conscious, auditable and compatible with the broader Doku architecture.

**The central design principle is simple: every customer commitment should have one identifiable order record, a visible lifecycle, accountable ownership and a traceable path to fulfilment.**

**End of Document**

```
```