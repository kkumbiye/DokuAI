# User Guides (V1)

These guides describe the workflows the API and (upcoming) desktop app implement. Screens use confirmation levels: ordinary saves, reversible confirmations, and restricted approvals (refunds, financial adjustments, permission changes) requiring explicit verb buttons ("Approve Refund") and the right permission.

## Getting started

1. Start the API: from `apps/backend`, `..\..\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000`.
2. Seed demo data (once): `..\..\.venv\Scripts\python.exe manage.py seed_demo` — creates **Kumul Stationery & Printing** (PGK) with branches MAIN + GORDONS and users `owner`, `mary` (Cashier), `john` (Stock Controller), `tom` (Printing Operator), all password `doku-demo-2026`.
3. Launch the desktop: from `apps`, `python -m desktop`; log in with the owner account.

## Core workflows

### Register a customer
Customers → New → names/phone/email/type (Individual or Organisation) → optionally enable credit (requires a credit limit; charges beyond it are refused with `CREDIT_LIMIT_EXCEEDED`). Customer accounts track charges, payments and adjustments.

### Register a product
Inventory → Products → New → SKU, name, unit of measure, purchase cost, selling price, optionally barcode and `track_inventory`. Inventory-tracked products are the only ones that move stock on sale.

### Receive stock
Inventory → Movements → post a Receipt against a product and location (unit cost optional). Movements are append-only; balances always reconcile to them.

### Complete a sale
POS → search product → add to cart → checkout → payment method + amount → Confirm Sale. Server computes all totals; stock decrements; a journal posts; a receipt number is issued. Overpayment on cash records change due; shortfall only allowed for credit-enabled customers (charged to their account).

### Record an expense
Finance → Expenses → New → category account, amount, date → Submit → Approve → post/pay. Posting debits the category account and credits cash (paid) or payables (unpaid), within an open financial period.

### Register a printing job
Printing & Orders → Jobs → New → title, description, specification (paper, colour, copies...) → job enters Received and follows the 10-state queue: Received → Quotation Pending → Awaiting Customer Approval → Confirmed → Queued → In Production → Quality Check → Ready for Collection → Completed.

### Prepare and approve a quotation
From a Received or Quotation Pending job, create a quotation (lines, discount, tax) → job waits for customer approval → Approve (job → Confirmed) or Reject (job → Cancelled).

### Complete an order
Orders → New → customer + lines → Confirm → In Progress → record fulfilment (Collection/Delivery/Partial) → Ready → Fulfilled. Status history is retained for every transition.

### Reconcile daily cash
POS → Cash Session → Open (with opening float) → trade → Close (count cash) → variance computed against expected (opening float + cash payments in the window) → Reconcile.

### Generate a report
Reports → pick a report (Daily Sales, Inventory Summary, Printing Jobs, Cash Summary, Customer Balances, Sales Summary) → date range/branch → view or export. Reports are read-only aggregates.

## Roles

| Role | Access |
|---|---|
| Business Owner / Manager | Everything |
| Administrator | Users, roles, configuration, administration |
| Cashier | POS, sales, payments, cash sessions |
| Sales Assistant | POS and sales |
| Stock Controller | Inventory receiving, adjustments, stocktakes |
| Printing Operator | Printing job queue, transitions, quality checks |
