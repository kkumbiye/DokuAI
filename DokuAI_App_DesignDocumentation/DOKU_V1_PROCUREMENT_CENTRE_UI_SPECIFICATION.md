# **DOKU V1 PROCUREMENT CENTRE UI SPECIFICATION**

**Suggested filename:** `DOKU_V1_PROCUREMENT_CENTRE_UI_SPECIFICATION.md`



Doku V1

Proposed design

UI specification



**Document status:** Proposed specification\
**Product:** Doku\
**Company:** DokuAI\
**Platform:** Doku V1 Desktop Application\
**Primary UI:** KivyMD\
**Backend:** Django REST Framework\
**Initial business profile:** Stationery & Printing

## **1. Purpose**

The Doku Procurement Centre is the central workspace for managing how a business identifies purchasing needs, selects suppliers, requests quotations, places orders, receives goods and services, and manages supplier-related obligations.

It connects purchasing activities across the Doku ecosystem.

For example, a stationery and printing business may need to purchase:

- Paper and printing materials.
- Toner and printer cartridges.
- Pens, pencils and stationery.
- Office supplies.
- Printing equipment.
- Computer equipment.
- Packaging materials.
- Cleaning supplies.
- Furniture and other business assets.

The Procurement Centre should provide a structured purchasing process that helps the business obtain the right products and services, from suitable suppliers, at appropriate prices and within approved budgets.

**Core principle:** Every purchase should have a traceable business reason, an authorised purchasing process, a reliable receiving record and an accountable financial outcome.

The Procurement Centre is not merely a supplier contact list or purchase order generator. It is the purchasing control environment connecting operational demand, supplier relationships, inventory, finance and business management.

## **2. Design Philosophy**

