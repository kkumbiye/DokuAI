# **Doku V1 — Point of Sale (POS) Terminal UI Specification**



Design milestone 02

Proposed design · Version 1.0



The POS Terminal is one of the most important screens in Doku's first release. For a stationery and printing business, it must make serving customers fast, recording transactions reliable, and handling payments straightforward.

My design recommendation is to make the POS Terminal a **dedicated, transaction-focused workspace** rather than an ordinary dashboard with a shopping cart.

The cashier should be able to complete a normal sale with minimal clicks, while authorised staff can access more advanced functions when needed.

## **1. POS design philosophy**

The POS Terminal should prioritise:

1. Speed — common sales should take only a few steps.
2. Clarity — the cashier can immediately see products, quantities and totals.
3. Accuracy — prices, discounts, payments and change are calculated reliably.
4. Offline operation — essential sales continue when the internet is unavailable.
5. Accountability — every completed transaction has a traceable record.
6. Simplicity — new employees should be able to learn the terminal quickly.

The screen should support mouse, keyboard and barcode scanner input. A touchscreen-friendly layout can be supported without making touch mandatory.

## **2. Overall screen layout**

## **3. Proposed POS Terminal appearance**

[Retail POS Dashboard – Modern Sales Experience by RP UXCollab on Dribbble](https://images.openai.com/static-rsc-4/WnhxWncoTSmEgldcPqQZuCaZ-qCK68ClYo6ORGmcBRAM2WQmgiV7tiZ4S8ko_zgV3YyfBiCbgS_xy8u0Dkb3BlcriCz9QR4HPo2gg2xY-E1yY1Tt5VWVJE5On44SfXmNJNKTA6bIgkMBFqjKquqrUuBB6ruZ4lpI1BQu6EN-a7c?purpose=inline)

[dribbble.com](https://dribbble.com/shots/26506427-Retail-POS-Dashboard-Modern-Sales-Experience?utm_source=chatgpt.com)

The terminal should have four main working areas:

| Area          | Purpose                                        |
| ------------- | ---------------------------------------------- |
| Top bar       | Cashier, register, customer and sale status    |
| Product area  | Search, barcode entry, categories and products |
| Cart area     | Selected products, quantities and prices       |
| Checkout area | Subtotal, discount, total, payment and change  |

### **Conceptual Doku POS screen**

## **DOKU POS**

Register Open

Cashier: Alex

Search product or scan barcode...

F2

**Products**

All products

All

Stationery

Paper

Office

Printing

Other

**Exercise Book**

### **K 5.00**

Available

**Blue Pen**

### **K 2.00**

Available

**A4 Paper Pack**

### **K 25.00**

Available

**Pencil**

### **K 1.50**

Available

**Eraser**

### **K 1.00**

Available

**Ruler**

### **K 3.00**

Available

**Current Sale**

Customer

Walk-in

**Exercise Book**

2 × K 5.00

**K 10.00**

**Blue Pen**

3 × K 2.00

**K 6.00**

**A4 Paper Pack**

1 × K 25.00

**K 25.00**

Subtotal

**K 41.00**

Discount

**K 0.00**

**TOTAL**

# **K 41.00**

### **CHARGE K 41.00**

Illustrative transaction only

F2 Search · F4 Customer · F8 Discount · F9 Payment

Offline-ready design

Conceptual POS layout using illustrative products and prices, not a functioning terminal.

The product area should occupy the larger part of the screen. The cart and checkout area should remain visible at all times so that the cashier never loses sight of the transaction.

## **4. Product selection and search**

The cashier should be able to add products in three ways:

- Scan a barcode.
- Search by product name, SKU or barcode.
- Select a product from the category grid.

### **Search behaviour**

When the cashier types `exercise`, Doku should display matching products immediately.

**Product search**

exercise

**Exercise Book — 32 Pages**

SKU: ST-001

**K 3.50**

**Exercise Book — 64 Pages**

SKU: ST-002

**K 5.00**

**Exercise Book — 96 Pages**

SKU: ST-003

**K 7.50**

A barcode scanner should behave like a keyboard input device where possible: scan, identify the product, and add it to the cart without requiring the cashier to click the search field each time.

If a product has no available stock, Doku should display a clear warning. Selling below available stock should follow a configurable business policy and require appropriate authority where necessary.

## **5. Shopping cart**

The cart is the heart of the POS Terminal.

Each cart item should show:

- Product name and variant.
- Quantity.
- Unit price.
- Line total.
- Discount, if authorised.
- Stock availability.

The cashier should be able to increase or decrease quantities, remove items and inspect product details.

**Important financial rule:** the desktop must not independently determine the final authoritative transaction amount. The backend validates product prices, applicable discounts, taxes where configured, rounding and totals.

### **Cart behaviour**

| Action          | Expected behaviour                                |
| --------------- | ------------------------------------------------- |
| Add product     | Add a new line or increase an existing quantity   |
| Change quantity | Recalculate the line and sale totals              |
| Remove item     | Remove the line after appropriate confirmation    |
| Apply discount  | Check permission and discount limits              |
| Change customer | Associate the sale with the selected customer     |
| Hold sale       | Save the unfinished transaction                   |
| Resume sale     | Restore a previously held transaction             |
| Cancel sale     | Cancel safely and preserve required audit history |

Held transactions should be recoverable after a desktop restart. They must not be mistaken for completed sales.

## **6. Customer selection**

Not every customer needs a profile. Walk-in sales must remain quick.

The customer section should offer:

- Walk-in customer.
- Existing customer search.
- Create new customer.
- Customer account and credit information, when authorised.
- Customer-specific pricing, if configured.

A customer account sale is not the same as an ordinary cash sale. It creates a receivable and must follow the customer's credit terms and business approval rules.

## **7. Checkout and payment**

[Payment Options](https://images.openai.com/static-rsc-4/VDdUCpntjAhllUl9KiENteJaTvZU49xpQaOuaSeAdvPbNZuF8pt1IqiGgHj2ZTOQE33j3tXnMqeESi6ueqzrXG4n9DQvpVPgdN-WjRlmHp6DI8--w72jCorLJjBDLok2T5yHyAfX_TJ2nQ9fRN9HfMN61KnhhUfI724sLhenFo8?purpose=inline)

[poshelp.robotill.com](https://poshelp.robotill.com/PaymentOptions.aspx?utm_source=chatgpt.com)

The checkout screen should make the amount due prominent and provide a simple payment process.

Supported V1 payment methods should be configurable rather than hard-coded.

Potential payment types:

- Cash.
- Customer account or approved credit.
- Other payment methods configured for the business.

We should not assume particular PNG bank, mobile money or card integrations are available until their actual provider capabilities and commercial requirements have been verified.

### **Example cash checkout**

## **Payment**

Illustrative transaction

Amount due

# **K 41.00**

**Payment method**

**Cash**

**Other**

**Account**

**Cash received**

# **K 50.00**

**Change due**

# **K 9.00**

### **COMPLETE SALE**

The backend should validate the payment and commit the sale atomically. The system must not display a completed sale simply because the cashier pressed a button. It must wait for confirmation from the backend.

For cash payments, the change calculation should be based on validated monetary amounts. For split payments, each payment allocation must be recorded and the sum reconciled against the sale total.

## **8. Receipt and sale completion**

Once the backend confirms the transaction, Doku should open a sale-completion screen.

[Add notes to the sale – Aronium Help Center](https://images.openai.com/static-rsc-4/M-mTFtS-CeDCkRVujwmHkCrGKxTeDiCcKg2PXPiX7HCOftpNf4gYn87mLIi4gemgwdq-TzvWQBt9wEEhZEG8rEzqayr3x1e091qdv929FclYkFoq0XcxNlQHYp6pMy0bZ1J2bIcgFv48D5mj9qwbgnl-1dpNgxCgL5UZTYMoQ4I?purpose=inline)

[help.aronium.com](https://help.aronium.com/hc/en-us/articles/4402015114514-Add-notes-to-the-sale?utm_source=chatgpt.com)

The completion screen should display:

- Sale reference number.
- Date and time.
- Customer, if selected.
- Items purchased.
- Subtotal, discounts and final amount.
- Payment method and amount received.
- Change due, where applicable.
- Cashier and register details.

Actions:

- Print receipt.
- Save or export receipt as PDF.
- Reprint receipt with appropriate audit tracking.
- Start another sale.
- Return to the Command Centre.

Receipt printing should use a configurable receipt template and support the printers available on the business computer.

A completed sale must not be edited by silently changing its original transaction. Returns, refunds and corrections should use separate controlled transactions.

## **9. Cash register and shift management**

The POS Terminal should connect directly to cash register management.

A cashier should not simply start selling without an established register session.

### **Proposed cash session lifecycle**

1. **Open register**

   Cashier signs in and opens a cash session.
2. **Enter opening cash**

   Cashier records the opening float.
3. **Conduct sales**

   Cash transactions are recorded against the active session.
4. **Record cash movements**

   Approved cash additions, withdrawals and other adjustments are recorded separately.
5. **Close register**

   Cashier declares the counted cash at the end of the session.
6. **Reconcile**

   Doku compares expected cash with counted cash and records any difference.

The reconciliation must distinguish:

- Opening cash.
- Cash received from sales.
- Cash refunds.
- Cash paid out.
- Cash added or removed through authorised movements.
- Expected closing cash.
- Actual counted cash.
- Difference.

A manager may need to review and approve discrepancies based on the business's configured authority rules.

## **10. POS management functions**

The cashier should have access to a limited set of functions, while managers and owners can access additional controls.

| Function                          | Cashier           | Manager/Owner         |
| --------------------------------- | ----------------- | --------------------- |
| Complete normal sale              | Yes               | Yes                   |
| Search products                   | Yes               | Yes                   |
| Select customer                   | Yes               | Yes                   |
| Apply ordinary permitted discount | Configurable      | Yes                   |
| Apply exceptional discount        | Approval          | Yes, within authority |
| Hold and resume sale              | Yes               | Yes                   |
| Cancel completed sale             | No                | Controlled correction |
| Process return                    | Configurable      | Yes, within authority |
| Process refund                    | Approval          | Yes, within authority |
| Open/close cash session           | Assigned register | Oversight             |
| View sales reports                | Limited           | Broader access        |

The actual authority matrix must be configurable. A manager is not automatically authorised to perform every financial action.

## **11. POS workflow and system architecture**

The transaction should follow a consistent backend-controlled lifecycle.

**Start sale**

Open a new transaction

**Add products**

Barcode, search or product selection

**Validate cart**

Prices, stock, discounts and customer details

**Checkout**

Calculate amount due and record payment details

**Backend transaction**

Validate authority, commit sale and financial records

**Sale completed**

Receipt, inventory movements, payment records and audit

### **Backend responsibilities**

When a sale is completed, the backend must coordinate the required records:

1. Sales transaction and line items.
2. Product and price snapshots.
3. Inventory movements.
4. Payment records.
5. Financial journal entries, where accounting is configured.
6. Cash register session totals.
7. Audit records.
8. Business events for reports and other modules.

These records must be committed consistently. If a critical part fails, the system must not leave a partially completed sale.

### **Proposed API endpoints**

```
GET    /api/v1/pos/registers/
POST   /api/v1/pos/sessions/open/
POST   /api/v1/pos/sessions/close/

GET    /api/v1/pos/products/search/
POST   /api/v1/pos/sales/
GET    /api/v1/pos/sales/{sale_id}/

POST   /api/v1/pos/sales/{sale_id}/items/
PATCH  /api/v1/pos/sales/{sale_id}/items/{item_id}/
DELETE /api/v1/pos/sales/{sale_id}/items/{item_id}/

POST   /api/v1/pos/sales/{sale_id}/hold/
POST   /api/v1/pos/sales/{sale_id}/resume/
POST   /api/v1/pos/sales/{sale_id}/complete/

POST   /api/v1/pos/sales/{sale_id}/returns/
POST   /api/v1/pos/sales/{sale_id}/refunds/
```

These are proposed endpoint names to reconcile with the existing API specification.

## **12. Offline-first POS**

This is a particularly important requirement for Doku.

The POS should continue to function when internet access is unavailable. For the initial single-computer deployment, the local Django backend and local database should remain available even when the internet connection is lost.

**POS connection status**

Local system available

**Local Doku**

Desktop and local backend running

Available

**Internet connection**

External services unavailable

Offline

**What should continue working?**

- Local product search.
- Normal sales.
- Cash payments.
- Receipt generation and local printing.
- Local inventory updates.
- Cash session management.
- Local reporting.

  **What may be unavailable?**
- Cloud AI assistance.
- External payment verification.
- Cloud synchronisation.
- Remote access.

A critical distinction: if the local backend or database is unavailable, the desktop must not pretend it can safely complete transactions. It should show a clear system failure and use a properly designed recovery procedure.

For future multi-computer installations, we will need stronger shared-register coordination, durable transaction queues, and explicit synchronisation rules. That is a later implementation milestone.

## **13. KivyMD component architecture**

Proposed package structure:

```
modules/
└── pos/
    ├── __init__.py
    ├── screen.py
    ├── view_model.py
    ├── pos_state.py
    │
    ├── components/
    │   ├── product_search.py
    │   ├── category_selector.py
    │   ├── product_grid.py
    │   ├── cart_panel.py
    │   ├── cart_item.py
    │   ├── customer_selector.py
    │   ├── sale_totals.py
    │   ├── payment_dialog.py
    │   ├── receipt_preview.py
    │   └── register_status.py
    │
    ├── services/
    │   ├── pos_api_service.py
    │   ├── barcode_service.py
    │   └── receipt_service.py
    │
    ├── workflows/
    │   ├── sale_workflow.py
    │   ├── payment_workflow.py
    │   ├── return_workflow.py
    │   └── cash_session_workflow.py
    │
    └── tests/
        ├── test_cart.py
        ├── test_payment.py
        ├── test_sale_workflow.py
        └── test_cash_session.py
```

The POS screen manages presentation. The view model manages screen state. Workflow services coordinate user actions. The Django backend remains authoritative for transaction validation and financial integrity.

## **14. V1 implementation boundary**

| Feature                                 | V1                                      |
| --------------------------------------- | --------------------------------------- |
| Product search                          | Implement                               |
| Barcode scanning                        | Implement basic scanner support         |
| Product category selection              | Implement                               |
| Shopping cart                           | Implement                               |
| Quantity editing                        | Implement                               |
| Customer selection                      | Implement                               |
| Cash payments                           | Implement                               |
| Customer account sales                  | Basic, controlled                       |
| Configurable payment methods            | Implement basic framework               |
| Receipt generation                      | Implement                               |
| Receipt printing                        | Implement                               |
| Held sales                              | Implement                               |
| Cash sessions                           | Implement                               |
| Returns and refunds                     | Implement controlled workflows          |
| Sales history                           | Implement                               |
| Basic sales reports                     | Implement                               |
| Split payments                          | Consider after basic payment validation |
| Advanced promotions                     | Later                                   |
| Loyalty programmes                      | Later                                   |
| Multiple tills and branch consolidation | Later                                   |
| External payment integrations           | Provider-dependent, later               |
| AI-driven sales recommendations         | Later                                   |

## **15. POS acceptance criteria**

The terminal should not be considered ready for the pilot until it passes these checks:

- A cashier can open an authorised register session.
- A barcode scan correctly identifies a product.
- A cashier can search for and add products.
- Quantities and totals are calculated accurately.
- Unauthorised discounts are rejected by the backend.
- Cash payment and change calculations are correct.
- A completed sale updates inventory exactly once.
- A completed sale creates the required payment and financial records.
- A failed request cannot accidentally create duplicate sales when retried.
- A held sale can be recovered.
- A receipt can be printed.
- Returns and refunds are traceable.
- Cash sessions reconcile correctly.
- Normal sales continue without internet access.
- A local backend/database failure is clearly reported.
- Sales records survive desktop restart.

Financial correctness, transaction integrity and recovery are release gates, not optional improvements.

## **16. Proposed POS design decisions**

| ID      | Decision                                                               |
| ------- | ---------------------------------------------------------------------- |
| POS-001 | Dedicated transaction-focused POS workspace.                           |
| POS-002 | Product search, barcode scanning and category selection.               |
| POS-003 | Persistent shopping cart and checkout summary.                         |
| POS-004 | Walk-in and registered customer support.                               |
| POS-005 | Configurable payment methods.                                          |
| POS-006 | Backend-authoritative transaction calculations and validation.         |
| POS-007 | Local-first sales operation.                                           |
| POS-008 | Cash register and shift management.                                    |
| POS-009 | Controlled returns, refunds and discounts.                             |
| POS-010 | Receipt generation and printing.                                       |
| POS-011 | Transaction integrity, idempotency and auditability.                   |
| POS-012 | Keyboard, mouse, barcode scanner and touchscreen-friendly interaction. |

These are proposed design decisions, pending formal acceptance and incorporation into the Doku technical decision register.

## **17. What I recommend designing next**

[Zyra — All-in-one POS, ERP & Online Store](https://images.openai.com/static-rsc-4/t2aT5MWt9SiyXKNNYiOiiC4UH2xmL8Kp7O85o8cgK9GBn31zon8CtEvTb6giBJ45SDYr34q2_FWs3rO41N_DwAL7UM_zXRi7Dh4RX9hhgBWrVNXhYw2nRhrBA9WL-hhmxtyJ3iK1zgAjOZdKwE1Urx6owSbWflhSTI1YTFz66Jo?purpose=inline)

**Doku Inventory Centre**

Next design milestone

Product catalogue, stock levels, receiving, stock movements, stocktaking, suppliers and intelligent reorder management.

The Command Centre gives the business owner an overview. The POS handles sales. The Inventory Centre will connect sales to the actual movement of products and stock.

That gives us three important parts of Doku's first business operating experience.

We should design them as one connected system, not three isolated screens.