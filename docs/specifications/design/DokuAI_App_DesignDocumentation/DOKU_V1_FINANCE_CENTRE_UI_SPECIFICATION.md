# **DOKU V1 FINANCE CENTRE UI SPECIFICATION**

**Suggested filename:** `DOKU_V1_FINANCE_CENTRE_UI_SPECIFICATION.md`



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

The Doku Finance Centre is the central financial management workspace for businesses operating within the Doku ecosystem.

It provides business owners and authorised employees with a unified view of financial activity, including sales, expenses, cash, customer debts, supplier obligations, accounting records, financial reports and business performance.

The Finance Centre must connect financial activity from other Doku workspaces rather than create separate financial records in each module.

For example:

- POS records sales and payments.
- Inventory records stock movements and valuation-related events.
- Printing Centre records printing jobs and production costs.
- Procurement records purchases and supplier obligations.
- Customer Centre provides customer account information.
- Finance Centre brings the relevant financial consequences together.

**Core principle:** Every financial figure must be traceable to its underlying transaction, source, calculation and accounting treatment.

The Finance Centre must prioritise financial accuracy and record integrity over visual complexity or AI-driven automation.

## **2. Design philosophy**

[EasyLedger - Desktop Accounting Software for Small Business | $299 One-Time Purchase](https://images.openai.com/static-rsc-4/YeQUK-CdxDqMRT9DnNHQ2SUQgxUfE8YgzGZTkg5xco0hSzqWU6P3XfSchjBlpWNN9_AE3I_26OlgQkfOixj2aszNLs4auMo6K1jI1kZXkEg_cHH4xdlTlvtX18zAkveGZOKBhub1cn6zhElIhDg4nXNg1wDKKYd5jK46_9o9CYQ?purpose=inline)

[easyledger.tech](https://easyledger.tech/?utm_source=chatgpt.com)

The Finance Centre should feel like a professional financial management environment that remains accessible to small-business operators.

### **2.1 Design principles**

1. **Financial accuracy:** Financial calculations must be deterministic and validated.
2. **Traceability:** Users must be able to navigate from a financial summary to its underlying records.
3. **Controlled authority:** Financial actions require appropriate permissions and approval limits.
4. **Consistency:** Sales, purchases, expenses and payments follow shared accounting rules.
5. **Progressive complexity:** Users can operate in Simple, Professional or Advanced modes.
6. **Transparency:** Estimates, actual figures, reconciled figures and incomplete records must be distinguishable.
7. **Auditability:** Financial records must retain their history.
8. **Local relevance:** Currency, tax, accounting periods and other financial settings must be configurable for the business's jurisdiction.
9. **Offline resilience:** Essential local financial operations should continue when internet access is unavailable.
10. **Human accountability:** AI may explain, analyse and recommend, but cannot independently authorise consequential financial actions.

### **2.2 Three Finance Centre interface modes**

The Finance Centre will provide three levels of financial interaction.

| Mode         | Intended users                        | Experience                                       |
| ------------ | ------------------------------------- | ------------------------------------------------ |
| Simple       | Small-business owners and basic users | Clear income, expenses, cash and balances        |
| Professional | Bookkeepers and managers              | Detailed financial management and reports        |
| Advanced     | Accountants and finance specialists   | Full accounting controls and ledger-level detail |

These are presentation and workflow modes, not separate accounting systems.

Changing modes must not change the underlying financial records, accounting rules or permissions.

## **3. Finance Centre workspace layout**

The Finance Centre uses the existing Doku global application shell.

Its internal workspace is divided into seven regions.

| Region                  | Purpose                                   |
| ----------------------- | ----------------------------------------- |
| Finance Navigation      | Access financial functions                |
| Finance Command Bar     | Search and initiate financial actions     |
| Financial Overview      | Display key financial indicators          |
| Financial Workspace     | Show selected financial function          |
| Financial Details Panel | Inspect transactions and balances         |
| Finance Activity Centre | Show financial events and exceptions      |
| Doku Finance Assistant  | Explain and analyse financial information |

### **3.1 Finance Navigation**

Proposed navigation structure:

```
Finance Centre
│
├── Financial Overview
│
├── Accounting
│   ├── Chart of Accounts
│   ├── General Ledger
│   ├── Journal Entries
│   └── Accounting Periods
│
├── Cash Management
│   ├── Cashbook
│   ├── Cash Registers
│   ├── Bank Accounts
│   └── Cash Reconciliation
│
├── Revenue
│   ├── Sales Revenue
│   ├── Other Income
│   └── Revenue Analysis
│
├── Expenses
│   ├── Expense Register
│   ├── Expense Categories
│   └── Recurring Expenses
│
├── Receivables
│   ├── Customer Accounts
│   ├── Outstanding Invoices
│   └── Customer Payments
│
├── Payables
│   ├── Supplier Accounts
│   ├── Supplier Bills
│   └── Supplier Payments
│
├── Reconciliation
│   ├── Cash Reconciliation
│   ├── Bank Reconciliation
│   └── Transaction Matching
│
├── Budgets and Forecasts
│
├── Financial Reports
│
└── Finance Settings
```

Navigation visibility depends on the user's assigned role and access permissions.

### **3.2 Finance Command Bar**

Common actions:

- Record Income
- Record Expense
- Record Payment
- Create Invoice
- Record Supplier Bill
- Transfer Funds
- Reconcile Cash
- Search Transactions
- Generate Report

Actions should be contextual.

For example, an employee viewing a customer account may see Record Customer Payment, while a finance manager may also see Credit Adjustment and Account Review.

## **4. Financial Overview**

[Best Accounting Software for Small Business | Balnzed](https://images.openai.com/static-rsc-4/CfIHidKzKYpDl7Fk3ulktw7hc7AwyM7opRm4T_Rna3G1eQSJY-L3pirdzasaf46i-qeUGc1z2yyfki6TnUPi4OJHZJQTybiEvV69jT4yAaOaEeiHKTOh8oK31earzzfWqhJU4TynycNRKhj5opb3D8UyyrIRhlKQ6V0CtOcoJG0?purpose=inline)

[balnzed.com](https://balnzed.com/feature/dashboard?utm_source=chatgpt.com)

The Financial Overview is the Finance Centre landing page.

It should answer five important questions:

1. How much money has the business received?
2. How much has it spent?
3. What money is currently available?
4. How much do customers owe?
5. How much does the business owe suppliers and other creditors?

### **4.1 Financial KPI cards**

| KPI            | Description                                            |
| -------------- | ------------------------------------------------------ |
| Total Revenue  | Revenue recognised during the selected period          |
| Total Expenses | Expenses recognised during the selected period         |
| Net Profit     | Revenue less expenses, subject to accounting treatment |
| Cash Position  | Recorded balances across selected cash accounts        |
| Receivables    | Outstanding customer amounts                           |
| Payables       | Outstanding supplier and other payable amounts         |
| Cash Inflow    | Money received during the selected period              |
| Cash Outflow   | Money paid during the selected period                  |

Each KPI must clearly identify its reporting period and calculation basis.

For example, cash received is not necessarily the same as revenue recognised. Likewise, a purchase is not always an immediate expense: it may first become inventory or another asset.

### **4.2 Financial overview perspectives**

**Overview**

High-level financial position.

**Performance**

Revenue, expenses, profit and trends.

**Attention**

Outstanding balances, overdue obligations, unreconciled transactions and accounting exceptions.

### **4.3 Financial charts**

The overview may display:

- Revenue versus expenses.
- Cash inflow versus outflow.
- Profit trend.
- Receivables ageing.
- Payables ageing.
- Expense category distribution.

Users can select a chart period and drill down into the underlying transactions.

### **4.4 Reporting period selector**

The Finance Centre should support:

- Today.
- This week.
- This month.
- This quarter.
- This financial year.
- Previous financial year.
- Custom date range.

The business financial year must be configurable.

The system must not assume that every business uses the same financial-year start date.

## **5. Accounting Centre**

The Accounting Centre provides the formal accounting foundation behind Doku's financial management capabilities.

[9 Accounting Features Proven to Optimize Your Business](https://images.openai.com/static-rsc-4/zHwcTtb3manrDamaKvGt_HMgssoLhAyQaGofexxys2W0lOzJMfAigsLUYDJBC4IERNag4g622nDuvW-FoEww1JHE3aCjIBIF7wu5xmW_KfxfF2UtJ9ztjrpfgl9OI1UvhKDpCGeRscp3OiUcLeNpv59GxEa2z9mfT9EO7RBupHE?purpose=inline)

[softwareadvice.com](https://www.softwareadvice.com/resources/accounting-software-features-list/?utm_source=chatgpt.com)

### **5.1 Chart of Accounts**

The Chart of Accounts defines the categories used to classify financial transactions.

Doku should support the standard accounting account groups:

| Account group | Examples                                               |
| ------------- | ------------------------------------------------------ |
| Assets        | Cash, bank accounts, inventory, equipment, receivables |
| Liabilities   | Supplier payables, loans, tax liabilities              |
| Equity        | Owner capital, retained earnings                       |
| Income        | Sales revenue, service income, other income            |
| Expenses      | Rent, wages, utilities, transport, operating expenses  |

Each account should have:

- Account code.
- Account name.
- Account type.
- Parent account, where applicable.
- Description.
- Active or inactive status.
- System or user-created designation.
- Opening balance, where applicable.
- Effective date.

Doku should provide a suitable default Chart of Accounts for the selected business profile, while allowing authorised users to configure it.

System accounts used by core workflows must be protected from unsafe deletion or incompatible changes.

### **5.2 General Ledger**

The General Ledger is the authoritative record of posted accounting entries.

Users should be able to:

- Search ledger transactions.
- Filter by account.
- Filter by date.
- Filter by transaction source.
- View debit and credit amounts.
- Open the original source transaction.
- View journal references.
- Export authorised ledger reports.

Every posted transaction must preserve the relationship between its source document and the accounting entries it generated.

### **5.3 Double-entry accounting**

Doku should use double-entry accounting as its formal accounting foundation.

Every posted journal entry must balance:

\\[ \text{Total Debits} = \text{Total Credits} \\]

For example, a cash sale of K100, assuming the sale is recognised immediately and no tax or other complications apply, may produce:

| Account       | Debit    | Credit   |
| ------------- | -------- | -------- |
| Cash          | K100     | —        |
| Sales Revenue | —        | K100     |
| **Total**     | **K100** | **K100** |

The actual journal treatment must follow the configured accounting rules.

A credit sale, inventory sale, tax liability or customer deposit will require different accounting treatment.

### **5.4 Journal Entries**

The Journal Entries workspace should support:

- System-generated journal entries.
- Authorised manual journal entries.
- Draft journal entries.
- Journal review.
- Approval workflows.
- Posting.
- Reversals.
- Supporting documents.

A posted journal entry must not be silently edited or deleted.

Corrections should use controlled reversal and replacement entries or another approved accounting adjustment process.

### **5.5 Accounting periods**

The system should support configurable accounting periods:

- Open.
- Under review.
- Closed.

Closing a period should prevent unauthorised backdated changes.

Reopening a closed period must require an appropriately authorised action with an audit record.

### **5.6 Accounting integrity panel**

The Accounting Centre should include a Financial Integrity Indicator.

It may show:

- Unbalanced draft journals.
- Transactions awaiting posting.
- Unreconciled accounts.
- Missing account mappings.
- Unresolved opening balances.
- Accounting periods with outstanding exceptions.
- Failed integration events.

This indicator reflects the state of accounting checks and data completeness. It must not imply that all financial records are necessarily accurate or legally compliant.

## **6. Cash Management**

[Corte de Caja para Restaurantes | Maspedidos](https://images.openai.com/static-rsc-4/gZa1BOv12nHfatwZblNyyAx_aOW14qUZ5aGhWE-S82ivz7_Ip1WmxLTkDB8pVj2tDsWvQJeUixUXfj38dx4zIn6iAMz46WRDTQMFKEJVtUCmnh9WzOEOdNIesAW-Vr_p89kVnuETHoZhdx031h9hIF0AuJjyDwRKu7F-mlOoIFs?purpose=inline)

[maspedidos.com](https://www.maspedidos.com/funcionalidades/corte-de-caja?utm_source=chatgpt.com)

Cash Management allows businesses to track money received, held, transferred and paid out.

### **6.1 Cashbook**

The Cashbook records cash-related movements.

It should display:

| Field            | Description                                  |
| ---------------- | -------------------------------------------- |
| Transaction Date | Date of the movement                         |
| Reference        | Transaction reference                        |
| Description      | Reason for movement                          |
| Account          | Cash account involved                        |
| Money In         | Amount received                              |
| Money Out        | Amount paid                                  |
| Balance          | Calculated running balance                   |
| Source           | POS, expense, transfer or manual entry       |
| Status           | Draft, posted, reversed or other valid state |

Users should be able to filter the Cashbook by date, account, employee and transaction type.

### **6.2 Cash accounts**

A business may have multiple cash accounts, such as:

- Main cash register.
- Office cash float.
- Petty cash.
- Branch cash register.
- Other configured cash holdings.

Each account should have a clear owner, permitted users and reconciliation procedure.

### **6.3 Cash register integration**

The Finance Centre must integrate with POS cash sessions.

It should display:

- Opening cash float.
- Cash sales.
- Cash refunds.
- Cash paid in.
- Cash paid out.
- Expected closing cash.
- Actual counted cash.
- Cash variance.
- Reconciliation status.

A POS cash session should remain the operational source for register activity. Finance receives the resulting financial records through approved integration services.

### **6.4 Cash reconciliation**

The reconciliation screen should compare:

1. Expected cash balance.
2. Actual physical cash counted.
3. Difference or variance.
4. Recorded cash movements.
5. Reconciliation status.

Example:

| Item                | Amount |
| ------------------- | ------ |
| Opening float       | K200   |
| Cash sales          | K850   |
| Cash paid out       | K50    |
| Expected cash       | K1,000 |
| Actual cash counted | K980   |
| Variance            | -K20   |

The system must not automatically invent a reason for the variance.

An employee may record a reason, and an authorised manager may review or approve the resulting adjustment.

### **6.5 Bank accounts**

The system should support manually configured bank accounts.

V1 should allow authorised users to record:

- Deposits.
- Withdrawals.
- Bank charges.
- Transfers.
- Interest.
- Other bank movements.

Direct bank integrations should be treated as optional future integrations requiring provider and country-specific verification.

### **6.6 Fund transfers**

A transfer between two business-owned accounts must create corresponding entries for both accounts.

It should not be treated as new income or a new expense merely because money moved between accounts.

## **7. Revenue Management**

Revenue Management provides visibility into the income generated by business activities.

### **7.1 Revenue sources**

Doku may receive revenue information from:

- POS sales.
- Printing jobs.
- Wholesale orders.
- Service invoices.
- Other configured business activities.

The source module should provide the underlying transaction. Finance applies the appropriate accounting treatment.

### **7.2 Revenue overview**

The Revenue workspace should show:

- Revenue by day.
- Revenue by month.
- Revenue by service or product category.
- Revenue by branch, where applicable.
- Revenue by payment status.
- Revenue by customer.
- Revenue by business activity.

### **7.3 Revenue recognition**

The system must distinguish:

- Sales made.
- Invoices issued.
- Cash received.
- Customer deposits.
- Revenue recognised.
- Refunds and credit notes.

These concepts must not be combined into one misleading total.

For example, receiving an advance payment for a future printing job does not automatically mean the full amount should be recognised as earned revenue immediately.

The accounting treatment depends on the business's configured policy and applicable accounting requirements.

## **8. Expense Management**

[Dext](https://images.openai.com/static-rsc-4/nA64HfbUUHEq93bTGJQ1OJbbiha7ICxxPQmsn-AnCLJXWo9rFtM7G8eTB0ZREGVSfl-MsARdzylPmTdDI3TLV-mPRGhYqTz9uLhaLLYZ9Jc8HoLQEDKbZ3GEzFHi0nF_JK4yIWjanDQhxoNCJf65od9eXgU8whFLiXtFw1HfA4I?purpose=inline)

[johnmtaylor.co.uk](https://johnmtaylor.co.uk/services/cloud-accounting/dext?utm_source=chatgpt.com)

Expense Management allows authorised users to record, categorise, review and report business expenses.

### **8.1 Expense categories**

Suggested categories include:

- Rent.
- Electricity.
- Water.
- Internet and communications.
- Transport.
- Fuel.
- Salaries and wages.
- Repairs and maintenance.
- Office supplies.
- Printing supplies.
- Advertising.
- Professional services.
- Bank charges.
- Other operating expenses.

The business owner may configure categories.

### **8.2 New expense form**

The form should include:

| Field                 | Requirement                    |
| --------------------- | ------------------------------ |
| Expense Date          | Required                       |
| Description           | Required                       |
| Expense Category      | Required                       |
| Amount                | Required                       |
| Currency              | Business-configured            |
| Payment Method        | Required where applicable      |
| Paid From             | Relevant cash or bank account  |
| Supplier              | Optional or required by policy |
| Reference Number      | Optional                       |
| Receipt or Attachment | Optional, recommended          |
| Notes                 | Optional                       |

The form should clearly distinguish an expense that has been paid from a bill that remains outstanding.

### **8.3 Expense workflow**

Proposed workflow:

```
Expense Draft
     |
     ▼
Submitted for Review
     |
     ▼
Approval Required?
     |
     ├── Yes → Awaiting Approval
     |             |
     |             ▼
     |          Approved
     |
     └── No ───────────┐
                       ▼
                  Recorded
                       |
                       ▼
                Payment Recorded
                       |
                       ▼
                    Posted
```

Actual workflow states may vary depending on whether the expense is a paid cash expense, an unpaid bill or a reimbursable employee expense.

### **8.4 Recurring expenses**

V1 may support basic recurring expense schedules for predictable expenses.

Examples:

- Monthly rent.
- Internet subscription.
- Regular service charges.

A recurring schedule should generate a draft or pending expense for review rather than silently authorise payments.

### **8.5 Expense approval**

Businesses should be able to configure approval limits.

For example:

- Small expenses may be recorded by authorised employees.
- Larger expenses require manager approval.
- High-value expenses require owner approval.

Approval thresholds are configurable, not hardcoded.

## **9. Receivables and Customer Accounts**

[Accounts Receivable Dashboard - Microsoft Fabric Community](https://images.openai.com/static-rsc-4/kINeumzh09GurC1Lyeu-QAwZGYunQcyUqGBVwjTYHUTorWkd1uH14Wo9VQd2uyAsXvixEJFbZxX1LHbH9AeT5BhaLmq1AiDGS5f7IMzbrmtvEpCyKOaFekgOcnyI2ERfEbHTMBLCmFlWe1nOVpt7GyyK7fUTt786fs5r2RkBNf8?purpose=inline)

[community.powerbi.com](https://community.powerbi.com/t5/Data-Stories-Gallery/Accounts-Receivable-Dashboard/m-p/2530321?utm_source=chatgpt.com)

Receivables tracks money owed to the business by customers.

### **9.1 Customer accounts**

Each customer account should show:

- Customer identity.
- Credit limit, if configured.
- Current balance.
- Outstanding invoices.
- Overdue invoices.
- Payment history.
- Credit notes and adjustments.
- Account status.

The Customer Centre remains the authoritative owner of customer identity and contact information.

Finance owns the financial account balances and related accounting records.

### **9.2 Customer invoices**

The system should support invoices generated from authorised sales and service workflows.

Invoice information:

- Invoice number.
- Customer.
- Invoice date.
- Due date.
- Items or services.
- Quantity.
- Unit prices.
- Discounts.
- Applicable tax.
- Total amount.
- Amount paid.
- Outstanding balance.
- Invoice status.

### **9.3 Receivables ageing**

The workspace should group outstanding invoices into configurable ageing periods.

A typical view may include:

| Age          | Meaning                   |
| ------------ | ------------------------- |
| Current      | Not yet overdue           |
| 1–30 days    | Up to 30 days overdue     |
| 31–60 days   | 31 to 60 days overdue     |
| 61–90 days   | 61 to 90 days overdue     |
| Over 90 days | More than 90 days overdue |

Ageing is calculated from the configured due-date and reporting rules.

### **9.4 Customer payments**

Employees with appropriate permissions can record:

- Full payments.
- Partial payments.
- Allocations to invoices.
- Unallocated customer payments.
- Refunds or credit adjustments through authorised workflows.

The system must preserve the relationship between payments and the invoices they settle.

### **9.5 Credit management**

Doku may support:

- Customer credit limits.
- Credit approval.
- Overdue account alerts.
- Credit account suspension recommendations.
- Customer payment history.

The system should not automatically grant or increase customer credit limits through AI recommendations.

## **10. Payables and Supplier Accounts**

[How to Inquire About a Payment Order in Saudi Arabia  | Wafeq](https://images.openai.com/static-rsc-4/5qQVaUtTLdGisu26rbSvlHkqh4GeWDOgVBamLWYGrd_kRq08tOls9pCzGMzI0h13wdInJpvZ0uUf5z9oimCX1xEGWUt9ocbbO8DTW0WCIMDovAJRBWFQeHnYKMbfStNxSuwYIxJcRZFV6sC2D8RDmYutUbvtJQhFVqVD6bNVNX4?purpose=inline)

[wafeq.com](https://www.wafeq.com/en/business-hub/for-business/payment-order-inquiry?utm_source=chatgpt.com)

Payables tracks money the business owes to suppliers and other creditors.

### **10.1 Supplier account overview**

Each supplier account should display:

- Supplier identity.
- Outstanding balance.
- Bills received.
- Payment history.
- Due dates.
- Credit terms.
- Purchase history.
- Disputes or unresolved invoice differences.

### **10.2 Supplier bills**

A supplier bill may originate from Procurement or be entered by an authorised finance employee.

Information includes:

- Supplier.
- Supplier invoice number.
- Invoice date.
- Due date.
- Items or services purchased.
- Amounts.
- Taxes, where applicable.
- Supporting documents.
- Purchase order reference.
- Goods received reference.

### **10.3 Three-way matching**

For supported purchasing workflows, Doku should provide a matching process between:

1. Purchase order.
2. Goods received record.
3. Supplier invoice.

This helps identify:

- Items invoiced but not received.
- Items received but not invoiced.
- Quantity differences.
- Price differences.
- Duplicate supplier invoices.

V1 should implement basic matching and exception reporting rather than a highly complex enterprise procurement approval engine.

### **10.4 Supplier payments**

The system should support:

- Full payment.
- Partial payment.
- Payment allocation.
- Payment references.
- Payment dates.
- Payment methods.
- Supporting evidence.

Payments should be recorded through the authoritative Finance and Cash Management workflows.

### **10.5 Payables ageing**

The Payables workspace should identify:

- Bills due soon.
- Overdue bills.
- Disputed bills.
- Partially paid bills.
- Unpaid bills.

Doku may recommend a payment schedule based on cash availability and due dates, but actual payment authorisation remains with the business.

## **11. Reconciliation Centre**

[Pegasus Opera Automation Apps - Bank Rec, Invoicing, Dashboards | Crakd.ai](https://images.openai.com/static-rsc-4/5XFZIuAXYGSW1myOPDKuZoh5Llc5dY_hGX0v5HiqVFC7HLccNHxSF89QcQlQBWgrdDFzAy2rTvP0BcXypyCc9l4LRCyQJV9Msss6TsE-bIdFAU_OyMGVVQ5XqbfX79gyv9jUSu8m9fbnDQVggr5Q_qz11NaNAhKIPEVbxvQtuU0?purpose=inline)

[crakd.ai](https://crakd.ai/?utm_source=chatgpt.com)

The Reconciliation Centre helps users verify that Doku's recorded financial movements agree with available external or physical records.

### **11.1 Reconciliation types**

- Cash register reconciliation.
- Petty cash reconciliation.
- Bank reconciliation.
- Customer payment reconciliation.
- Supplier payment reconciliation.
- Other configured account reconciliations.

### **11.2 Bank reconciliation workflow**

The V1 bank reconciliation process should support:

1. Select a bank account.
2. Enter the statement period.
3. Import a supported bank statement file or enter statement transactions manually.
4. Match statement transactions with Doku records.
5. Identify unmatched transactions.
6. Review differences.
7. Record authorised adjustments.
8. Complete reconciliation.

Statement import formats should be configurable where practical. Doku must not assume every bank provides the same file structure.

### **11.3 Transaction matching**

The matching interface should show two sides.

| Doku records  | Bank statement      |
| ------------- | ------------------- |
| Recorded date | Statement date      |
| Reference     | Statement reference |
| Description   | Bank description    |
| Amount        | Amount              |
| Status        | Matching status     |

Doku may suggest matches based on amount, date and reference.

Users must review uncertain matches before confirming them.

### **11.4 Reconciliation exceptions**

Possible exceptions include:

- Missing bank transaction.
- Duplicate transaction.
- Incorrect amount.
- Incorrect date.
- Unrecorded bank fee.
- Unidentified deposit.
- Outstanding payment.
- Timing difference.

Adjustments must be recorded through authorised accounting workflows, not by silently modifying original records.

### **11.5 Reconciliation completion**

A reconciliation should preserve:

- Account.
- Period.
- Statement reference.
- Opening balance.
- Closing balance.
- Matched transactions.
- Unmatched transactions.
- Adjustments.
- Employee responsible.
- Completion timestamp.
- Review and approval history.

## **12. Budgets and Forecasts**

[Discover the features of our cash flow management tool | Agicap](https://images.openai.com/static-rsc-4/T1w-W_x7fXJuzwN06TUVis9W2wNNMqDrtc-s-gx7wXvGaK6SUIJ1imsDwvIBxRuivMsSZokQ9HlGQQbas2iG4W9_Sx8L7vdWvfKfmL0L7rX1jN-AR2Wl7XVcgAdvKVpMpBfh7ZoCuYGo7wI9rLJ97Ie89SdEVk9308D0lp4v614?purpose=inline)

[agicap.com](https://agicap.com/en/features/?utm_source=chatgpt.com)

Budgets and Forecasts help business owners plan future financial activity.

### **12.1 Budget creation**

A budget may be created for:

- The entire business.
- A branch.
- A department.
- A project.
- A selected expense or revenue category.

The budget form should include:

- Budget name.
- Reporting period.
- Start and end dates.
- Budget categories.
- Planned income.
- Planned expenses.
- Expected cash movements.
- Notes.
- Responsible manager.

### **12.2 Budget monitoring**

The Finance Centre should compare:

- Budgeted amount.
- Actual recorded amount.
- Difference.
- Percentage variance.
- Remaining budget.

For example:

| Expense category | Budget | Actual | Variance |
| ---------------- | ------ | ------ | -------- |
| Rent             | K1,000 | K1,000 | K0       |
| Electricity      | K300   | K350   | -K50     |
| Transport        | K500   | K420   | K80      |

The interface must define whether a positive or negative variance is favourable for each category.

### **12.3 Cash-flow forecasting**

Doku may estimate future cash positions using:

- Current cash balances.
- Expected customer payments.
- Known supplier obligations.
- Recurring expenses.
- Planned purchases.
- Historical patterns, where suitable.

Forecasts must be visibly labelled as estimates.

Users should be able to inspect the assumptions behind a forecast.

### **12.4 Scenario planning**

Future releases may support scenarios such as:

- What happens if sales decrease?
- What happens if rent increases?
- Can the business afford another employee?
- Can the business purchase new equipment?
- What happens if customers pay late?

For V1, basic manual scenario calculations are more important than advanced predictive modelling.

## **13. Financial Reports**

[Download Wave for Android, iOS and Web App | Gizmodo](https://images.openai.com/static-rsc-4/TEHUeSp8t3vlOjyhwJzm4tJffQElsok6IJTZ_P1nZB94SV6-FqT3YZDq3PZeTV254VXaeGrr6m0AZhZ84L6WrRiYLOW1755WCM4K9PW4BCz_bgaxyOCvFOeAD9i6ejwMm55CyP7v2A5dTktNb89qjobYS2RIcB51YfmhaBrW2rU?purpose=inline)

[gizmodo.com](https://gizmodo.com/download/wave?utm_source=chatgpt.com)

The Financial Reports workspace provides structured reports for business owners, managers and authorised finance users.

### **13.1 V1 reports**

| Report                | Purpose                                         |
| --------------------- | ----------------------------------------------- |
| Income Statement      | Shows income, expenses and profit or loss       |
| Balance Sheet         | Shows assets, liabilities and equity            |
| Cash Flow Report      | Shows cash inflows and outflows                 |
| Cashbook Report       | Shows cash account movements                    |
| Sales Summary         | Summarises sales activity                       |
| Expense Report        | Analyses business expenses                      |
| Receivables Report    | Shows outstanding customer amounts              |
| Payables Report       | Shows outstanding supplier obligations          |
| Trial Balance         | Summarises ledger balances                      |
| General Ledger Report | Displays account transactions                   |
| Tax Summary           | Displays configured tax-related figures         |
| Reconciliation Report | Shows completed and outstanding reconciliations |

The availability and exact presentation of tax reports depend on the jurisdiction and the business's verified configuration.

### **13.2 Report Studio**

The Finance Centre should integrate with Doku's broader Report Studio.

V1 report customisation should support:

- Date range.
- Account selection.
- Transaction source.
- Customer or supplier.
- Branch or department, where configured.
- Grouping and sorting.
- Basic column selection.

### **13.3 Export and printing**

Reports should support appropriate export formats:

- PDF.
- CSV.
- XLSX.

Users may print reports or save them to approved business folders.

Sensitive reports must follow permission and export policies.

### **13.4 Report evidence**

Every report should show:

- Report title.
- Reporting period.
- Business or branch context.
- Currency.
- Generation date.
- Data status.
- Relevant calculation basis.
- Whether figures are draft, posted or reconciled.

A report must not mix unposted drafts with posted financial results without clearly identifying the difference.

## **14. Doku Finance Assistant**

The Finance Assistant connects the Finance Centre to Doku's Intelligence Platform.

Its purpose is to make financial information easier to understand and help business owners make better decisions.

### **14.1 V1 assistant capabilities**

The assistant may:

- Explain financial terms.
- Summarise financial reports.
- Explain income and expense movements.
- Identify unusual expense changes.
- Explain customer outstanding balances.
- Summarise supplier obligations.
- Identify unreconciled transactions.
- Explain cash-flow forecasts.
- Compare current and previous periods.
- Suggest questions for financial review.
- Explain the source of financial figures.

### **14.2 Example interactions**

**Business owner:**

"How much did my business earn this month?"

**Doku:**

Displays the recognised revenue figure, selected reporting period and source transactions.

**Business owner:**

"Why did my expenses increase?"

**Doku:**

Identifies categories that increased and shows the relevant transactions and comparison period.

**Business owner:**

"Which customers owe us money?"

**Doku:**

Displays authorised customer receivables, including overdue balances and invoice references.

**Business owner:**

"Can I afford to buy another printer?"

**Doku:**

Analyses available cash, outstanding obligations and configured financial assumptions, then presents an estimate and its limitations.

### **14.3 Financial AI safety rules**

The Finance Assistant must not:

- Invent financial figures.
- Alter accounting calculations.
- Silently create journal entries.
- Approve its own suggested payments.
- Change customer credit limits without authority.
- Hide financial exceptions.
- Treat forecasts as actual results.
- Claim that a business is profitable based on incomplete records.

AI explanations must be linked to the relevant reports, transactions or calculation evidence.

### **14.4 Consequential actions**

If the assistant recommends a financial action, it must pass through the ordinary workflow.

For example:

```
AI Recommendation
       |
       ▼
Proposed Financial Action
       |
       ▼
Authority Check
       |
       ▼
Human Approval, if required
       |
       ▼
Finance Service Execution
       |
       ▼
Audit Record
```

The AI model is never the financial authority.

## **15. Financial Settings**

Finance Settings control the business's accounting configuration.

### **15.1 General settings**

- Business currency.
- Financial year.
- Accounting method and policies.
- Reporting periods.
- Decimal precision.
- Number formatting.
- Date formatting.
- Default accounts.
- Default payment methods.

### **15.2 Tax configuration**

Tax configuration must be jurisdiction-aware.

It may include:

- Applicable tax types.
- Tax rates.
- Effective dates.
- Tax-inclusive or tax-exclusive pricing.
- Tax account mappings.
- Tax reporting periods.
- Tax registration details, where relevant.

**PNG implementation requirement:** Papua New Guinea-specific tax rules and business obligations must be verified against current official IRC guidance and other applicable authorities before production deployment. Doku must not assume tax rates, thresholds, exemptions or filing obligations.

The system should allow the business to operate with a verified configuration and should clearly identify when required tax configuration is incomplete.

### **15.3 Accounting configuration**

Authorised users may configure:

- Chart of Accounts.
- Journal numbering.
- Invoice numbering.
- Payment references.
- Account mappings.
- Approval limits.
- Period closing rules.
- Default transaction treatment.

### **15.4 Audit and access**

Finance Settings must be restricted to authorised roles.

Changes to critical financial configuration should require:

- Authorisation.
- Confirmation.
- Effective date.
- Reason or change description.
- Audit record.

## **16. Financial Transaction Details Workspace**

Every important financial transaction should have a dedicated details view.

### **16.1 Transaction tabs**

| Tab         | Contents                                             |
| ----------- | ---------------------------------------------------- |
| Overview    | Amount, date, description and status                 |
| Source      | Original POS, printing, procurement or manual record |
| Accounting  | Related journal entries and account postings         |
| Payments    | Payment history and allocations                      |
| Attachments | Receipts, invoices and supporting documents          |
| Approvals   | Approval and review history                          |
| Activity    | Complete transaction timeline                        |

### **16.2 Transaction traceability**

Users should be able to follow a financial record back to its originating business activity.

For example:

```
Finance Ledger Entry
       |
       ▼
POS Sales Transaction
       |
       ▼
Customer Receipt
       |
       ▼
Original Products Sold
       |
       ▼
Inventory Movements
```

The exact relationship varies by transaction type.

A financial summary should never become an isolated number that cannot be investigated.

## **17. Roles and Permissions**

Finance Centre permissions must be managed by Doku's central Identity and Authority services.

### **17.1 Suggested role templates**

| Role            | Responsibilities                                       |
| --------------- | ------------------------------------------------------ |
| Business Owner  | Overall financial authority                            |
| Finance Manager | Financial oversight and approvals                      |
| Accountant      | Accounting and financial reporting                     |
| Bookkeeper      | Daily financial records                                |
| Cashier         | Authorised payments and cash operations                |
| Branch Manager  | Branch financial oversight                             |
| Auditor         | Read-only financial inspection                         |
| Employee        | Limited expense submission or relevant financial tasks |

These are role templates, not fixed organisational positions.

An employee may hold more than one role.

### **17.2 Permission matrix**

| Action                                    | Cashier | Bookkeeper | Accountant | Finance Manager | Owner |
| ----------------------------------------- | ------- | ---------- | ---------- | --------------- | ----- |
| View permitted financial overview         | Yes     | Yes        | Yes        | Yes             | Yes   |
| Record permitted cash movement            | Limited | Yes        | Yes        | Yes             | Yes   |
| Record expense                            | Limited | Yes        | Yes        | Yes             | Yes   |
| Approve expenses                          | No      | Limited    | Limited    | Yes             | Yes   |
| View ledger                               | No      | Limited    | Yes        | Yes             | Yes   |
| Create journal draft                      | No      | Limited    | Yes        | Yes             | Yes   |
| Post journal                              | No      | No         | Limited    | Yes             | Yes   |
| Reconcile cash                            | Limited | Yes        | Yes        | Yes             | Yes   |
| Reconcile bank                            | No      | Limited    | Yes        | Yes             | Yes   |
| Close accounting period                   | No      | No         | Limited    | Yes             | Yes   |
| Change accounting configuration           | No      | No         | Limited    | Limited         | Yes   |
| Approve exceptional financial adjustments | No      | No         | Limited    | Yes             | Yes   |

The backend must enforce actual permissions and approval limits.

The UI must not treat hiding a button as a security control.

## **18. Integration with Other Doku Centres**

Finance Centre is a central financial service consumer and coordinator.

It must not become a collection of independent duplicate financial ledgers.

### **18.1 POS Terminal**

Receives or accesses:

- Sales transactions.
- Payment transactions.
- Refunds.
- Cash session results.
- Receipt references.

### **18.2 Inventory Centre**

Receives or accesses:

- Inventory valuation-related events.
- Stock adjustments with financial impact.
- Goods received information.
- Cost information, where supported.
- Stock-related financial exceptions.

Inventory quantities remain authoritative in Inventory.

Accounting valuation and financial postings remain governed by Finance.

### **18.3 Printing Centre**

Receives or accesses:

- Printing service revenue.
- Job quotations and invoices.
- Customer payments.
- Reprint-related financial adjustments.
- Production cost information, where supported.

### **18.4 Procurement Centre**

Receives or accesses:

- Purchase orders.
- Goods received records.
- Supplier invoices.
- Supplier bills.
- Payment obligations.
- Purchase-related accounting events.

### **18.5 Customer Centre**

Receives or accesses:

- Customer account references.
- Receivable balances.
- Invoice status.
- Payment history.
- Credit status, where permitted.

### **18.6 Business Intelligence Centre**

Finance provides approved financial datasets for:

- Business performance analysis.
- Profitability analysis.
- Cash-flow intelligence.
- Financial trends.
- Forecasting.
- Financial risk analysis.

BI must respect financial permissions and data isolation.

### **18.7 Command Centre**

The Command Centre receives relevant financial summaries:

- Revenue.
- Expenses.
- Profit indicators.
- Cash position.
- Receivables.
- Payables.
- Financial alerts.
- Reconciliation status.

All displayed values should retain reporting-period and source context.

## **19. Proposed Finance API Architecture**

The Finance Centre communicates with Django REST Framework through versioned APIs.

The following are proposed endpoint names, not existing implemented endpoints.

### **19.1 Financial overview**

```
GET /api/v1/finance/overview/
GET /api/v1/finance/overview/performance/
GET /api/v1/finance/overview/attention/
```

### **19.2 Chart of Accounts and ledger**

```
GET  /api/v1/finance/accounts/
POST /api/v1/finance/accounts/
GET  /api/v1/finance/accounts/{account_id}/
PATCH /api/v1/finance/accounts/{account_id}/

GET  /api/v1/finance/ledger/
GET  /api/v1/finance/ledger/{entry_id}/

GET  /api/v1/finance/journals/
POST /api/v1/finance/journals/
POST /api/v1/finance/journals/{journal_id}/submit/
POST /api/v1/finance/journals/{journal_id}/approve/
POST /api/v1/finance/journals/{journal_id}/post/
POST /api/v1/finance/journals/{journal_id}/reverse/
```

### **19.3 Cash management**

```
GET  /api/v1/finance/cash-accounts/
GET  /api/v1/finance/cashbook/
POST /api/v1/finance/cashbook/transactions/

POST /api/v1/finance/cash-transfers/
GET  /api/v1/finance/cash-reconciliations/
POST /api/v1/finance/cash-reconciliations/
POST /api/v1/finance/cash-reconciliations/{id}/complete/
```

### **19.4 Revenue and expenses**

```
GET  /api/v1/finance/revenue/
GET  /api/v1/finance/expenses/
POST /api/v1/finance/expenses/
GET  /api/v1/finance/expenses/{expense_id}/
POST /api/v1/finance/expenses/{expense_id}/submit/
POST /api/v1/finance/expenses/{expense_id}/approve/
POST /api/v1/finance/expenses/{expense_id}/reject/
```

### **19.5 Receivables and payables**

```
GET  /api/v1/finance/receivables/
GET  /api/v1/finance/receivables/{customer_id}/
GET  /api/v1/finance/payables/
GET  /api/v1/finance/payables/{supplier_id}/

GET  /api/v1/finance/invoices/
POST /api/v1/finance/invoices/
GET  /api/v1/finance/invoices/{invoice_id}/

POST /api/v1/finance/customer-payments/
POST /api/v1/finance/supplier-payments/
POST /api/v1/finance/payment-allocations/
```

### **19.6 Reconciliation**

```
GET  /api/v1/finance/reconciliations/
POST /api/v1/finance/reconciliations/
POST /api/v1/finance/reconciliations/{id}/import-statement/
POST /api/v1/finance/reconciliations/{id}/match/
POST /api/v1/finance/reconciliations/{id}/complete/
```

### **19.7 Budgets and reports**

```
GET  /api/v1/finance/budgets/
POST /api/v1/finance/budgets/
GET  /api/v1/finance/budgets/{budget_id}/

GET  /api/v1/finance/reports/
POST /api/v1/finance/reports/generate/
GET  /api/v1/finance/reports/{report_id}/
```

### **19.8 API requirements**

All financial state-changing endpoints must enforce:

- Authentication and business context.
- Role and permission checks.
- Approval limits.
- Financial validation.
- Accounting-period restrictions.
- Audit records.
- Idempotency for duplicate-sensitive requests.
- Transactional consistency.
- Explicit currency and monetary precision.
- Appropriate error handling.

The API must not permit a desktop client or AI agent to bypass financial business rules.

## **20. KivyMD UI Component Architecture**

The Finance Centre should reuse the established Doku V1 desktop application architecture.

### **20.1 Proposed package structure**

```
doku/
└── components/
    └── finance_centre/
        ├── __init__.py
        ├── manifest.json
        ├── component.py
        ├── routes.py
        ├── permissions.py
        │
        ├── screens/
        │   ├── finance_overview.py
        │   ├── chart_of_accounts.py
        │   ├── general_ledger.py
        │   ├── journal_entries.py
        │   ├── cash_management.py
        │   ├── cash_reconciliation.py
        │   ├── revenue_management.py
        │   ├── expense_management.py
        │   ├── receivables.py
        │   ├── payables.py
        │   ├── bank_reconciliation.py
        │   ├── budgets.py
        │   ├── financial_reports.py
        │   └── finance_settings.py
        │
        ├── widgets/
        │   ├── financial_kpi_card.py
        │   ├── financial_chart.py
        │   ├── account_tree.py
        │   ├── transaction_table.py
        │   ├── journal_editor.py
        │   ├── cashbook_table.py
        │   ├── payment_status.py
        │   ├── invoice_summary.py
        │   ├── reconciliation_matcher.py
        │   ├── approval_panel.py
        │   ├── financial_integrity_indicator.py
        │   └── transaction_timeline.py
        │
        ├── forms/
        │   ├── expense_form.py
        │   ├── income_form.py
        │   ├── payment_form.py
        │   ├── journal_form.py
        │   ├── invoice_form.py
        │   ├── supplier_bill_form.py
        │   ├── transfer_form.py
        │   └── budget_form.py
        │
        ├── services/
        │   ├── finance_api.py
        │   ├── accounting_service.py
        │   ├── cash_service.py
        │   ├── receivables_service.py
        │   ├── payables_service.py
        │   ├── reconciliation_service.py
        │   └── reporting_service.py
        │
        ├── models/
        │   ├── account_view_model.py
        │   ├── transaction_view_model.py
        │   ├── journal_view_model.py
        │   └── financial_summary_view_model.py
        │
        ├── state/
        │   ├── finance_state.py
        │   └── reporting_state.py
        │
        ├── assets/
        │   └── icons/
        │
        └── tests/
            ├── test_finance_overview.py
            ├── test_expense_forms.py
            ├── test_journal_ui.py
            ├── test_permissions.py
            └── test_reconciliation_ui.py
```

This is a proposed component structure. It must be reconciled with the established Doku V1 project architecture before implementation.

### **20.2 UI implementation rules**

- Reuse the global Doku design system.
- Use shared customer, supplier, payment and approval components.
- Keep financial calculations on the backend.
- Never calculate official ledger balances using UI-only logic.
- Use decimal-safe monetary representations.
- Avoid binary floating-point calculations for financial values.
- Provide loading, offline, validation and error states.
- Clearly distinguish drafts from posted transactions.
- Display currency alongside financial values.
- Prevent accidental duplicate submissions.
- Require confirmation for consequential financial operations.

### **20.3 Workspace Manager integration**

The Finance Centre should support detachable and movable components.

Example workspace:

[Cheif Financial Officers | SmartLedger.AI](https://images.openai.com/static-rsc-4/CehILEvDA-AuR4WEeWvg1QF3Byv1vau6314et7sE1b3iSTika8lRqBlkQb_jejbFzRUy2KOTVew2mqb5OVCkP4kZgGocWh8UGWOoTSIv8STmvmiZp5U6smjYZtCGxMWjaU31tL4-x2o9suNPCj3MyvBAGEvqhXr2Ym-RHd268kI?purpose=inline)

[smartledger.ai](https://www.smartledger.ai/user-by-roles/cfo-cheif-financial-officers?utm_source=chatgpt.com)

A finance manager might arrange:

- Financial Overview on the main monitor.
- General Ledger on a second monitor.
- Reconciliation panel in a detachable window.
- Doku Finance Assistant in a side panel.

All detached components must continue to respect the same identity, permissions and business context.

## **21. Financial Integrity and Security Requirements**

Financial records are among the most sensitive business records in Doku.

The Finance Centre must follow the wider Doku Security and Privacy Architecture.

### **21.1 Financial record protection**

- Posted accounting records cannot be silently deleted.
- Corrections must use controlled adjustment or reversal processes.
- Original transaction references must be preserved.
- Financial approvals must identify the approving person.
- Changes to financial settings must be audited.
- Sensitive reports must follow access permissions.
- Exports must be governed by data access policies.

### **21.2 Accounting accuracy**

All financial calculations must use deterministic, testable business logic.

The system must handle:

- Monetary precision.
- Rounding rules.
- Currency configuration.
- Debit and credit balancing.
- Tax calculations.
- Partial payments.
- Refunds and credit notes.
- Account allocations.
- Period restrictions.

The financial backend must be the authoritative source of calculated totals and posted balances.

### **21.3 Data ownership**

Each business owns its private financial records.

Doku Prime must not receive unrestricted access to these records.

Where cloud intelligence is needed, data must pass through the established Privacy Gateway and applicable permissions.

### **21.4 Audit records**

Important events include:

- Financial transaction creation.
- Journal submission and posting.
- Payment recording.
- Expense approval.
- Supplier payment approval.
- Customer credit changes.
- Reconciliation completion.
- Period closing.
- Financial configuration changes.

### **21.5 Backup and recovery**

Finance data must be included in the Doku backup and recovery architecture.

Recovery testing must verify that financial records, related transaction references, supporting documents and audit history remain consistent.

## **22. Offline and Synchronisation Behaviour**

The initial Doku V1 Finance Centre should operate within the local Doku installation.

### **22.1 Local operation**

The following should work locally:

- Financial overview.
- Cashbook.
- Local POS financial events.
- Expense recording.
- Customer receivables.
- Supplier payables.
- Journal processing.
- Local reports.
- Local reconciliation records.

External bank connections and other third-party services may require internet access.

### **22.2 Future multi-device synchronisation**

When networked or cloud deployments are introduced, Doku must handle:

- Duplicate transaction submissions.
- Conflicting updates.
- Offline-created financial records.
- Delayed approvals.
- Reconciliation conflicts.
- Accounting-period closure during synchronisation.

Financial conflicts must never be resolved by silently overwriting posted records.

### **22.3 Synchronisation rule**

Financial transactions should use durable identifiers, idempotency and explicit posting rules.

A transaction received twice must not result in duplicate financial postings.

## **23. V1 Implementation Scope**

The Finance Centre must provide a practical financial foundation for the initial Stationery & Printing business profile.

### **23.1 Included in proposed V1**

V1 scope

| Feature             | V1 implementation                                     |
| ------------------- | ----------------------------------------------------- |
| Financial Overview  | Revenue, expenses, cash, receivables and payables     |
| Chart of Accounts   | Configurable basic account structure                  |
| General Ledger      | View posted transactions                              |
| Journal Entries     | Basic system-generated and authorised manual journals |
| Cashbook            | Cash inflows and outflows                             |
| Cash Accounts       | Multiple configured local cash accounts               |
| POS Integration     | Sales, payments, refunds and cash sessions            |
| Expense Management  | Create, categorise and record expenses                |
| Expense Approval    | Basic configurable approval rules                     |
| Receivables         | Customer balances and outstanding invoices            |
| Payables            | Supplier balances and outstanding bills               |
| Customer Payments   | Full and partial payments                             |
| Supplier Payments   | Full and partial payments                             |
| Cash Reconciliation | Expected versus actual cash                           |
| Bank Reconciliation | Manual entry and supported statement import           |
| Financial Reports   | Core financial statements and summaries               |
| Accounting Periods  | Basic open and closed periods                         |
| Audit               | Financial activity and approval history               |
| Backup              | Financial records and supporting documents            |
| Permissions         | Role-based access and approval limits                 |

### **23.2 Future releases**

Deferred capabilities

- Advanced multi-currency consolidation.
- Automated bank-feed integrations.
- Advanced tax filing integrations.
- Payroll processing.
- Advanced asset depreciation.
- Complex inventory valuation methods.
- Enterprise consolidation.
- Multi-company financial consolidation.
- Advanced financial modelling.
- Automated financing applications.
- Advanced fraud detection.
- Predictive financial risk models.
- Advanced cash-flow optimisation.
- External accountant collaboration portals.
- Automated regulatory submissions.

These capabilities may be introduced later through appropriately governed modules and integrations.

### **23.3 Important V1 boundary**

Doku should not claim to be a complete jurisdiction-specific accounting or tax compliance product until the relevant requirements have been researched, implemented and independently tested.

The initial Finance Centre should establish a reliable accounting foundation and deliver the core records, controls and reports needed by the pilot business.

## **24. Acceptance Criteria**

The Finance Centre V1 is ready for release when the following requirements are satisfied.

### **24.1 Financial overview**

- Users can view financial summaries for selected periods.
- Revenue and cash received are distinguished.
- Expenses and cash paid are distinguished.
- Receivables and payables are displayed.
- KPI figures can be traced to underlying records.

### **24.2 Accounting**

- A configurable Chart of Accounts is available.
- Posted journal entries balance.
- General Ledger entries can be inspected.
- Draft and posted records are distinguished.
- Posted transactions cannot be silently edited or deleted.
- Reversals preserve original references.
- Accounting-period controls work correctly.

### **24.3 Cash management**

- Cashbook transactions can be recorded.
- Cash accounts can be configured.
- POS cash sessions integrate correctly.
- Cash reconciliation calculates differences correctly.
- Cash transfers do not create artificial income or expenses.

### **24.4 Expenses and revenue**

- Expenses can be recorded and categorised.
- Supporting documents can be attached.
- Approval rules are enforced.
- Revenue is linked to source transactions.
- Refunds and adjustments are correctly represented.

### **24.5 Receivables and payables**

- Customer balances are correctly calculated.
- Supplier balances are correctly calculated.
- Partial payments are supported.
- Payment allocations are traceable.
- Outstanding and overdue amounts are distinguished.
- Duplicate payments are prevented.

### **24.6 Reconciliation and reports**

- Cash reconciliation works.
- Supported bank statement imports can be processed.
- Matched and unmatched transactions are distinguishable.
- Core financial reports can be generated.
- Report periods and calculation basis are displayed.
- Exported reports respect permissions.

### **24.7 Security and reliability**

- Backend permissions are enforced.
- Approval limits are enforced.
- Critical actions are audited.
- Financial values use safe monetary precision.
- Duplicate financial submissions are prevented.
- Backup and recovery preserve financial integrity.
- Offline financial workflows are tested.
- Financial records remain traceable across integrated Doku modules.

## **25. Proposed Design Decisions Register**

The following decisions are proposals and have not yet been formally accepted.

| ID      | Proposed decision                                                                                                   |
| ------- | ------------------------------------------------------------------------------------------------------------------- |
| FIN-001 | Finance Centre is the central financial management workspace in Doku.                                               |
| FIN-002 | Doku uses double-entry accounting as its formal accounting foundation.                                              |
| FIN-003 | Finance Centre supports Simple, Professional and Advanced interface modes.                                          |
| FIN-004 | All official financial calculations are performed by authoritative backend services.                                |
| FIN-005 | The Chart of Accounts is configurable and supports business-profile defaults.                                       |
| FIN-006 | Posted accounting records cannot be silently edited or deleted.                                                     |
| FIN-007 | Financial corrections use controlled reversals or adjustment entries.                                               |
| FIN-008 | Revenue, cash received, invoices and customer deposits are distinguished.                                           |
| FIN-009 | Expense recording supports approval workflows and supporting documents.                                             |
| FIN-010 | Customer receivables and supplier payables are managed through Finance.                                             |
| FIN-011 | Cash and bank reconciliation are provided through a dedicated workspace.                                            |
| FIN-012 | Budgets and forecasts are separate from actual posted financial results.                                            |
| FIN-013 | Financial reports provide traceability to source records.                                                           |
| FIN-014 | AI may explain and recommend but cannot independently authorise consequential financial actions.                    |
| FIN-015 | Finance integrates with POS, Inventory, Printing, Procurement and Customer Centre through approved APIs and events. |
| FIN-016 | Finance Centre uses the central Identity, Authority and Trust services.                                             |
| FIN-017 | Local financial workflows remain available during internet outages.                                                 |
| FIN-018 | Country-specific tax and accounting requirements must be verified before production deployment.                     |
| FIN-019 | Financial records and supporting evidence are protected under Doku's privacy and backup architecture.               |
| FIN-020 | V1 prioritises reliable core financial management over advanced enterprise financial automation.                    |

## **26. Final Design Position**

The Doku Finance Centre is more than an income-and-expense dashboard.

It is the financial foundation that connects all Doku business activities.

The POS Terminal records sales. Inventory manages stock. Printing Centre manages production. Procurement manages purchases. Customer Centre manages customer relationships.

**Finance Centre makes the financial consequences of those activities understandable, accountable and traceable.**

## **Doku Finance Centre — Financial lifecycle**

**Business Transactions**

Sales · Purchases · Printing · Expenses · Payments

**Accounting Engine**

Accounts · Journals · Double-entry · Posting

**Cash Management**

Cash · Bank · Reconciliation

**Accounts**

Receivables · Payables

**Financial Intelligence**

Budgets · Forecasts · Analysis

**Financial Reporting**

Statements · Reports · Audit

The central objective is to give a small business the financial discipline and visibility needed to operate confidently and grow sustainably.

**End of specification.**

**Next UI specification in the sequence:** `DOKU_V1_CUSTOMER_CENTRE_UI_SPECIFICATION.md` — covering customer profiles, customer relationships, account history, customer credit, communication, service history and customer intelligence.