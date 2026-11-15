# 2. Doku Business Platform and Modules

## 2.1 Business Profiles

A Business Profile configures the universal Doku application for an
organisation's operating model.

Potential profile presets include: - Stationery and Printing. - Trade
Store. - Supermarket. - Wholesale. - Hardware and Building Materials. -
Restaurant. - Clothing Retailer. - General Retail.

During onboarding, Doku asks about the business and recommends modules,
workflows and dashboards. The business can change its configuration
later.

## 2.2 Organisation Manager

The proposed Doku Organisation Manager supports custom organisational
structures.

It should allow businesses to define: - Organisation and branches. -
Regions and departments. - Teams and reporting relationships. - Custom
roles and role templates. - Responsibilities. - Module access. -
Record-level and action-level permissions. - Approval limits. -
Reporting obligations.

A person may hold multiple roles. A role is a function, not necessarily
a separate employee. For example, one person might be both Regional
Manager and IT Officer.

## 2.3 Growth Mode

Doku Growth Mode is a proposed guided process for businesses expanding
their operations. It can help configure: - New branches. - Branch
managers and employees. - Reporting relationships. - Permissions and
approval limits. - Stock and finance arrangements. - Consolidated
reporting.

Centralised and decentralised management models should both be
supported.

## 2.4 Role-specific dashboards

Potential dashboard profiles include: 1. Business Owner. 2. Regional
Manager. 3. IT Officer. 4. Branch Manager. 5. Employees, such as
cashiers, sales assistants, stock controllers, printing operators and
administration assistants.

The same underlying records may be presented differently according to
permissions.

Keep these concepts distinct: - Dashboard visibility. - Permission to
view records. - Permission to prepare or execute actions. - Approval
authority.

Example: a Regional Manager may be authorised to approve purchases up to
K5,000, while larger purchases require owner approval. Limits are
configurable business policy, not fixed product rules.

## 2.5 Business Administration and Management

Capabilities under consideration: - Daily planning and task
management. - Calendars, checklists, reminders and notices. - Employee
responsibilities and task allocation. - Attendance and schedules where
configured. - Business records and documentation. - Daily operational
overview. - Management briefings.

A virtual business manager may identify operational issues, recommend
purchasing, help plan marketing, monitor business performance and
coordinate tasks. Consequential actions require appropriate approval.

## 2.6 Finance

Potential capabilities: - Sales and revenue records. - Expenses and
cashbook. - Accounts receivable and payable. - Customer credit and
balances. - Supplier payments. - Cash-flow reporting. - Profit and
loss. - Financial statements. - Budgets and forecasts. - Reconciliation
and discrepancy detection.

Doku must distinguish revenue, cash received, expenses, profit,
receivables and inventory value. Financial calculations should use
deterministic, verified calculation services. AI can explain results,
but must not invent figures or substitute plausible guesses for missing
records.

## 2.7 Inventory and Resources

Inventory capabilities: - Product catalogue and categories. - Stock
levels, movement and valuation. - Suppliers and reorder levels. -
Barcode scanning. - Stock adjustments and stocktaking. - Damaged,
missing and expired goods. - Batch and expiry tracking where relevant. -
Multiple storage locations. - Purchasing recommendations based on stock
movement, sales and supplier lead times.

AI can prepare recommendations and purchase orders. Approval and
execution authority are controlled by business policy.

Resource and asset management may cover computers, printers, copiers,
shelving, vehicles, generators, furniture and machinery, including
acquisition, value, location, condition, maintenance and disposal.

## 2.8 Point of Sale

Potential POS capabilities: - Product lookup and barcode scanning. -
Sales and receipts. - Cash and multiple payment methods. - Discounts,
returns and refunds. - Cash register and shift management. - End-of-day
reconciliation. - Offline-first transaction handling.

Transactions should update relevant inventory, finance, customer and
reporting records. Payment integrations must be selected based on
verified local availability and business requirements; no specific PNG
payment provider is assumed.

## 2.9 Procurement and Supplier Management

Potential capabilities: - Supplier directory. - Quotations and purchase
orders. - Goods received. - Supplier invoices and outstanding
payments. - Purchase history. - Supplier performance. - AI-assisted
supplier comparisons and PO preparation.

Supplier selection and purchasing execution remain subject to the
organisation's approval policy.

## 2.10 Customer Relationship Management

Potential capabilities: - Customer profiles and contact details. - Order
and purchase history. - Credit accounts and balances. -
Customer-specific pricing. - Customer segments and preferences. -
Feedback and communication history. - Loyalty features.

Customer information must be access-controlled and handled according to
business privacy settings.

## 2.11 Marketing

Potential capabilities: - Marketing plans and calendars. - Social
content and advertisements. - Product descriptions and campaign copy. -
Promotions and customer engagement. - Campaign analytics where data is
available. - Integration with Doku Creative Studio.

Example workflow: retrieve approved product information and prices,
propose an offer, create copy and a poster, request approval, schedule
or publish through an approved integration, and track results where
supported.

Doku must not invent product claims, prices or campaign outcomes.

## 2.12 Business Intelligence

Potential capabilities: - Business dashboards and reports. - Sales and
expense trends. - Product and service profitability. - Inventory
turnover. - Employee and task performance. - Branch comparisons. - Daily
briefings and actionable alerts.

Insights should distinguish verified facts, estimates and
recommendations. Reports should identify missing or incomplete data.

## 2.13 Business Services

For stationery and printing businesses, Doku Business Services may
manage: - Printing, photocopying and scanning. - Job intake and
production queues. - Customer orders and quotations. - Receipts and
collection status. - Online forms and application assistance. - Customer
service history. - Print cost estimates and production settings.

A print job may move through: Received → Processing → Awaiting Approval
→ Ready for Print → Completed/Awaiting Collection.

Scanning may trigger OCR, document classification, filename and folder
suggestions, and searchable indexing. Users review and approve filing
actions.

Printing intelligence may inspect page size, orientation, page count,
colour, copies, printer availability and estimated costs, and warn about
unusual jobs.

## 2.14 Cross-module transactions

A business event should update connected modules consistently. For
example, a completed sale may affect: - POS transaction records. -
Inventory quantities. - Finance and cashbook. - Receipt history. -
Customer history. - Business intelligence.

The system must avoid duplicate updates when offline transactions are
synchronised.
