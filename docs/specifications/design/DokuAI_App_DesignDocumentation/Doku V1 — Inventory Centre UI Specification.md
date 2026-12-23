# **Doku V1 — Inventory Centre UI Specification**



Design milestone 03

Proposed design · Version 1.0



The Inventory Centre will manage the products and physical stock that keep a business operating.

For our initial stationery and printing business pilot, it must support everything from adding a new exercise book to receiving a supplier delivery, recording damaged goods, conducting a stocktake and identifying products that need replenishment.

My recommendation is to design it as a **complete inventory management workspace**, rather than just a product list.

It should connect directly with the POS, Procurement, Printing, Finance and Business Intelligence divisions.

## **1. Inventory Centre design philosophy**

The Inventory Centre should answer six important questions:

1. What products and services does the business have?
2. How much stock is currently available?
3. Where is the stock located?
4. What stock has entered or left the business?
5. Which products need attention?
6. What should the business purchase next?

The design should support both a small shop with one storage location and a larger business with multiple branches and warehouses.

For V1, we will implement the essential single-location workflow while preserving the architecture for future expansion.

## **2. Overall Inventory Centre layout**

[X-Inventory | Free Professional Inventory Management Software](https://images.openai.com/static-rsc-4/-5EhEjhYDxXgiHDXm3xJeLT-i2GBa7EB4r2W6JqnWQnBc25Zgth2P1UqMpx2RAZaohVJytFYCxZOnzwjZ2XBdwM7K40XBOXfpuUpeeq6Pye0mOiECiShLFf5wL5UYnBWT9bXH8DYzbLZRq1ySb8LiYAyG74xF-gd9SZQin0e-yg?purpose=inline)

[x-inventory.app](https://x-inventory.app/?utm_source=chatgpt.com)

The Inventory Centre will use the same Doku application shell as the Command Centre and POS Terminal.

Its internal navigation will have these sections:

| Section            | Purpose                          |
| ------------------ | -------------------------------- |
| Inventory Overview | Stock position and attention     |
| Product Catalogue  | Products and services            |
| Stock Movements    | All recorded stock changes       |
| Stock Receiving    | Record supplier deliveries       |
| Stock Adjustments  | Record approved corrections      |
| Stocktaking        | Physical stock verification      |
| Reordering         | Products requiring replenishment |
| Categories         | Product classification           |

The design should make it easy to switch between these functions without leaving the Inventory Centre.

## **3. Inventory Overview**

This is the home screen of the Inventory Centre.

[AI Agent for Inventory | HashMicro](https://images.openai.com/static-rsc-4/qYx2oJ-v7jN14hA7iKqnQlSOhwVwheK19jjDdEzHs9n4HqcvNE-f4-K1AQ29IiX2-sYJkbrrGXJVS2-qAen-XKneI8lWoKRRSO9H1RNzZcRqTnH3drs6vHQvQfV7z1I012rlC5mh1V5RNvu48NiAgWYaVnTS69oMc4J_F8hBkz0?purpose=inline)

[hashmicro.com](https://www.hashmicro.com/my/ai-agent-for-inventory?utm_source=chatgpt.com)

### **Proposed overview screen**

# **Inventory Centre**

Stock position and inventory operations

Illustrative

# **1,284**

Products

# **3,640**

Units in stock

# **18**

Low-stock items

# **7**

Pending actions

**Inventory attention**

**Low-stock products**

18 items

**Out-of-stock products**

**4 items**

**Deliveries awaiting receiving**

**2**

**Recent stock activity**

A4 Paper Pack received

Received

Blue Pen stock adjustment

Adjusted

Exercise Book sold

Sale

All figures and activity above are fictional examples.

The overview should not just display quantities. It should also tell the user which actions need attention.

### **Inventory summary widgets**

- Total products.
- Total units in stock.
- Inventory value.
- Low-stock products.
- Out-of-stock products.
- Pending stock receipts.
- Recent inventory movements.
- Products with unusual stock activity.

Inventory value should use a defined costing method and clearly state the valuation basis. It must not be presented as an arbitrary AI estimate.

## **4. Product Catalogue**

The Product Catalogue is where users create, organise, search, edit and manage the products and services their business sells.

[Data Entry Outsourcing Services | 99.5% Accuracy SLA | Acelerar Technologies](https://images.openai.com/static-rsc-4/K8wtegq4jgVLnnR0nvtkBTkXaZM1Cj38A5cqVl8DBml4X8Qn5-sMAYuryytFc2WhftS0umvRq0k-Hw3dTbOtnIgauA2_g2jW4Iqkxz3oM_uzObYQvw34L8dA5qvPlAXdJgcOScFsHfi6ySp7rAOVkqL8Yz1CfJPmJTcLqI5zwB4?purpose=inline)

[acelerartech.com](https://www.acelerartech.com/data-entry/?utm_source=chatgpt.com)

### **Catalogue screen layout**

The screen should contain:

- Search field for product name, SKU or barcode.
- Category and stock-status filters.
- Product table.
- Add Product button.
- Import and export actions.
- Bulk actions for authorised users.

Proposed table:

| Product           | SKU    | Selling price | Available stock | Status       |
| ----------------- | ------ | ------------- | --------------- | ------------ |
| Exercise Book 64p | ST-002 | K5.00         | 120             | In stock     |
| Blue Pen          | ST-010 | K2.00         | 8               | Low stock    |
| A4 Paper Pack     | ST-020 | K25.00        | 0               | Out of stock |
| Pencil            | ST-030 | K1.50         | 250             | In stock     |

Illustrative catalogue records and prices only.

Selecting a product should open its Product Details workspace.

### **Add Product screen**

[Inventory Management Software in Nepal | Stock, Warehouse & POS – Lekhapal](https://images.openai.com/static-rsc-4/QA4Tj53c7muP7HxXgS4QNSeXgfCsF2tr7k_76Nx_HqlHL2y26ZqMq6AtrkG9fyk_fk2NfvsoWWiiSKgewtMLj4zy1v698wl32YS0OW7-f8dTmI_6A1yVS_AJNALPHZk7yvroApgNp_dOJfVhzFRxLTGHw_UA15pltAHtaTpjocg?purpose=inline)

[lekhapalaccount.com](https://lekhapalaccount.com/inventory-management-software-in-nepal?utm_source=chatgpt.com)

I recommend dividing the form into six logical groups.

**A. Product identity**

- Product name.
- SKU or internal product code.
- Barcode.
- Description.
- Product image.

**B. Classification**

- Category.
- Brand.
- Product type.
- Unit of measurement.

**C. Pricing**

- Purchase cost.
- Selling price.
- Wholesale price, if applicable.
- Minimum selling price, if configured.
- Applicable tax configuration.

**D. Stock configuration**

- Opening stock.
- Reorder level.
- Preferred reorder quantity.
- Initial storage location.

**E. Supplier information**

- Preferred supplier.
- Supplier product code.
- Supplier purchase reference.

**F. Product options**

- Active or archived.
- Track inventory.
- Allow sales when stock is zero, subject to policy.
- Product variants, where supported.

One important distinction: not every item sold by the business is a physical stock item. A photocopy, document formatting service or design service should be represented in the catalogue without necessarily having a physical stock quantity.

### **Product types**

| Type                | Example               | Inventory tracking    |
| ------------------- | --------------------- | --------------------- |
| Stocked product     | Exercise book         | Yes                   |
| Non-stocked product | Special order item    | Optional              |
| Service             | Photocopying          | No physical stock     |
| Composite product   | Printing package      | Depends on components |
| Variable product    | Different paper sizes | Per variant           |

This distinction will also support the future universal Product and Service View across POS, Inventory, Procurement and Marketing.

## **5. Product Details workspace**

[g2.com](https://www.g2.com/products/inflow-inventory/reviews?utm_source=chatgpt.com)

When a user opens a product, Doku should show a complete record.

I recommend six tabs:

1. **Overview:** Product identity, price and current stock.
2. **Stock:** Quantity, locations, reserved quantity and available quantity.
3. **Movements:** All incoming and outgoing stock records.
4. **Purchasing:** Supplier information and purchase history.
5. **Sales:** Sales history and demand trends.
6. **Activity:** Changes to product details and important actions.

### **Stock position terminology**

Doku must distinguish between these quantities:

- On hand: physically recorded stock.
- Reserved: stock committed to orders.
- Available: stock available for new sales or allocation.
- On order: stock ordered but not yet received.

A possible calculation is:

\\[ \text{Available} = \text{On hand} - \text{Reserved} \\]

The actual calculation must account for the product's stock policy and any other relevant allocations.

## **6. Stock Movements**

This screen is the historical record of how stock changes.

[Optimise your warehouse with Odoo Inventory | Numla](https://images.openai.com/static-rsc-4/iCM1tQiaoi2RKCIJvDfKM7m5czhPwlO0j1Zcatw5agWlWa8pZQBBuScJGAuKH1kHyp4GGMkAF0Ueqs4V32GLonSdASdqhA69hq_0tH69WNu9aF0TMsU_O4y0pZO4Rf3gbrQsDQ5O6sVQqGs-sfVxKH0kLzNQZQepYrHvJ3VPMBQ?purpose=inline)

[numla.com](https://numla.com/inventory?utm_source=chatgpt.com)

Every inventory movement should have a traceable source.

Examples:

| Movement         | Example                            |
| ---------------- | ---------------------------------- |
| Purchase receipt | Supplier delivery received         |
| Sale             | Product sold through POS           |
| Customer return  | Sale item returned to inventory    |
| Supplier return  | Damaged goods returned             |
| Adjustment       | Approved stock correction          |
| Transfer         | Movement between locations         |
| Opening balance  | Initial stock entered during setup |
| Write-off        | Damaged or missing goods recorded  |

Each movement should include:

- Movement reference.
- Product.
- Quantity change.
- Previous quantity.
- Resulting quantity.
- Movement reason.
- Related transaction.
- User or process responsible.
- Date and time.

**Critical design principle:** users must not directly overwrite stock quantities. They should perform a recognised stock movement or adjustment. This preserves the stock ledger and makes inventory discrepancies traceable.

## **7. Stock Receiving**

Stock Receiving handles products delivered by suppliers.

[StockKit - Manage purchase orders migrate Stocky data and print labels. | Shopify App Store](https://images.openai.com/static-rsc-4/XgagOcSIrUVbO6l1RgdY--nT9lCumQwpU3nurZZVzSTz6Sg-aBIM_7RRGncxySVeSTYmw5GA2A1FFgIEsddXpJ0FcKo2XnHL-drdwbqPz7JHpXl-vrXibCfSkA3voTn2Wp7ZAg2Q6TCGNQ-VY083NGf5WLFrOH4a5zo5o9Gq1xk?purpose=inline)

[apps.shopify.com](https://apps.shopify.com/stockkit?utm_source=chatgpt.com)

### **Receiving workflow**

1. **Select supplier**

   Choose an existing supplier or register a new one.
2. **Select purchase order**

   Load the expected products and quantities, if a purchase order exists.
3. **Verify delivery**

   Compare delivered goods with the purchase order and supplier documents.
4. **Record received quantities**

   Enter the actual quantities accepted, rejected or short-delivered.
5. **Review discrepancies**

   Record damaged, missing or incorrect items.
6. **Confirm receipt**

   Save the receiving transaction and create the corresponding stock movements.

For V1, the system should support partial deliveries. For example, if a business orders 100 exercise books but receives 80, Doku should record 80 received and leave the remaining 20 outstanding.

A confirmed receipt should update inventory and, where applicable, the procurement and financial records.

## **8. Stock Adjustments**

Adjustments are necessary when the physical stock differs from the recorded quantity.

Common reasons include:

- Damaged products.
- Missing products.
- Theft or suspected loss.
- Data entry corrections.
- Supplier quantity discrepancies.
- Stocktaking differences.

[Adjusting Stock Levels – vintrace](https://images.openai.com/static-rsc-4/IPOjCCJvquU7r0kOx-N_OHVAhrA-ODca81iRK7BRmScNkO742MYZnpIvM8tMdz4WLk-n5utjeTXet8jko9DO4apsd3ORn13nedwGzACClqLzcni-yTUzi32cHCv_wNWdXrGA3GWmUTzSoKsX4HUjGkpaFrevbI1w2eF8QInVngg?purpose=inline)

[support.vintrace.com](https://support.vintrace.com/hc/en-us/articles/32303269835156-Adjusting-Stock-Levels?utm_source=chatgpt.com)

The adjustment form should contain:

| Field               | Purpose                                |
| ------------------- | -------------------------------------- |
| Product             | Item being adjusted                    |
| Current quantity    | Existing recorded quantity             |
| Adjustment quantity | Increase or decrease                   |
| New quantity        | Result after adjustment                |
| Reason              | Why the adjustment is necessary        |
| Evidence            | Optional supporting notes or documents |
| Approval            | Required authority where applicable    |

An adjustment should never silently change stock. It must create a permanent movement record.

For sensitive or high-value adjustments, Doku should require a second authorised user to approve the change.

## **9. Stocktaking**

Stocktaking allows the business to compare its recorded inventory with the physical quantities actually counted.

[Cycle Counting vs. Full Physical Inventory: What’s Best for Your Business?](https://images.openai.com/static-rsc-4/xqx_GGznSclQO4i8ye3_D2NYEyiWbEPf5Bk8Ni1IrkpvdNTNZVeuLi-ejL1R4X5DiU1MzRizd1lQmfVA2g03nKA5mG0j48_TpkLd7PN5LzN_6JBEzN5GHeGxmZS_OiLRF_InAOA3t1uSkbsFKbG3e5XcrFBQKSDwb01KDtKslxA?purpose=inline)

[linkedin.com](https://www.linkedin.com/pulse/cycle-counting-vs-full-physical-inventory-whats-best-your-dcgvc?utm_source=chatgpt.com)

### **Proposed stocktake process**

1. Create a stocktake session.
2. Select the products or category to count.
3. Generate the count list.
4. Enter physically counted quantities.
5. Identify differences.
6. Review and investigate discrepancies.
7. Approve the stocktake.
8. Generate adjustment movements for approved differences.

Example:

| Product       | Recorded | Counted | Difference |
| ------------- | -------- | ------- | ---------- |
| Exercise Book | 120      | 118     | -2         |
| Blue Pen      | 50       | 48      | -2         |
| Pencil        | 200      | 200     | 0          |

Example stocktake results.

Doku should preserve the original count, the recorded stock position and the approved adjustment.

For a single-computer pilot, stocktaking can initially be straightforward. More advanced stocktake locking and concurrent counting will become important when multiple users or branches are introduced.

## **10. Reordering and Inventory Intelligence**

The Reordering screen should help business owners identify what needs to be purchased.

[StockSmart Inventory Planner - Know what to reorder, when to reorder, and how much... | Shopify App Store](https://images.openai.com/static-rsc-4/i-L8LWLLisxSLpUcq6S0WZ_SvQSgf6ozItjqWhammd9Rl5u6KMzlKpLaDX0bIBAYmNRRCO6Ylyyz1Gjw5Dl1SxUhJ5i2WDsvFlkDBCUM0XDQLjQr5HBC-vodgc9AherFI6jI5jhNTuxIU3iWMm0UxC8ITj96wn0amm-F3e6vXII?purpose=inline)

[apps.shopify.com](https://apps.shopify.com/stocksmart?utm_source=chatgpt.com)

The system should identify products based on configured reorder levels.

For example:

| Product       | Available | Reorder level | Suggested action |
| ------------- | --------- | ------------- | ---------------- |
| Blue Pen      | 8         | 20            | Review reorder   |
| Exercise Book | 12        | 30            | Review reorder   |
| A4 Paper      | 0         | 10            | Urgent review    |

The suggested order quantity should consider:

- Current available stock.
- Outstanding purchase orders.
- Expected demand, where reliable history exists.
- Supplier lead time, when recorded.
- Preferred reorder quantity.
- Storage or purchasing constraints.

Doku should not automatically place an order simply because stock is low. It can prepare a purchase request for an authorised person to review.

### **Inventory Intelligence examples**

- Products selling faster than usual.
- Items repeatedly reaching low-stock levels.
- Products with no recorded movement for an extended period.
- Unexpected stock reductions.
- Purchasing patterns that may create overstock.
- Products that could run out before the next delivery.

AI recommendations must explain the data behind them. Stock quantities and inventory valuation remain controlled by deterministic business services.

## **11. Inventory integration with other Doku divisions**

The Inventory Centre must share consistent product and stock information with the rest of Doku.

**Doku Inventory Centre**

Product catalogue and stock ledger

**POS**

Sales deduct stock

**Procurement**

Receipts increase stock

**Finance**

Inventory valuation and costs

**Printing**

Paper and materials usage

**Customer Orders**

Reservations and fulfilment

**Business Intelligence**

Stock trends and analysis

Examples:

- A POS sale reduces the available stock.
- A confirmed supplier receipt increases stock.
- A customer return can increase stock if the item is accepted back into sellable inventory.
- A printing job can consume paper and other configured materials.
- Finance receives the appropriate inventory and cost records.
- Business Intelligence analyses movements and stock trends.

These integrations should use the existing Doku platform service boundaries and event architecture. The Inventory Centre must not directly modify another division's database records.

### **A particularly important printing requirement**

For stationery and printing businesses, Doku should eventually support materials consumption.

For example, a printing job that uses 100 sheets of A4 paper could create a material consumption record when the job reaches the appropriate production stage.

However, we should not deduct paper merely because a quotation or job was created. Material consumption should occur at a clearly defined, auditable production event.

This will connect the Inventory Centre to the Printing Centre in a useful way.

## **12. KivyMD component architecture**

The Inventory Centre should be divided into reusable interface components and workflow services.

### **Proposed project structure**

```
modules/
└── inventory/
    ├── __init__.py
    ├── screen.py
    ├── view_model.py
    ├── inventory_state.py
    │
    ├── screens/
    │   ├── overview.py
    │   ├── product_catalogue.py
    │   ├── product_details.py
    │   ├── product_form.py
    │   ├── stock_movements.py
    │   ├── stock_receiving.py
    │   ├── stock_adjustments.py
    │   ├── stocktaking.py
    │   └── reordering.py
    │
    ├── components/
    │   ├── inventory_summary_card.py
    │   ├── product_table.py
    │   ├── product_search.py
    │   ├── stock_status_badge.py
    │   ├── stock_quantity_display.py
    │   ├── stock_movement_table.py
    │   ├── receiving_form.py
    │   └── stocktake_table.py
    │
    ├── services/
    │   ├── inventory_api_service.py
    │   ├── product_service.py
    │   └── inventory_dashboard_service.py
    │
    ├── workflows/
    │   ├── product_workflow.py
    │   ├── receiving_workflow.py
    │   ├── adjustment_workflow.py
    │   └── stocktake_workflow.py
    │
    └── tests/
        ├── test_products.py
        ├── test_stock_movements.py
        ├── test_receiving.py
        ├── test_adjustments.py
        └── test_stocktaking.py
```

### **Component responsibilities**

| Component                   | Responsibility                                           |
| --------------------------- | -------------------------------------------------------- |
| `screen.py`                 | Inventory Centre entry point                             |
| `view_model.py`             | Presentation state and screen data                       |
| `inventory_state.py`        | Current selection, filters and view state                |
| `product_table.py`          | Product catalogue presentation                           |
| `stock_quantity_display.py` | Stock quantity presentation                              |
| `inventory_api_service.py`  | API communication                                        |
| Workflow services           | Coordinate receiving, adjustment and stocktake processes |

The interface should remain separate from the authoritative inventory business logic in Django.

## **13. Proposed API endpoints**

These are initial endpoint proposals to reconcile with the existing Doku V1 API specification.

```
GET    /api/v1/inventory/overview/

GET    /api/v1/products/
POST   /api/v1/products/
GET    /api/v1/products/{product_id}/
PATCH  /api/v1/products/{product_id}/

GET    /api/v1/inventory/stock/
GET    /api/v1/inventory/movements/

POST   /api/v1/inventory/receipts/
GET    /api/v1/inventory/receipts/{receipt_id}/
POST   /api/v1/inventory/receipts/{receipt_id}/confirm/

POST   /api/v1/inventory/adjustments/
POST   /api/v1/inventory/adjustments/{adjustment_id}/approve/

POST   /api/v1/inventory/stocktakes/
GET    /api/v1/inventory/stocktakes/{stocktake_id}/
POST   /api/v1/inventory/stocktakes/{stocktake_id}/counts/
POST   /api/v1/inventory/stocktakes/{stocktake_id}/complete/

GET    /api/v1/inventory/reorder-suggestions/
```

The API must enforce authentication, business context, role permissions, approval limits and transaction integrity.

## **14. Inventory Centre design requirements**

| Area                | Requirement                                                                |
| ------------------- | -------------------------------------------------------------------------- |
| Product records     | Unique identifiers and traceable changes                                   |
| Stock movements     | Permanent, auditable movement history                                      |
| Stock receiving     | Support partial deliveries                                                 |
| Stock adjustments   | Require a reason and appropriate authority                                 |
| Stocktaking         | Preserve original and counted quantities                                   |
| Reordering          | Recommendations based on configured stock rules                            |
| POS integration     | Deduct stock exactly once per completed sale                               |
| Finance integration | Consistent inventory costing records                                       |
| Offline operation   | Local inventory remains available                                          |
| Data integrity      | Prevent negative or inconsistent stock unless policy explicitly permits it |
| User interface      | Search, filters, sorting and accessible tables                             |
| Security            | Server-side permissions and approval enforcement                           |

### **Product data integrity**

A product should not simply be deleted after it has been used in business transactions. Doku should normally archive it so that previous sales, stock movements and financial records remain intact.

Product prices should also have a history where changes matter to reporting and transaction traceability.

## **15. V1 implementation boundary**

| Feature                         | V1 decision                  |
| ------------------------------- | ---------------------------- |
| Product catalogue               | Implement                    |
| Product and service types       | Implement basic types        |
| SKU and barcode                 | Implement                    |
| Product categories              | Implement                    |
| Selling and purchase prices     | Implement                    |
| Opening stock                   | Implement                    |
| Stock receiving                 | Implement                    |
| Partial receiving               | Implement                    |
| Stock movements                 | Implement                    |
| Stock adjustments               | Implement                    |
| Stocktaking                     | Implement basic workflow     |
| Low-stock alerts                | Implement                    |
| Reorder suggestions             | Implement rule-based version |
| Product sales history           | Implement basic version      |
| Supplier linkage                | Implement                    |
| Multiple warehouses             | Architecture-ready, later    |
| Complex product variants        | Limited initially            |
| Batch and expiry tracking       | Later                        |
| Automated demand forecasting    | Later                        |
| Advanced inventory optimisation | Later                        |
| AI purchasing autonomy          | Later                        |

## **16. Inventory acceptance criteria**

Before this screen is accepted for the pilot, it should pass the following tests:

- Users can create and update product records.
- Products can be searched by name, SKU and barcode.
- Physical stock and services are handled correctly.
- Opening stock is recorded with provenance.
- Completed POS sales create the correct stock movements.
- A supplier receipt increases stock exactly once.
- Partial deliveries are supported.
- Stock adjustments require reasons and appropriate authority.
- Stocktaking records physical quantities and differences.
- Approved adjustments reconcile the stock ledger.
- Archived products remain available in historical transactions.
- Low-stock alerts use configured reorder levels.
- Inventory records survive application restarts.
- Failed operations do not silently alter stock.
- Offline operations remain available through the local backend.
- Inventory valuation uses a defined and tested costing method.

Stock integrity is a release requirement. A dashboard showing attractive inventory figures is not useful if the underlying quantities are unreliable.

## **17. Proposed Inventory design decisions**

| ID      | Proposed decision                                                       |
| ------- | ----------------------------------------------------------------------- |
| INV-001 | Inventory Centre is the central inventory management workspace.         |
| INV-002 | Product and service records share a unified catalogue foundation.       |
| INV-003 | Physical stock is tracked through inventory movements.                  |
| INV-004 | Stock quantities cannot be silently overwritten.                        |
| INV-005 | Receiving supports partial supplier deliveries.                         |
| INV-006 | Stock adjustments require reasons and appropriate authority.            |
| INV-007 | Stocktaking compares recorded and physical quantities.                  |
| INV-008 | Reordering uses configurable stock rules.                               |
| INV-009 | POS and Procurement integrate through controlled workflows.             |
| INV-010 | Inventory records remain traceable and auditable.                       |
| INV-011 | The initial deployment prioritises one computer and one stock location. |
| INV-012 | The architecture preserves future multi-location inventory support.     |

These are proposed decisions, pending formal acceptance and incorporation into the technical decision register.

## **18. Where we go next**

**Doku Printing Centre**

Next design milestone

Customer print jobs, quotations, production queues, document handling, printing workflow, quality checks, collection and material consumption.

This is especially important because Doku is being designed initially around a stationery and printing business. The Printing Centre will connect customer orders, inventory, POS and finance into one complete workflow.