[Odoo Purchase Module | Procurement & Vendor Management | Browseinfo](https://images.openai.com/static-rsc-4/K_tsIHhARZeNIYKTsiQyVp7eaZttM-tF9wPv6hF0moqGaI6-ObbAlOxjMP-ZPAxCiidWryu_t4TTkrwqnj3UkCDpTz-13UY6qlqgP-bL97J4j0OTKabu14VXA9raRZIv_uOQd0oUP8VdQH_RwPtRLZ2vjqiqWuprT_-3KnzIzS8?purpose=inline)

[browseinfo.com](https://www.browseinfo.com/odoo-erp/purchase?utm_source=chatgpt.com)

### **2.1 Design principles**

1. **Controlled purchasing:** Purchasing authority must be governed by business roles and approval limits.
2. **Supplier transparency:** Supplier information, quotations, prices and performance should be accessible to authorised users.
3. **Demand-driven procurement:** Purchasing recommendations should originate from real business requirements.
4. **Inventory integration:** Stock shortages and reorder requirements should connect to Inventory Centre.
5. **Financial integration:** Purchase commitments, supplier bills and payments should connect to Finance Centre.
6. **Receiving accountability:** Ordered quantities and received quantities must be recorded separately.
7. **Traceability:** Every purchase should be traceable from request through final payment.
8. **Flexible workflows:** Small businesses should be able to use simple purchasing processes while larger businesses can use more formal approvals.
9. **Local-first operation:** Core procurement records should remain accessible during internet outages.
10. **Supplier independence:** Businesses retain ownership of supplier relationships and purchasing information.

### **2.2 Procurement Centre interface modes**

| Mode         | Intended users                                | Experience                                                      |
| ------------ | --------------------------------------------- | --------------------------------------------------------------- |
| Simple       | Small-business owners                         | Basic supplier records and purchase orders                      |
| Professional | Purchasing officers and managers              | Quotations, approvals, receiving and supplier accounts          |
| Advanced     | Procurement managers and larger organisations | Advanced purchasing controls, sourcing and supplier performance |

The three modes change interface complexity, not the underlying procurement records or security permissions.

## **3. Procurement Centre Workspace Layout**

The Procurement Centre uses the Doku global application shell.

Its internal workspace contains seven main regions.

| Region                      | Purpose                                            |
| --------------------------- | -------------------------------------------------- |
| Procurement Navigation      | Access procurement functions                       |
| Procurement Command Bar     | Search and initiate purchasing actions             |
| Procurement Overview        | Display purchasing KPIs                            |
| Procurement Workspace       | Manage requests, suppliers and orders              |
| Procurement Details Panel   | Inspect purchasing records                         |
| Procurement Activity Centre | Show procurement events and exceptions             |
| Doku Procurement Assistant  | Analyse purchasing needs and assist with workflows |

### **3.1 Procurement Navigation**

Proposed navigation structure:

```
Procurement Centre
│
├── Procurement Overview
│
├── Purchasing Requests
│   ├── New Purchase Request
│   ├── Pending Requests
│   └── Approved Requests
│
├── Suppliers
│   ├── Supplier Directory
│   ├── Supplier Profiles
│   ├── Supplier Groups
│   └── Supplier Performance
│
├── Quotations
│   ├── Request for Quotation
│   ├── Received Quotations
│   └── Quotation Comparison
│
├── Purchase Orders
│   ├── Draft Orders
│   ├── Awaiting Approval
│   ├── Approved Orders
│   └── Order History
│
├── Goods Receiving
│   ├── Expected Deliveries
│   ├── Goods Received
│   ├── Partial Deliveries
│   └── Receiving Exceptions
│
├── Supplier Bills
│
├── Procurement Planning
│
├── Procurement Reports
│
└── Procurement Settings
```

Navigation visibility depends on user permissions and business configuration.

### **3.2 Procurement Command Bar**

Common actions:

- Create Purchase Request.
- Add Supplier.
- Request Quotation.
- Compare Quotations.
- Create Purchase Order.
- Receive Goods.
- Record Supplier Bill.
- Search Purchases.
- Generate Procurement Report.

Contextual actions should change depending on the selected supplier, purchase request or purchase order.

## **4. Procurement Overview**

[ChainSync - Unified ERP Dashboards for Smarter Business Operations | ChainSync](https://images.openai.com/static-rsc-4/XzBTa-uZEgFJDCdTbE_Vhle_RSw-xdAqqtXUZywlLhgmyNrYMJ7Bsd-kWzIDZTMg49J6ZQumGjQJpApBJ06M9DlF-KBX0eZZhEbSQnxU4XWG6z2xL4FUHwZqOQ4K17YE0R9EPeQKnZ0Ye3Fot-hH2K_bEQYQCwuI5l2aeJ9pBJg?purpose=inline)

[chainsync.co.uk](https://chainsync.co.uk/?utm_source=chatgpt.com)

The Procurement Overview should answer:

1. What does the business need to purchase?
2. Which purchasing requests are awaiting approval?
3. What orders have been placed?
4. Which deliveries are expected?
5. What goods have been received?
6. What supplier obligations are outstanding?
7. Which purchasing activities need attention?

### **4.1 Procurement KPI cards**

| KPI                        | Description                                                           |
| -------------------------- | --------------------------------------------------------------------- |
| Open Purchase Requests     | Requests not yet completed                                            |
| Awaiting Approval          | Requests or orders awaiting authorisation                             |
| Active Purchase Orders     | Approved orders not fully completed                                   |
| Expected Deliveries        | Deliveries expected within the selected period                        |
| Partially Received Orders  | Orders with outstanding quantities                                    |
| Receiving Exceptions       | Quantity, quality or documentation discrepancies                      |
| Outstanding Supplier Bills | Supplier bills not fully settled                                      |
| Procurement Spending       | Recorded purchasing expenditure or commitments, clearly distinguished |

### **4.2 Procurement perspectives**

**Overview**

General purchasing position.

**Purchasing Activity**

Requests, quotations, purchase orders and receiving progress.

**Attention**

Overdue deliveries, price differences, approval delays, incomplete receiving and supplier issues.

### **4.3 Procurement activity charts**

The workspace may display:

- Purchasing expenditure by month.
- Purchase orders by status.
- Supplier spending.
- Goods receiving performance.
- Purchase requests by department.
- Outstanding order commitments.

All charts should identify the reporting period and whether values represent actual expenditure, commitments or estimates.

## **5. Supplier Management**

[Sage X3 Supply Chain Management Software | Sage US](https://images.openai.com/static-rsc-4/wppGMjSvXZtRlp1mXo9j0ayFLxEUE1OwjIBkTMGJzP9_7Xt_azufwIMmgFbe67vv8n0kCLTmEiwIehtquvyeVbqaBEr1EQa4c57cyLNUuEZ0MPYTXf46121FNis_L8BNzPk-kfVWXyyZV5bLk75CepCDGXiHJIB4eVq3LIo6ixg?purpose=inline)

[sage.com](https://www.sage.com/en-us/sage-business-cloud/sage-x3/product-capabilities/supply-chain-management/?utm_source=chatgpt.com)

The Supplier Directory stores and manages the business's supplier relationships.

### **5.1 Supplier types**

Doku should support:

| Supplier type      | Description                             |
| ------------------ | --------------------------------------- |
| Product Supplier   | Supplies physical products              |
| Wholesale Supplier | Supplies products in bulk               |
| Manufacturer       | Produces goods                          |
| Distributor        | Distributes products from manufacturers |
| Service Provider   | Supplies services                       |
| Equipment Supplier | Supplies machinery and equipment        |
| Logistics Provider | Provides transport or delivery          |
| Other              | Configurable supplier classification    |

A supplier may belong to multiple classifications where appropriate.

### **5.2 Supplier profile**

Each supplier profile should include:

- Supplier ID.
- Supplier business name.
- Trading name.
- Supplier type.
- Primary contact person.
- Contact position.
- Phone number.
- Alternative phone.
- Email address.
- Physical address.
- Postal address.
- Country and location.
- Website, where available.
- Business registration details, where applicable.
- Supplier payment terms.
- Preferred currency.
- Supplier status.
- Internal notes.

### **5.3 Supplier identifiers**

Every supplier receives a unique internal Doku identifier.

Example:

```
SUP-000001
SUP-000002
SUP-000003
```

Supplier identifiers must be generated by the backend and remain stable.

Businesses may also maintain external supplier reference numbers.

### **5.4 Supplier status**

Proposed statuses:

- Active.
- Inactive.
- Under Review.
- Restricted.
- Archived.

Supplier restrictions should have a recorded reason and review history.

### **5.5 Supplier directory**

Suggested columns:

| Column              | Description                     |
| ------------------- | ------------------------------- |
| Supplier ID         | Unique supplier reference       |
| Supplier            | Business name                   |
| Supplier Type       | Supplier classification         |
| Contact             | Primary contact                 |
| Location            | Supplier location               |
| Outstanding Balance | Authorised Finance information  |
| Active Orders       | Open purchase orders            |
| Last Purchase       | Most recent purchasing activity |
| Status              | Supplier status                 |

### **5.6 Supplier search**

Search should support:

- Supplier name.
- Supplier ID.
- Contact name.
- Phone number.
- Email address.
- Location.
- External supplier reference.

## **6. Supplier Profile Workspace**

Opening a supplier should display a dedicated Supplier Profile Workspace.

### **6.1 Profile header**

The header should display:

- Supplier name.
- Supplier ID.
- Supplier type.
- Contact information.
- Supplier status.
- Outstanding balance, if authorised.
- Active purchase orders.

### **6.2 Supplier profile tabs**

| Tab                | Contents                          |
| ------------------ | --------------------------------- |
| Overview           | Supplier summary                  |
| Details            | Contact and business information  |
| Products           | Products and services supplied    |
| Quotations         | Quotation history                 |
| Purchase Orders    | Purchasing history                |
| Deliveries         | Goods receiving history           |
| Bills and Payments | Finance information               |
| Performance        | Supplier performance              |
| Documents          | Supplier agreements and documents |
| Activity           | Supplier timeline                 |

### **6.3 Supplier overview**

The overview should show:

- Total purchase orders.
- Total purchasing value.
- Active orders.
- Outstanding deliveries.
- Outstanding supplier bills.
- Recent quotation activity.
- Last purchasing date.
- Supplier performance indicators.

Financial values must come from Finance or authoritative procurement records, depending on their meaning.

### **6.4 Supplier activity timeline**

Example:

```
SUPPLIER ACTIVITY

15 Nov 2026
  ├── Goods received
  ├── Delivery quantity confirmed
  └── Receiving record completed

12 Nov 2026
  ├── Purchase order approved
  └── Order sent to supplier

10 Nov 2026
  ├── Supplier quotation received
  └── Quotation comparison completed

05 Nov 2026
  └── Purchase request created
```

The timeline must link to original procurement records.

## **7. Purchasing Requests**

[prokraya.com](https://prokraya.com/purchase-requistion-software?utm_source=chatgpt.com)

Purchasing Requests provide a controlled method for employees and departments to request goods or services.

### **7.1 Request sources**

A purchasing request may originate from:

- Inventory reorder requirements.
- Printing material shortages.
- Office supply requirements.
- Equipment replacement.
- Department requests.
- Approved business projects.
- Manual business owner requests.
- Doku Procurement Assistant recommendations.

### **7.2 Purchase request information**

Each request should include:

| Field                 | Description                 |
| --------------------- | --------------------------- |
| Request Reference     | Unique identifier           |
| Requesting Department | Department or business unit |
| Requested By          | Employee                    |
| Request Date          | Creation date               |
| Required Date         | Expected need date          |
| Product or Service    | Requested item              |
| Quantity              | Requested quantity          |
| Estimated Unit Cost   | Optional estimate           |
| Estimated Total       | Calculated estimate         |
| Suggested Supplier    | Optional                    |
| Business Reason       | Reason for purchase         |
| Supporting Documents  | Optional                    |
| Priority              | Configurable priority       |
| Status                | Current request state       |

### **7.3 Purchase request workflow**

Proposed workflow:

```
Request Draft
     |
     ▼
Submitted
     |
     ▼
Budget and Authority Check
     |
     ▼
Awaiting Approval
     |
     ├── Rejected
     |
     └── Approved
            |
            ▼
      Procurement Review
            |
            ▼
     Quotation or Sourcing
            |
            ▼
       Purchase Order
```

### **7.4 Request approval**

Approval should consider:

- Request value.
- Department.
- Available budget, if configured.
- Purchase category.
- Request priority.
- User authority.
- Existing purchasing commitments.

A request must not be approved merely because the requester has permission to create it.

### **7.5 Purchase request visibility**

The requester should be able to see:

- Current status.
- Approving manager.
- Approval comments.
- Procurement progress.
- Related purchase order.
- Expected delivery, where known.

## **8. Procurement Planning and Demand**

The Procurement Centre should help businesses understand what they need to purchase and when.

### **8.1 Demand sources**

Procurement planning may use:

- Inventory reorder points.
- Minimum stock levels.
- Historical sales.
- Open customer orders.
- Printing production requirements.
- Confirmed projects.
- Equipment maintenance needs.
- Department requests.

### **8.2 Reorder integration**

When Inventory identifies a stock shortage, it may generate a procurement recommendation.

Example:

```
INVENTORY ALERT

Product: A4 Copy Paper
Current Stock: 12 Reams
Reorder Level: 20 Reams
Suggested Reorder: 40 Reams

Action:
Create Purchase Request
```

The quantities above are illustrative.

Inventory remains authoritative for stock quantities and reorder rules.

Procurement owns the purchasing request and resulting order.

### **8.3 Purchase planning**

The workspace may display:

- Products below reorder level.
- Products with pending orders.
- Products required for confirmed customer orders.
- Frequently purchased supplies.
- Expected purchasing requirements.
- Budget availability.

### **8.4 Procurement recommendations**

Doku may recommend:

- What to purchase.
- Suggested quantity.
- Suitable suppliers.
- Estimated cost.
- Suggested purchasing date.
- Potential savings from consolidating purchases.

Every recommendation must identify its source and assumptions.

### **8.5 Procurement commitment distinction**

The system must distinguish:

- Requested purchasing amount.
- Approved purchasing amount.
- Purchase order commitment.
- Supplier invoice amount.
- Actual amount paid.

These are different financial stages and must not be combined into one spending figure.

## **9. Request for Quotation (RFQ)**

[RFx management software for sourcing | Zoho Procurement](https://images.openai.com/static-rsc-4/qqau1bWKQNMOZ_1rA9B6zoImKmHd9D4K_sTtqRZjvDuyLhSgI3f4mHfVp3es-Ei1FGUjaic8wuJECSd7d4i93SOA8cX7YHjz52I3fcQuIfu0LkEFlQr0uzK6DuFhEqIOzOoi8FVEKh9NsLPEEchkMfHzDQ4ts8GxHDDCOer0Y5w?purpose=inline)

[zoho.com](https://www.zoho.com/procurement/strategic-sourcing/rfx-management/?utm_source=chatgpt.com)

The RFQ workflow allows businesses to request pricing and purchasing terms from suppliers.

### **9.1 RFQ creation**

An RFQ should include:

- RFQ reference.
- Requesting department.
- Required products or services.
- Requested quantities.
- Required delivery date.
- Delivery location.
- Preferred currency.
- Quotation deadline.
- Supplier list.
- Additional conditions.
- Supporting documents.

### **9.2 Supplier selection**

Authorised users may select one or more suppliers.

Doku may suggest suppliers based on:

- Product availability.
- Historical pricing.
- Delivery performance.
- Supplier status.
- Previous purchasing history.

The user remains responsible for selecting suppliers.

### **9.3 RFQ delivery**

V1 should support manual supplier contact and recording of responses.

Future integrations may support sending RFQs through email or other approved communication services.

The system must distinguish:

- Draft RFQ.
- Sent RFQ.
- Supplier viewed, where provider-confirmed.
- Quotation received.
- Supplier declined.
- RFQ expired.

### **9.4 Quotation responses**

A supplier quotation should record:

- Supplier.
- Quotation reference.
- Quotation date.
- Validity period.
- Product or service.
- Quantity.
- Unit price.
- Discounts.
- Tax, where applicable.
- Delivery charges.
- Estimated delivery time.
- Payment terms.
- Additional conditions.
- Supporting quotation document.

### **9.5 Quotation attachments**

Supplier quotations may be uploaded as PDF, image or other approved document formats.

Doku may use document intelligence to extract information, but the extracted values must be reviewed before being accepted into a purchasing record.

## **10. Quotation Comparison Centre**

[g2.com](https://www.g2.com/de/products/procure-ai-procureai/reviews?utm_source=chatgpt.com)

The Quotation Comparison Centre helps purchasing staff evaluate competing supplier quotations.

### **10.1 Comparison dimensions**

- Unit price.
- Total price.
- Discounts.
- Tax.
- Delivery charges.
- Delivery time.
- Payment terms.
- Product specifications.
- Warranty.
- Supplier reliability.
- Quotation validity.

### **10.2 Comparison table**

Illustrative example:

| Criteria          | Supplier A | Supplier B | Supplier C |
| ----------------- | ---------- | ---------- | ---------- |
| Unit price        | K45        | K42        | K48        |
| Delivery          | 5 days     | 10 days    | 3 days     |
| Payment terms     | 30 days    | Cash       | 14 days    |
| Warranty          | 12 months  | 6 months   | 12 months  |
| Total quoted cost | K450       | K420       | K480       |

These figures are illustrative and do not represent actual suppliers.

### **10.3 Comparison rules**

The system should identify:

- Lowest quoted price.
- Lowest total landed cost, when sufficient data is available.
- Fastest estimated delivery.
- Most favourable payment terms.
- Differences in product specifications.

The lowest price must not automatically be treated as the best supplier.

### **10.4 Supplier selection**

An authorised user should select a supplier and record:

- Selected supplier.
- Selected quotation.
- Selection reason.
- Any deviations from the comparison.
- Approver, where required.

The system must preserve the quotations that were considered.

## **11. Purchase Order Management**

[Spendwise Software Reviews, Demo & Pricing - 2026](https://images.openai.com/static-rsc-4/IHwVS5tRcY9u58JCO_c58YqqVu6wq5-n7WYWcjXdnN86RUicPgWBBbsiDpWdAqbCi3qZMT0uQlLYT4naYVBF5o_whoSDBrb5wG8A621mT097iFCtY7lg0TF-7Fg1-MQ9OrClju7lR_VKGX7TyQQJVn2nHALyei9WQvHWeA9ifx8?purpose=inline)

[softwareadvice.com](https://www.softwareadvice.com/scm/officewise-profile/?utm_source=chatgpt.com)

A Purchase Order (PO) is the formal purchasing commitment issued by the business to a supplier.

### **11.1 Purchase order creation**

A PO may originate from:

- An approved purchase request.
- An approved quotation.
- A direct authorised purchase.
- A recurring purchasing arrangement, where configured.

### **11.2 Purchase order fields**

| Field               | Description                     |
| ------------------- | ------------------------------- |
| PO Number           | Unique purchase order reference |
| Supplier            | Selected supplier               |
| Request Reference   | Original purchasing request     |
| Quotation Reference | Selected quotation              |
| Order Date          | Date created                    |
| Expected Delivery   | Requested delivery date         |
| Delivery Location   | Receiving destination           |
| Currency            | Order currency                  |
| Order Items         | Products or services            |
| Quantity            | Ordered quantity                |
| Unit Price          | Agreed price                    |
| Discount            | Applicable discount             |
| Tax                 | Configured tax treatment        |
| Delivery Charges    | Freight or transport            |
| Total               | Calculated order amount         |
| Payment Terms       | Agreed terms                    |
| Status              | Current order status            |

### **11.3 Purchase order lifecycle**

Proposed workflow:

```
Draft
  |
  ▼
Submitted for Approval
  |
  ▼
Approved
  |
  ▼
Issued to Supplier
  |
  ▼
Supplier Confirmation
  |
  ▼
Partially Received / Fully Received
  |
  ▼
Invoice Matching
  |
  ▼
Completed
```

Additional states may include:

- Rejected.
- Cancelled.
- On Hold.
- Disputed.
- Closed with Outstanding Quantity.

### **11.4 Purchase order approval**

Approval rules should consider:

- Order value.
- Budget.
- Supplier.
- Department.
- Purchasing category.
- Business location.
- User authority.

A requester must not approve their own purchase where separation of duties is required by business policy.

### **11.5 Purchase order revisions**

Once issued to a supplier, changes must be controlled.

The system should preserve:

- Original order.
- Revision number.
- Changed fields.
- Reason for change.
- Approving person.
- Supplier notification status.

### **11.6 Purchase order documents**

Doku should generate professional purchase order documents.

Supported outputs:

- PDF.
- Print.
- Approved electronic document formats.

The PO should include business identity, supplier information, item details, delivery instructions, payment terms and authorisation information.

### **11.7 Supplier order acknowledgement**

V1 may allow manual recording of supplier confirmation.

Future releases may integrate electronic acknowledgements.

## **12. Goods Receiving Centre**

[Seed Management Software for Seed Producers | Strinos ERP](https://images.openai.com/static-rsc-4/bty243JjuW6CpK3ezN_ZUMTl8og3N2dc5TpXu7t404LbnvT5KSYucX-oe0_Caqsni8slfJu6M4ET3jjYOydiQ3chXzm9T9WtJdTrs_GMYlJkNWlzfi1l45DarW1gvsr1_U0cu6quSELI-abPcV8j9MoVxiG5zahqVjE4fi2vUSA?purpose=inline)

[strinos.com](https://www.strinos.com/industries/seed?utm_source=chatgpt.com)

The Goods Receiving Centre manages deliveries against approved purchase orders.

It provides a formal record of what actually arrived at the business.

### **12.1 Expected deliveries**

The workspace should show:

- Supplier.
- Purchase order.
- Expected delivery date.
- Ordered quantities.
- Outstanding quantities.
- Delivery location.
- Receiving status.

### **12.2 Goods receiving workflow**

```
Expected Delivery
       |
       ▼
Delivery Arrives
       |
       ▼
Locate Purchase Order
       |
       ▼
Inspect Delivered Goods
       |
       ▼
Record Quantities
       |
       ▼
Check Quality and Condition
       |
       ▼
Receiving Exceptions?
       |
       ├── Yes → Record Exception
       |
       └── No
              |
              ▼
        Confirm Receiving
              |
              ▼
       Update Inventory
              |
              ▼
      Notify Procurement
```

### **12.3 Receiving form**

The receiving screen should display:

| Field                | Description                 |
| -------------------- | --------------------------- |
| Receiving Reference  | Unique receiving ID         |
| Purchase Order       | Related PO                  |
| Supplier             | Supplier identity           |
| Delivery Date        | Actual arrival date         |
| Received By          | Responsible employee        |
| Delivery Reference   | Supplier delivery reference |
| Item                 | Ordered product             |
| Ordered Quantity     | PO quantity                 |
| Previously Received  | Earlier accepted quantity   |
| Delivered Quantity   | Quantity presented          |
| Accepted Quantity    | Quantity accepted           |
| Rejected Quantity    | Quantity rejected           |
| Outstanding Quantity | Quantity still expected     |
| Notes                | Receiving comments          |

### **12.4 Partial deliveries**

Doku must support partial receiving.

Example:

- Ordered: 100 units.
- First delivery: 60 units.
- Second delivery: 40 units.

The system must track both receiving events and prevent the first delivery from incorrectly closing the purchase order.

### **12.5 Receiving discrepancies**

Possible discrepancies include:

- Missing goods.
- Excess quantity.
- Damaged goods.
- Incorrect products.
- Incorrect specifications.
- Expired or unsuitable products.
- Delivery documentation differences.

Each discrepancy should have a record and appropriate resolution status.

### **12.6 Quality inspection**

The receiving screen should support basic inspection information:

- Condition.
- Quantity accepted.
- Quantity rejected.
- Reason for rejection.
- Supporting photographs or documents.
- Responsible employee.

### **12.7 Inventory integration**

Only accepted goods should be recorded as available inventory.

The Inventory Centre remains authoritative for stock quantities and stock movements.

Procurement provides the receiving event and relevant order information.

Rejected or damaged goods must be handled according to the Inventory and Procurement workflows rather than automatically added to available stock.

### **12.8 Receiving documentation**

The system should generate a Goods Received Note (GRN).

It should contain:

- GRN reference.
- Purchase order reference.
- Supplier.
- Delivery information.
- Quantities received.
- Accepted and rejected quantities.
- Receiving employee.
- Inspection results.
- Attachments.

## **13. Supplier Bills and Finance Integration**

The Procurement Centre must connect supplier invoices to Finance.

### **13.1 Supplier invoice sources**

Supplier bills may originate from:

- Purchase orders.
- Goods received records.
- Direct authorised service purchases.
- Other approved business expenses.

### **13.2 Supplier invoice information**

- Supplier invoice number.
- Supplier.
- Purchase order reference.
- Goods received reference.
- Invoice date.
- Due date.
- Line items.
- Tax details.
- Delivery charges.
- Total amount.
- Supporting invoice document.

### **13.3 Three-way matching**

For appropriate purchases, Doku should compare:

1. Purchase Order.
2. Goods Received Note.
3. Supplier Invoice.

Example:

| Item     | Purchase Order | Goods Received | Supplier Invoice |
| -------- | -------------- | -------------- | ---------------- |
| A4 Paper | 100            | 100            | 100              |
| Toner    | 10             | 8              | 10               |

This example identifies a potential discrepancy requiring review.

### **13.4 Matching exceptions**

The system should flag:

- Invoice quantity exceeds received quantity.
- Invoice price differs from approved order.
- Duplicate invoice number.
- Missing receiving record.
- Incorrect supplier.
- Unauthorised additional charges.

### **13.5 Financial authority**

Procurement may submit supplier invoice information and matching evidence to Finance.

Finance remains authoritative for:

- Supplier bills.
- Accounts payable.
- Accounting entries.
- Payment allocation.
- Supplier payment status.

The Procurement Centre must not create a second supplier payable ledger.

### **13.6 Payment status**

Procurement may display:

- Not invoiced.
- Invoice received.
- Awaiting Finance review.
- Approved for payment.
- Partially paid.
- Paid.
- Disputed.

These statuses must reflect authoritative Finance records.

## **14. Procurement Approvals and Controls**

The Procurement Centre must use the central Doku Authority Service.

### **14.1 Approval categories**

Businesses may configure approval requirements for:

- Purchase requests.
- Supplier selection.
- Purchase orders.
- Order amendments.
- Emergency purchases.
- Receiving exceptions.
- Supplier changes.
- High-value purchasing commitments.

### **14.2 Approval rules**

Approval rules may depend on:

- Amount.
- Currency.
- Department.
- Branch.
- Product category.
- Supplier.
- Budget.
- Purchase purpose.
- User role.

### **14.3 Separation of duties**

Where required by business policy:

- Requesters cannot approve their own requests.
- Purchase order creators cannot approve their own orders.
- Receiving employees should not be able to alter approved order prices.
- Supplier invoice approvals must be separated from payment execution where appropriate.

### **14.4 Approval history**

Every approval record should preserve:

- Request or order.
- Approver identity.
- Decision.
- Decision date.
- Reason or comment.
- Authority used.
- Relevant policy.
- Previous approval state.

### **14.5 Emergency purchases**

Businesses may configure emergency purchasing procedures.

Emergency purchasing should still preserve:

- Reason.
- Amount.
- Supplier.
- Responsible employee.
- Evidence.
- Retrospective review, where required.

Emergency purchasing must not become an unrestricted bypass of authority controls.

## **15. Supplier Performance Management**

[oracle.com](https://www.oracle.com/webfolder/s/quicktours/paas/ba/pt-ba-scm-analytics/index.html?utm_source=chatgpt.com)

Supplier Performance helps businesses evaluate their suppliers using recorded evidence.

### **15.1 Performance dimensions**

- Delivery reliability.
- Delivery delays.
- Order completeness.
- Product quality.
- Price competitiveness.
- Invoice accuracy.
- Responsiveness.
- Dispute frequency.
- Warranty support.

### **15.2 Performance indicators**

Examples:

| Indicator          | Description                                                   |
| ------------------ | ------------------------------------------------------------- |
| On-Time Delivery   | Percentage of eligible deliveries received by the agreed date |
| Order Completeness | Percentage of ordered quantities received and accepted        |
| Quality Acceptance | Accepted quantity compared with delivered quantity            |
| Price Variance     | Difference between quoted and invoiced prices                 |
| Dispute Frequency  | Recorded procurement disputes                                 |
| Response Time      | Time taken to respond to enquiries, where recorded            |

### **15.3 Evidence requirements**

Supplier ratings should be derived from recorded procurement events.

Doku must not invent supplier performance scores when records are insufficient.

A supplier with only one completed order should not be presented as having a statistically reliable long-term performance record.

### **15.4 Supplier reviews**

Authorised employees may record supplier review notes.

These should distinguish:

- Objective delivery facts.
- Product quality observations.
- Employee opinions.
- Unresolved disputes.

### **15.5 Supplier status recommendations**

Doku may recommend reviewing a supplier because of repeated problems.

It must not automatically suspend a supplier or remove them from purchasing without authorised action.

## **16. Procurement Reports**

The Procurement Reports workspace provides purchasing visibility.

### **16.1 V1 reports**

| Report                           | Purpose                                         |
| -------------------------------- | ----------------------------------------------- |
| Purchase Request Report          | Displays purchasing requests                    |
| Purchase Order Report            | Shows purchase orders and status                |
| Supplier Spending Report         | Summarises supplier purchasing value            |
| Goods Received Report            | Displays receiving activity                     |
| Outstanding Orders Report        | Shows incomplete purchase orders                |
| Procurement Exceptions Report    | Lists discrepancies and issues                  |
| Supplier Invoice Matching Report | Shows matching outcomes                         |
| Procurement Approval Report      | Displays approval history                       |
| Reorder Purchase Report          | Shows purchasing generated from inventory needs |

### **16.2 Report filters**

- Date range.
- Supplier.
- Department.
- Product category.
- Purchase order status.
- Approval status.
- Receiving status.
- Branch, where applicable.

### **16.3 Export**

Reports should support:

- PDF.
- CSV.
- XLSX.

Exports must follow the user's permissions and business data governance policies.

## **17. Doku Procurement Assistant**

The Procurement Assistant connects procurement workflows to Doku Intelligence.

### **17.1 V1 assistant capabilities**

The assistant may:

- Summarise purchasing requirements.
- Identify items below reorder levels.
- Explain outstanding purchase orders.
- Compare recorded supplier quotations.
- Identify delivery delays.
- Highlight receiving discrepancies.
- Summarise supplier spending.
- Explain purchasing commitments.
- Draft RFQs.
- Suggest purchase order details.
- Identify potential duplicate supplier invoices.

### **17.2 Example interactions**

**Business owner:**

"What do we need to purchase this week?"

**Doku:**

Analyses Inventory reorder requirements, approved business requests and confirmed operational demand.

**Business owner:**

"Compare these three supplier quotations."

**Doku:**

Displays a comparison of price, delivery, payment terms and product specifications, identifying missing information.

**Purchasing officer:**

"Which orders are overdue?"

**Doku:**

Displays purchase orders whose expected delivery dates have passed and whose receiving records remain incomplete.

**Business owner:**

"Can we afford this purchase?"

**Doku:**

Retrieves authorised Finance information and displays an estimate based on available cash, outstanding obligations and purchasing commitments.

### **17.3 AI restrictions**

The Procurement Assistant must not:

- Place orders without authority.
- Approve its own purchase recommendations.
- Change supplier bank details.
- Select suppliers without an authorised user decision.
- Invent supplier quotations.
- Invent product availability.
- Automatically accept damaged goods.
- Authorise supplier payments.
- Hide procurement exceptions.

### **17.4 Human-controlled purchasing**

AI recommendations must follow the normal purchasing workflow:

```
AI Recommendation
       |
       ▼
Purchase Proposal
       |
       ▼
User Review
       |
       ▼
Authority Check
       |
       ▼
Approval, if required
       |
       ▼
Procurement Execution
       |
       ▼
Audit Record
```

## **18. Procurement Settings**

### **18.1 General settings**

- Default purchasing currency.
- Default delivery location.
- Purchase order numbering.
- Purchase request numbering.
- Goods received numbering.
- Default payment terms.
- Default delivery terms.
- Default supplier categories.

### **18.2 Approval settings**

- Purchase request thresholds.
- Purchase order thresholds.
- Department approval rules.
- Emergency purchasing rules.
- Supplier selection approval.
- Receiving exception approval.

### **18.3 Receiving settings**

- Default receiving location.
- Partial receiving rules.
- Quality inspection requirements.
- Goods acceptance rules.
- Receiving document requirements.

### **18.4 Tax and regional settings**

Procurement tax configuration should use the business's verified financial and tax configuration.

The Procurement Centre must not independently invent or override tax rates.

PNG-specific tax and invoicing requirements must be verified against current official guidance before production deployment.

## **19. Procurement Transaction Details Workspace**

Each major procurement record should have a dedicated details view.

### **19.1 Purchase request details**

Tabs:

- Overview.
- Requested Items.
- Business Justification.
- Approvals.
- Quotations.
- Purchase Orders.
- Activity.

### **19.2 Purchase order details**

Tabs:

- Overview.
- Order Items.
- Supplier.
- Quotation.
- Deliveries.
- Supplier Bills.
- Approvals.
- Documents.
- Activity.

### **19.3 Goods receiving details**

Tabs:

- Overview.
- Purchase Order.
- Received Items.
- Inspection.
- Exceptions.
- Inventory Integration.
- Documents.
- Activity.

### **19.4 Supplier details**

Tabs:

- Overview.
- Supplier Information.
- Products.
- Quotations.
- Purchase Orders.
- Deliveries.
- Finance Information.
- Performance.
- Documents.
- Activity.

### **19.5 Procurement traceability**

Doku must preserve the full purchasing lifecycle.

```
Inventory Reorder Alert
          |
          ▼
    Purchase Request
          |
          ▼
     Approval Record
          |
          ▼
     Supplier RFQ
          |
          ▼
  Supplier Quotations
          |
          ▼
   Quotation Selection
          |
          ▼
     Purchase Order
          |
          ▼
    Goods Received
          |
          ▼
    Inventory Update
          |
          ▼
   Supplier Invoice
          |
          ▼
   Finance Validation
          |
          ▼
   Supplier Payment
```

Not every purchase will use every stage. The system should support appropriately simplified workflows without losing traceability.

## **20. Proposed Procurement API Architecture**

The Procurement Centre communicates with Django REST Framework through versioned APIs.

These are proposed endpoints, not existing implemented APIs.

### **20.1 Supplier management**

```
GET    /api/v1/procurement/suppliers/
POST   /api/v1/procurement/suppliers/
GET    /api/v1/procurement/suppliers/{supplier_id}/
PATCH  /api/v1/procurement/suppliers/{supplier_id}/
POST   /api/v1/procurement/suppliers/{supplier_id}/archive/
GET    /api/v1/procurement/suppliers/{supplier_id}/activity/
```

### **20.2 Purchase requests**

```
GET  /api/v1/procurement/requests/
POST /api/v1/procurement/requests/
GET  /api/v1/procurement/requests/{request_id}/

POST /api/v1/procurement/requests/{id}/submit/
POST /api/v1/procurement/requests/{id}/approve/
POST /api/v1/procurement/requests/{id}/reject/
```

### **20.3 Quotations**

```
GET  /api/v1/procurement/rfqs/
POST /api/v1/procurement/rfqs/
GET  /api/v1/procurement/rfqs/{rfq_id}/

POST /api/v1/procurement/rfqs/{id}/send/
POST /api/v1/procurement/quotations/
GET  /api/v1/procurement/quotations/{quotation_id}/

POST /api/v1/procurement/quotations/compare/
POST /api/v1/procurement/quotations/{id}/select/
```

### **20.4 Purchase orders**

```
GET  /api/v1/procurement/purchase-orders/
POST /api/v1/procurement/purchase-orders/
GET  /api/v1/procurement/purchase-orders/{po_id}/

POST /api/v1/procurement/purchase-orders/{id}/submit/
POST /api/v1/procurement/purchase-orders/{id}/approve/
POST /api/v1/procurement/purchase-orders/{id}/issue/
POST /api/v1/procurement/purchase-orders/{id}/cancel/
POST /api/v1/procurement/purchase-orders/{id}/revise/
```

### **20.5 Goods receiving**

```
GET  /api/v1/procurement/receiving/
POST /api/v1/procurement/receiving/
GET  /api/v1/procurement/receiving/{receiving_id}/

POST /api/v1/procurement/receiving/{id}/inspect/
POST /api/v1/procurement/receiving/{id}/confirm/
POST /api/v1/procurement/receiving/{id}/record-exception/
```

### **20.6 Supplier invoice matching**

```
GET  /api/v1/procurement/invoice-matching/
POST /api/v1/procurement/invoice-matching/
POST /api/v1/procurement/invoice-matching/{id}/review/
POST /api/v1/procurement/invoice-matching/{id}/submit-to-finance/
```

### **20.7 Procurement reports**

```
GET  /api/v1/procurement/reports/
POST /api/v1/procurement/reports/generate/
GET  /api/v1/procurement/reports/{report_id}/
```

### **20.8 API requirements**

All procurement APIs must enforce:

- Authentication.
- Business and organisation context.
- Role permissions.
- Approval authority.
- Supplier and product validation.
- Transaction consistency.
- Audit records.
- Idempotency for duplicate-sensitive operations.
- Financial precision.
- Inventory integration rules.
- Document security.
- Appropriate offline synchronisation handling.

## **21. KivyMD UI Component Architecture**

### **21.1 Proposed package structure**

```
doku/
└── components/
    └── procurement_centre/
        ├── __init__.py
        ├── manifest.json
        ├── component.py
        ├── routes.py
        ├── permissions.py
        │
        ├── screens/
        │   ├── procurement_overview.py
        │   ├── supplier_directory.py
        │   ├── supplier_profile.py
        │   ├── purchase_requests.py
        │   ├── quotation_management.py
        │   ├── quotation_comparison.py
        │   ├── purchase_orders.py
        │   ├── purchase_order_details.py
        │   ├── goods_receiving.py
        │   ├── receiving_exceptions.py
        │   ├── supplier_invoice_matching.py
        │   ├── supplier_performance.py
        │   ├── procurement_reports.py
        │   └── procurement_settings.py
        │
        ├── widgets/
        │   ├── procurement_kpi_card.py
        │   ├── supplier_table.py
        │   ├── supplier_profile_card.py
        │   ├── purchase_request_table.py
        │   ├── quotation_comparison_table.py
        │   ├── purchase_order_table.py
        │   ├── receiving_item_table.py
        │   ├── delivery_status.py
        │   ├── procurement_timeline.py
        │   ├── approval_panel.py
        │   ├── discrepancy_panel.py
        │   └── supplier_performance_card.py
        │
        ├── forms/
        │   ├── supplier_form.py
        │   ├── purchase_request_form.py
        │   ├── rfq_form.py
        │   ├── quotation_form.py
        │   ├── purchase_order_form.py
        │   ├── receiving_form.py
        │   └── supplier_review_form.py
        │
        ├── services/
        │   ├── procurement_api.py
        │   ├── supplier_service.py
        │   ├── purchasing_service.py
        │   ├── quotation_service.py
        │   ├── purchase_order_service.py
        │   ├── receiving_service.py
        │   ├── invoice_matching_service.py
        │   └── procurement_reporting_service.py
        │
        ├── models/
        │   ├── supplier_view_model.py
        │   ├── purchase_request_model.py
        │   ├── purchase_order_model.py
        │   └── receiving_model.py
        │
        ├── state/
        │   ├── procurement_state.py
        │   └── supplier_state.py
        │
        ├── assets/
        │   └── icons/
        │
        └── tests/
            ├── test_supplier_directory.py
            ├── test_purchase_requests.py
            ├── test_quotation_comparison.py
            ├── test_purchase_orders.py
            ├── test_goods_receiving.py
            ├── test_invoice_matching.py
            └── test_procurement_permissions.py
```

This structure is proposed and must be reconciled with the existing Doku V1 project architecture.

### **21.2 UI implementation rules**

- Use the shared Doku design system.
- Reuse supplier, product, approval and document components.
- Keep authoritative procurement records in Django.
- Keep Inventory authoritative for stock quantities.
- Keep Finance authoritative for supplier balances and payments.
- Use decimal-safe monetary representations.
- Support partial receiving.
- Provide clear exception and validation states.
- Prevent duplicate order submissions.
- Preserve purchasing record history.
- Support offline operation and later synchronisation.

### **21.3 Workspace Manager integration**

Procurement components should be detachable, resizable and movable across multiple monitors.

Example arrangement:

[ERP Software für die Materialwirtschaft von oxaion | oxaion](https://images.openai.com/static-rsc-4/kMNXRK_H9FbvMnIZttM4nwRuParna0W99bw8wl_KpuexxHHam34U-s92K83GflFoovhN_OP0H0cdaiT92XLcNRcTzGN6vEDJDLq1XLt3v-XTfBinD4Im5gsna2MPfABoYzP4MGORzrpoCWPcaz51PX3FG30_KK4MsnMsiAabdfw?purpose=inline)

[oxaion.de](https://www.oxaion.de/produkt/kernfunktionen/materialwirtschaft/?utm_source=chatgpt.com)

A procurement manager may arrange:

- Procurement Overview on the main monitor.
- Supplier Directory on a second monitor.
- Purchase Order Details in a detachable panel.
- Quotation Comparison beside the order details.
- Procurement Assistant in a side panel.

Detached panels must preserve the current business context and permissions.

## **22. Offline and Synchronisation Behaviour**

### **22.1 V1 offline capabilities**

The initial local Doku installation should support:

- Viewing supplier records.
- Creating and editing permitted supplier records.
- Creating purchase requests.
- Preparing purchase orders.
- Recording supplier quotations.
- Recording goods received.
- Recording receiving exceptions.
- Viewing procurement history.
- Generating local procurement reports.

External supplier communications may require internet access.

### **22.2 Synchronisation requirements**

Future networked deployments must handle:

- Duplicate purchase requests.
- Duplicate purchase orders.
- Conflicting supplier updates.
- Delayed approval events.
- Partial delivery records.
- Receiving conflicts.
- Invoice matching conflicts.
- Supplier changes during offline operation.

### **22.3 Financial and inventory consistency**

Procurement must not silently overwrite Inventory or Finance records.

Purchasing and receiving events should use durable identifiers, idempotency and approved service contracts.

A duplicate receiving event must not increase inventory twice.

A duplicate supplier invoice submission must not create duplicate payable obligations.

## **23. Security, Audit and Data Governance**

### **23.1 Purchasing security**

- All purchasing operations require authenticated users.
- Approval authority must be enforced by the backend.
- Supplier changes must be audited.
- Purchase orders must preserve revisions.
- Supplier documents must be protected.
- Sensitive supplier payment information must be restricted.
- Procurement exports must follow access permissions.

### **23.2 Supplier payment information**

Supplier bank details, where recorded, require additional protection.

Changing supplier payment details should require:

- Appropriate authority.
- Verification according to business policy.
- Change reason.
- Audit record.
- Additional confirmation for sensitive changes.

Doku must never allow an AI assistant to independently change supplier payment details.

### **23.3 Supplier data ownership**

Businesses own their supplier records and purchasing history.

Doku Prime must not receive unrestricted access to private supplier relationships or purchasing documents.

### **23.4 Audit events**

Important events include:

- Supplier creation and modification.
- Purchase request submission.
- Request approval or rejection.
- RFQ creation and sending.
- Quotation receipt and selection.
- Purchase order approval.
- Purchase order revision.
- Purchase order cancellation.
- Goods receiving.
- Receiving discrepancy.
- Supplier invoice matching.
- Supplier restriction or reactivation.

## **24. V1 Implementation Scope**

### **24.1 Included in proposed V1**

V1 scope

| Feature                  | V1 implementation                        |
| ------------------------ | ---------------------------------------- |
| Procurement Overview     | Purchasing KPIs                          |
| Supplier Directory       | Search and supplier profiles             |
| Supplier Management      | Basic supplier records                   |
| Purchase Requests        | Create, submit and approve               |
| Supplier Quotations      | Manual quotation recording               |
| Quotation Comparison     | Basic supplier comparison                |
| Purchase Orders          | Create, approve and issue                |
| Purchase Order Documents | PDF generation and printing              |
| Goods Receiving          | Full and partial receiving               |
| Receiving Exceptions     | Damaged, missing and incorrect goods     |
| Inventory Integration    | Accepted goods update Inventory          |
| Supplier Bills           | Supplier invoice references and matching |
| Finance Integration      | Supplier payable records through Finance |
| Procurement Reports      | Basic purchasing reports                 |
| Permissions              | Role-based access and approval limits    |
| Audit                    | Purchasing activity history              |
| Offline Support          | Local procurement operations             |

### **24.2 Future releases**

Deferred capabilities

- Supplier self-service portal.
- Automated electronic RFQ distribution.
- Supplier bidding platform.
- Advanced contract management.
- Automated supplier risk intelligence.
- International sourcing.
- Automated freight and customs integration.
- Advanced landed-cost calculation.
- Supplier payment automation.
- AI-assisted autonomous purchasing.
- Advanced procurement optimisation.
- Predictive supply-chain risk analysis.
- Multi-branch consolidated purchasing.
- Marketplace and supplier discovery network.

### **24.3 Important V1 boundary**

V1 should deliver dependable supplier records, purchasing requests, quotations, purchase orders, receiving and Finance integration.

The first release does not need to implement a full enterprise supply-chain management platform.

## **25. Acceptance Criteria**

### **25.1 Supplier management**

- Suppliers can be created and updated.
- Supplier identifiers are unique and stable.
- Supplier search works.
- Supplier documents can be attached securely.
- Supplier activity history is available.
- Supplier records can be archived safely.

### **25.2 Purchasing requests**

- Employees can submit purchasing requests.
- Requests can be reviewed and approved.
- Approval authority is enforced.
- Request status is visible.
- Requests can be linked to procurement orders.

### **25.3 Quotations**

- RFQs can be created.
- Supplier quotations can be recorded.
- Quotation documents can be attached.
- Quotations can be compared.
- Supplier selection is recorded.
- Selection reasons can be documented.

### **25.4 Purchase orders**

- Purchase orders can be created.
- Approval rules are enforced.
- Order revisions are preserved.
- Purchase order documents can be generated.
- Issued orders retain their supplier and quotation references.

### **25.5 Goods receiving**

- Goods can be received against purchase orders.
- Partial deliveries are supported.
- Accepted and rejected quantities are distinguished.
- Receiving discrepancies can be recorded.
- Accepted goods update Inventory correctly.
- Duplicate receiving submissions are prevented.
- Goods Received Notes can be generated.

### **25.6 Finance integration**

- Supplier invoices can be matched against purchasing records.
- Matching exceptions can be reviewed.
- Supplier bills are submitted to Finance.
- Finance remains authoritative for payable balances.
- Duplicate supplier invoices are detected or prevented.

### **25.7 Security and reliability**

- Backend permissions are enforced.
- Purchasing approvals are audited.
- Supplier payment details are protected.
- Offline procurement workflows are tested.
- Synchronisation does not duplicate orders or receiving records.
- Purchase history remains traceable.

## **26. Proposed Design Decisions Register**

The following decisions are proposals and have not yet been formally accepted.

| ID      | Proposed decision                                                                 |
| ------- | --------------------------------------------------------------------------------- |
| PRC-001 | Procurement Centre is the central purchasing management workspace in Doku.        |
| PRC-002 | Supplier records are centrally managed through Procurement Centre.                |
| PRC-003 | Purchasing requests support department and employee initiation.                   |
| PRC-004 | Purchase approvals use the central Authority Service.                             |
| PRC-005 | Procurement supports supplier quotation requests and comparison.                  |
| PRC-006 | Supplier selection decisions must be recorded and traceable.                      |
| PRC-007 | Purchase orders are formal purchasing commitments.                                |
| PRC-008 | Issued purchase orders use controlled revision workflows.                         |
| PRC-009 | Goods receiving supports partial deliveries.                                      |
| PRC-010 | Accepted goods are integrated into Inventory through approved service contracts.  |
| PRC-011 | Rejected or damaged goods are handled through controlled exception workflows.     |
| PRC-012 | Supplier bills and payment balances remain authoritative in Finance.              |
| PRC-013 | Basic three-way matching is included in V1.                                       |
| PRC-014 | Supplier performance indicators are evidence-based.                               |
| PRC-015 | AI may recommend purchasing actions but cannot independently authorise purchases. |
| PRC-016 | Supplier payment detail changes require enhanced authority and audit controls.    |
| PRC-017 | Procurement supports local-first operation and future synchronisation.            |
| PRC-018 | V1 focuses on essential purchasing and supplier management workflows.             |
| PRC-019 | Advanced supply-chain and supplier automation capabilities are deferred.          |

## **27. Final Design Position**

The Doku Procurement Centre should help businesses control how they spend money and acquire the products and services required to operate.

It connects operational demand with supplier relationships, purchasing decisions, goods receiving and financial accountability.

For the initial stationery and printing business, this means knowing when paper or toner needs to be reordered, which supplier offers suitable terms, what was ordered, what actually arrived and what the business still owes.

## **Doku Procurement Centre — Purchasing lifecycle**

**Business Demand**

Inventory needs · Department requests · Operational requirements

**Purchasing and Sourcing**

Requests · Quotations · Supplier selection · Approvals

**Purchase Orders**

Order commitments · Supplier confirmation · Revisions

**Goods Receiving**

Inspection · Partial delivery · Inventory update

**Invoice Matching**

PO · Receiving · Supplier invoice

**Financial Settlement**

Finance · Payables · Supplier payments · Audit

**End of specification.**

## **Next UI specification**

`DOKU_V1_OPERATIONS_CENTRE_UI_SPECIFICATION.md`

This will define the central operational workspace that coordinates daily business activity across departments, employees, tasks, workflows, production, orders, inventory, procurement and service delivery.

It is particularly important because it connects the individual Doku centres into one coordinated business operating environment.