# **DOKU V1 CUSTOMER CENTRE UI SPECIFICATION**

**Suggested filename:** `DOKU_V1_CUSTOMER_CENTRE_UI_SPECIFICATION.md`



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

The Doku Customer Centre is the central workspace for managing customer relationships, customer information, purchasing history, service interactions, account activity and customer-related business intelligence.

It provides a unified customer experience across all Doku business functions.

A customer should not need separate profiles for purchasing stationery, ordering printing services, requesting graphic design, making payments or placing wholesale orders.

Instead, Doku maintains one customer identity with relevant business relationships and activity connected to that identity.

For example, a customer may:

- Purchase stationery through POS.
- Submit documents for printing.
- Request graphic design services.
- Place a bulk order.
- Purchase products on credit.
- Make partial payments.
- Request a refund.
- Contact the business with a complaint.
- Return later for another service.

The Customer Centre should bring these interactions together into one coherent customer record.

**Core principle:** One customer identity, a unified customer history and appropriately separated business records.

The Customer Centre does not replace POS, Finance, Inventory, Printing or Order Management. It provides the customer relationship layer connecting those functions.

## **2. Design philosophy**

[独家开发！免费使用！客户资料管理CRM系统 v3.3.2 新增git云端储存数据、图像合成等 2026全新升级 本地离线 中小企业一体化管理利器 - 画帮手](https://images.openai.com/static-rsc-4/zZ_3uEfnQmN5RT99SQGCkRsebnS7W54KpvS5szVPgqnPHCkjHY9c-Ibp_T80_IDMxCvPhEPokZWo1AnrhcY_PceA8NGoC_g2OsYmWlBRAK8HCTbgN6XN3DqWy8rMtxP4swJN__YBr6H_s-4QuoJ73YssDbD8iAW_J1FJOqFgoc8?purpose=inline)

[huabangshou.com](https://www.huabangshou.com/11272.html?utm_source=chatgpt.com)

The Customer Centre should be easy for small businesses to operate while providing a foundation capable of supporting large organisations.

### **2.1 Design principles**

1. **Unified customer identity:** Customers should have one primary profile across Doku.
2. **Complete customer history:** Relevant purchases, orders, payments and interactions should be accessible.
3. **Customer privacy:** Personal information must be protected through permissions and data governance.
4. **Business relationship management:** Doku should help businesses understand and serve customers better.
5. **Operational integration:** Customer information should be available to authorised Doku workspaces.
6. **Customer ownership:** Businesses retain control over their customer records.
7. **Progressive complexity:** Basic customer management should be simple, with advanced CRM capabilities available when needed.
8. **Human-controlled communication:** Marketing and sensitive communications require appropriate approval.
9. **Data quality:** Duplicate and incomplete customer records should be identified and handled safely.
10. **Local relevance:** Contact methods, addresses and customer identification fields must accommodate PNG and other regional requirements without hardcoding one country's format.

### **2.2 Customer Centre modes**

| Mode         | Intended users                             | Experience                                                 |
| ------------ | ------------------------------------------ | ---------------------------------------------------------- |
| Simple       | Small-business owners and sales assistants | Customer profiles, contacts and purchase history           |
| Professional | Customer service and sales managers        | Segments, interactions, accounts and follow-ups            |
| Advanced     | CRM administrators and larger businesses   | Advanced relationship management, automation and analytics |

These modes change the interface complexity, not the underlying customer records or security permissions.

## **3. Customer Centre workspace layout**

The Customer Centre uses the Doku global application shell.

Its internal workspace contains seven primary regions.

| Region                   | Purpose                                          |
| ------------------------ | ------------------------------------------------ |
| Customer Navigation      | Access customer management functions             |
| Customer Command Bar     | Search and initiate customer actions             |
| Customer Overview        | Display customer KPIs and relationship summaries |
| Customer Directory       | Browse and manage customer records               |
| Customer Details Panel   | Inspect an individual customer                   |
| Customer Activity Centre | View interactions and customer-related events    |
| Doku Customer Assistant  | Analyse and assist with customer relationships   |

### **3.1 Customer Navigation**

Proposed navigation:

```
Customer Centre
│
├── Customer Overview
│
├── Customer Directory
│
├── Customer Groups
│
├── Customer Relationships
│
├── Customer Orders
│
├── Customer Accounts
│   ├── Account Balances
│   ├── Credit Accounts
│   ├── Outstanding Invoices
│   └── Payment History
│
├── Customer Interactions
│   ├── Service History
│   ├── Communications
│   ├── Complaints
│   └── Feedback
│
├── Customer Loyalty
│
├── Customer Intelligence
│
└── Customer Settings
```

Navigation visibility must follow role and permission rules.

### **3.2 Customer Command Bar**

Common actions:

- Add Customer.
- Search Customer.
- Create Customer Group.
- View Customer Accounts.
- Record Customer Interaction.
- Create Follow-up Task.
- Export Customer Records.
- Open Customer Intelligence.

Contextual actions should appear when viewing an individual customer.

For example, an authorised user may see:

- Create Order.
- View Purchase History.
- Record Payment.
- Create Customer Note.
- Create Follow-up.
- View Outstanding Balance.

### **3.3 Customer Overview**

The landing page should provide a high-level view of customer activity.

Suggested KPI cards:

| KPI                             | Description                                         |
| ------------------------------- | --------------------------------------------------- |
| Total Customers                 | Active customer records                             |
| New Customers                   | Customers added during the selected period          |
| Active Customers                | Customers with qualifying activity in the period    |
| Returning Customers             | Customers with more than one qualifying transaction |
| Outstanding Customer Balances   | Amount owed by customers                            |
| Customers with Overdue Accounts | Customers with overdue balances                     |
| Open Customer Issues            | Unresolved complaints or service issues             |
| Follow-ups Due                  | Customer follow-up tasks requiring attention        |

Each KPI should have a clear definition and reporting period.

The system should not classify a customer as inactive merely because they have not made a purchase recently. Activity definitions should be configurable.

## **4. Customer Identity and Profile**

The customer profile is the central record for each customer.

### **4.1 Customer types**

Doku should support multiple customer categories.

| Customer type      | Description                                |
| ------------------ | ------------------------------------------ |
| Individual         | An individual person                       |
| Business           | A company or commercial organisation       |
| Government         | A government department or agency          |
| Institution        | A school, church, NGO or other institution |
| Wholesale Customer | A customer purchasing at wholesale scale   |
| Walk-in Customer   | A customer with minimal information        |
| Other              | Configurable customer classification       |

Customer type should be configurable and must not unnecessarily restrict what products or services a customer can purchase.

### **4.2 Individual customer profile**

Suggested fields:

- Customer ID.
- First name.
- Middle name, optional.
- Last name.
- Display name.
- Phone number.
- Alternative phone number.
- Email address.
- Physical address.
- Postal address.
- Location or community.
- Preferred contact method.
- Customer group.
- Customer status.
- Date created.
- Notes, subject to permissions.

Sensitive identity fields should only be collected when there is a legitimate business requirement.

### **4.3 Business customer profile**

Suggested fields:

- Customer ID.
- Business or organisation name.
- Trading name.
- Business type.
- Primary contact person.
- Position or department.
- Phone number.
- Alternative phone number.
- Email address.
- Physical address.
- Postal address.
- Customer group.
- Payment terms.
- Credit settings.
- Customer status.
- Business notes.

Business registration or tax identification information should be optional and governed by jurisdiction-specific requirements.

### **4.4 Customer identification**

Every customer must receive a unique internal Doku customer identifier.

Example:

```
CUS-000001
CUS-000002
CUS-000003
```

The identifier must be generated by the backend and remain stable.

Businesses may also configure their own customer reference numbers.

### **4.5 Customer status**

Proposed statuses:

- Active.
- Inactive.
- Archived.
- Restricted.
- Under Review.

A customer restriction should have a reason, responsible employee and review history.

Restrictions must not automatically delete customer records or historical transactions.

### **4.6 Customer profile completeness**

Doku may display a profile completeness indicator.

For example:

- Contact information available.
- Customer type identified.
- Preferred contact method selected.
- Address available where relevant.
- Business information completed where relevant.

Completeness should not be confused with customer value or trustworthiness.

## **5. Customer Directory**

[Defining the Address Format for a Customer - Customer Entry - Epicor ERP Knowledge On Demand](https://images.openai.com/static-rsc-4/MoyRXPlHR_1kY68XfrsjBadGmXuP_Kv-kBf-e3xFuV3s5sSHmsE5edRPMUT0OWXgk1mgsWBE3e7u74koecmh_ifIPTh_vRfGZxho1cf2Lt0f59DmKnNN2BXS7vRB3Z4p7vuf-hipDO6jPdR4og3ctQKnZCTXd4iqmk_xynuIBRk?purpose=inline)

[erpvideo.epicor.com](https://erpvideo.epicor.com/detail/videos/customer-entry/video/5839537149001/defining-the-address-format-for-a-customer?utm_source=chatgpt.com)

The Customer Directory is the central browsing and searching workspace.

### **5.1 Directory layout**

Suggested columns:

| Column          | Description                         |
| --------------- | ----------------------------------- |
| Customer ID     | Unique customer reference           |
| Customer        | Customer or organisation name       |
| Customer Type   | Individual, business or institution |
| Contact         | Primary contact                     |
| Customer Group  | Assigned segment                    |
| Last Activity   | Most recent relevant activity       |
| Account Balance | Outstanding amount, where permitted |
| Status          | Current customer status             |

### **5.2 Search**

Users should be able to search using:

- Customer name.
- Customer ID.
- Phone number.
- Email address.
- Business name.
- Customer reference.
- Invoice number, where permitted.

Search must respect business context and permissions.

### **5.3 Filters**

Suggested filters:

- Customer type.
- Customer group.
- Status.
- Location.
- Last activity.
- Account status.
- Outstanding balance.
- Credit account status.
- Date created.

### **5.4 Customer creation**

The Add Customer form should be short by default.

The system should allow the user to add a customer with only essential information and complete the profile later.

Possible workflow:

```
Add Customer
     |
     ▼
Select Customer Type
     |
     ▼
Enter Essential Information
     |
     ▼
Check for Possible Duplicates
     |
     ▼
Save Customer
     |
     ▼
Open Customer Profile
```

The duplicate check should suggest possible matches rather than automatically merging records.

### **5.5 Walk-in customers**

Businesses should be able to serve walk-in customers without requiring a full customer registration.

Doku may support a configurable general walk-in customer record for anonymous transactions.

However, transactions should only be assigned to an identified customer when the identity is known and appropriate.

## **6. Customer Profile Workspace**

When a customer is selected, Doku opens a dedicated Customer Profile Workspace.

### **6.1 Profile header**

The header should display:

- Customer name.
- Customer ID.
- Customer type.
- Primary contact information.
- Customer status.
- Customer group.
- Account balance, if authorised.
- Quick actions.

### **6.2 Customer profile tabs**

| Tab          | Contents                            |
| ------------ | ----------------------------------- |
| Overview     | Customer summary                    |
| Details      | Contact and business information    |
| Orders       | Orders and service requests         |
| Purchases    | Sales and purchasing history        |
| Accounts     | Balances, invoices and payments     |
| Interactions | Communications and customer service |
| Documents    | Customer-related files              |
| Preferences  | Contact and service preferences     |
| Activity     | Customer timeline                   |

Tabs should be permission-aware.

### **6.3 Customer overview panel**

The overview should show:

- Total purchases.
- Number of transactions.
- Last purchase.
- Outstanding account balance.
- Open orders.
- Recent interactions.
- Current customer issues.
- Follow-up tasks.

Lifetime purchase totals must use a clearly defined calculation basis and should not be presented as profit.

### **6.4 Customer activity timeline**

The timeline is one of the most important parts of the Customer Centre.

It should combine relevant customer events from connected Doku workspaces.

Example:

```
CUSTOMER ACTIVITY TIMELINE

15 Nov 2026
  ├── Purchased stationery
  ├── POS receipt generated
  └── Payment completed

12 Nov 2026
  ├── Submitted printing documents
  ├── Printing quotation approved
  └── Production completed

10 Nov 2026
  ├── Customer contacted business
  └── Follow-up task completed

05 Nov 2026
  └── Customer profile created
```

These are illustrative events.

The timeline should support:

- Filtering by event type.
- Date range selection.
- Source module.
- Employee responsible.
- Event details.
- Original record navigation.

The timeline must not duplicate the underlying authoritative transaction records.

## **7. Customer Groups and Segmentation**

[Creating a Segment – Incentivio](https://images.openai.com/static-rsc-4/T3ZDSxaTShKabvpEGuj1PvUjO9WMDmtGaSG2EwgoFX5TQHBmSPwgHDy8KH0p_A1u5qM7WnUKbBwOmw7QbJcbWfByRU7EZlLjaMJCRuSh1K4FLtNSgWn2VKHYY1WhuE4biPKikIi0hFObpbm__U9f-ezRmC_35rRCAtgr4iIcpeo?purpose=inline)

[incentivio.zendesk.com](https://incentivio.zendesk.com/hc/en-us/articles/9499740550157-Creating-a-Segment?utm_source=chatgpt.com)

Customer Groups allow businesses to organise customers according to relevant business relationships.

### **7.1 Default groups**

Suggested examples:

- Retail Customers.
- Wholesale Customers.
- Corporate Customers.
- Government Customers.
- School Customers.
- Church Customers.
- Regular Customers.
- New Customers.
- Preferred Customers.

Businesses may create their own groups.

### **7.2 Group management**

Users should be able to:

- Create groups.
- Rename groups.
- Set descriptions.
- Assign customers.
- Remove customers.
- Filter customers by group.
- View group-level summaries.

A customer may belong to more than one group where appropriate.

### **7.3 Dynamic segmentation**

Future capabilities may allow customer groups to be generated from rules.

Examples:

- Customers who purchased within the last 30 days.
- Customers who regularly use printing services.
- Customers with outstanding invoices.
- Customers who purchase wholesale quantities.
- Customers who have not returned within a configured period.

Dynamic segmentation should use approved data and clearly display the criteria used.

### **7.4 Customer value categories**

Doku may provide business-defined customer relationship categories, such as:

- New.
- Regular.
- Preferred.
- Wholesale.
- Strategic.

These categories should not imply that customers have greater or lesser human value.

Businesses must control the criteria and must be able to inspect why a customer was placed in a category.

## **8. Customer Orders and Service History**

The Customer Centre should provide a unified view of customer orders from across Doku.

### **8.1 Order categories**

- Retail sales.
- Wholesale orders.
- Printing jobs.
- Graphic design requests.
- Document production.
- Custom service orders.
- Other configured services.

### **8.2 Customer order history**

The order list should display:

| Field             | Description                                |
| ----------------- | ------------------------------------------ |
| Order Reference   | Unique order identifier                    |
| Order Type        | Retail, printing, wholesale or service     |
| Date              | Order creation date                        |
| Description       | Products or services                       |
| Total             | Order amount                               |
| Payment Status    | Paid, partial, unpaid or other valid state |
| Fulfilment Status | Current fulfilment stage                   |
| Source            | Originating Doku workspace                 |

### **8.3 Order details**

Opening an order should display:

- Original order information.
- Items or services.
- Quotation and invoice references.
- Payment history.
- Fulfilment progress.
- Supporting files.
- Customer communications.
- Related issues or complaints.

### **8.4 Service history**

Service history is broader than purchases.

It should include:

- Printing enquiries.
- Design requests.
- Document preparation.
- Customer support.
- Complaints.
- Warranty or return interactions.
- Special requests.
- Follow-up actions.

The Customer Centre should show the relevant service history without taking over the operational workflow of the source module.

## **9. Customer Accounts and Credit Management**

[Accounts Receivable Customer Payment Portal | Centime](https://images.openai.com/static-rsc-4/zwj_s9v_mvi6-a5nZ1uqPGl-E4Dh7vXJrA9hRSgGUeXw9WvZF28JRtAlJmDOGS-33B5QcAFcGj8KpzzWtm5wwVHHt3HibHYKc1c9kmc4Vq7SLo8AIbaWsdIrb7mlTVtnEEfS_a2QuFny2KA0xxzYBCEL0aLrfoBrt5ZJub6P0Z0?purpose=inline)

[centime.com](https://www.centime.com/features/customer-portal?utm_source=chatgpt.com)

Customer accounts connect the relationship record to Finance.

### **9.1 Customer account summary**

The Accounts tab should display:

- Current balance.
- Available credit, if applicable.
- Credit limit.
- Outstanding invoices.
- Overdue amount.
- Payments received.
- Recent account activity.
- Account status.

Finance remains authoritative for financial balances.

### **9.2 Credit account management**

The system should support:

- Customer credit applications.
- Credit limit configuration.
- Credit approval.
- Payment terms.
- Credit account activation.
- Credit account review.
- Credit restrictions.
- Credit account closure.

### **9.3 Credit application**

A credit application may include:

- Customer identity.
- Business details.
- Requested credit limit.
- Requested payment terms.
- Supporting documents.
- Application date.
- Submitted by.
- Approval status.
- Reviewer comments.

### **9.4 Credit approval**

Credit approval should use Doku's Authority Service.

Businesses may define approval thresholds.

For example:

- Small credit limits may require manager approval.
- Higher limits may require owner approval.
- Exceptional credit arrangements may require additional review.

### **9.5 Credit monitoring**

Doku may alert authorised users when:

- A customer approaches their credit limit.
- An invoice becomes overdue.
- A customer has repeated overdue payments.
- A credit application awaits review.
- An account requires review.

The system should present evidence and context rather than automatically labelling a customer unreliable.

### **9.6 Customer payments**

The Customer Centre should provide a convenient way to initiate a customer payment workflow.

However, the Finance Centre remains responsible for authoritative payment records, allocations and balances.

## **10. Customer Interactions and Communication**

[CRM System | Lead Management, Sales Pipeline & Customer Insights - Payhip](https://images.openai.com/static-rsc-4/78ya75yrIbPd9wgiWvdGjSQaqj-IAb0dKOp9QLHNB4ZV4d1WUyYSFHrK9Jw52NMjkotqmg3G3FqAevM_zHm_6NLdyY67DEXceSuZHL8_6GUKykwB3H69QIEIRfhz0fn-11xRo_n3G1BsSRklWBZNhTFpVkrvq-ng3pfQtBTGhA0?purpose=inline)

[payhip.com](https://payhip.com/b/Pmkse?utm_source=chatgpt.com)

The Interactions workspace records relevant communication between the business and its customers.

### **10.1 Interaction types**

- Telephone call.
- In-person conversation.
- Email.
- SMS.
- Messaging service.
- Customer enquiry.
- Complaint.
- Service request.
- Follow-up.
- Feedback.
- Other configured interaction.

### **10.2 Interaction record**

Each interaction may contain:

- Customer.
- Interaction type.
- Date and time.
- Employee responsible.
- Summary.
- Relevant order or invoice.
- Outcome.
- Follow-up required.
- Follow-up date.
- Attachments, where appropriate.

### **10.3 Interaction timeline**

Interactions should appear in chronological order in the customer profile.

Sensitive internal notes must have separate permissions from ordinary customer-facing communication records.

### **10.4 Communication preferences**

Customers may have preferences such as:

- Phone.
- SMS.
- Email.
- In-person communication.
- Other supported methods.

The system should respect customer consent and applicable communication rules.

### **10.5 Communication integrations**

V1 should support manually recorded communications and basic contact details.

Direct integrations with email, SMS and external messaging platforms may be added through approved provider integrations.

Doku must not claim a message has been delivered unless the communication provider confirms the appropriate delivery state.

## **11. Complaints, Feedback and Customer Issues**

The Customer Centre should help businesses manage customer issues from initial reporting through resolution.

### **11.1 Issue categories**

- Product complaint.
- Printing quality complaint.
- Incorrect order.
- Delayed service.
- Payment dispute.
- Refund request.
- Customer service complaint.
- General feedback.

### **11.2 Issue workflow**

Proposed workflow:

```
Issue Received
      |
      ▼
Issue Recorded
      |
      ▼
Assigned to Responsible Person
      |
      ▼
Investigation
      |
      ▼
Proposed Resolution
      |
      ▼
Approval Required?
      |
      ├── Yes → Review and Approval
      |
      └── No
             |
             ▼
          Resolution
             |
             ▼
        Customer Updated
             |
             ▼
           Closed
```

### **11.3 Issue record**

Each issue should contain:

- Issue reference.
- Customer.
- Issue category.
- Description.
- Date reported.
- Responsible employee.
- Priority.
- Related transaction or order.
- Supporting documents.
- Investigation notes.
- Resolution.
- Status.
- Closure date.

### **11.4 Feedback management**

Businesses should be able to record:

- Customer suggestions.
- Product feedback.
- Service ratings.
- Compliments.
- Complaints.
- Improvement requests.

Feedback should be available to Business Intelligence in an appropriately governed form.

### **11.5 Refund and replacement integration**

The Customer Centre may initiate a return or refund request.

Actual refunds must be processed through the authorised POS and Finance workflows.

The Customer Centre must not directly alter financial balances.

## **12. Customer Documents and Attachments**

The Customer Documents tab provides access to approved customer-related files.

### **12.1 Document types**

- Customer-provided files.
- Business agreements.
- Credit application documents.
- Customer correspondence.
- Supporting evidence.
- Service-related documents.
- Approved identity documents, where genuinely required.

### **12.2 File management**

Doku should support:

- Upload.
- Preview.
- Download, subject to permission.
- File categorisation.
- Search.
- Version information.
- Retention policies.
- Access history.

### **12.3 Document security**

Customer documents must follow Doku's established file security rules.

The system must:

- Validate uploaded files.
- Treat external files as untrusted.
- Apply malware scanning where available.
- Control access by business and role.
- Maintain audit records for sensitive access.
- Apply retention and deletion policies.

### **12.4 Customer data retention**

Businesses should be able to configure retention policies subject to applicable legal requirements.

Archiving a customer must not destroy financial or legal records that must be retained.

## **13. Customer Preferences and Personalisation**

The Preferences tab stores information that helps the business serve customers appropriately.

### **13.1 Preference categories**

- Preferred contact method.
- Preferred language.
- Preferred service type.
- Preferred delivery or collection method.
- Communication consent.
- Accessibility requirements voluntarily provided by the customer.
- Relevant service instructions.

### **13.2 Customer-specific pricing**

The Customer Centre may display configured customer pricing information:

- Standard pricing.
- Wholesale pricing.
- Contract pricing.
- Customer-specific discounts.

The authoritative pricing rules remain in the relevant pricing and transaction services.

The Customer Centre should not independently calculate or override POS prices.

### **13.3 Customer service preferences**

For a stationery and printing business, examples may include:

- Preferred paper type.
- Frequently requested printing format.
- Preferred document delivery method.
- Common order specifications.

Such preferences should be treated as helpful information, not automatic instructions to change an order without customer confirmation.

## **14. Customer Loyalty**

Limited V1 / future expansion

Customer Loyalty is a potential extension of the Customer Centre.

### **14.1 Loyalty capabilities**

Future capabilities may include:

- Loyalty points.
- Rewards.
- Customer tiers.
- Purchase milestones.
- Reward redemption.
- Promotional eligibility.
- Loyalty history.

### **14.2 V1 recommendation**

For V1, provide basic customer groups and purchase history.

Do not build a complex points and rewards engine before the core customer and financial workflows are stable.

### **14.3 Loyalty integrity**

Future loyalty transactions must have:

- Clear earning rules.
- Clear redemption rules.
- Transaction references.
- Reversal handling.
- Expiry policies.
- Audit records.

AI must not independently grant financial rewards or modify loyalty balances outside approved rules.

## **15. Customer Intelligence**

[PulseOps | SaaS E-commerce Analytics & Operations Platform by Yuliya Lebedeva on Dribbble](https://images.openai.com/static-rsc-4/D1Xz4fkxg7-0BpZneHeyGn_XGbYkKyvO_JcDBws3GYbyPx_9xD7U1lEmT2nzkJgbYoMDOxeBZfb0WIZYiPXNdaIB27wVCu4302up09B01XNfVe5w6cyZ0ThXo7FV1Uih2EHE7yKTX4txQyGIxWhj8KCG_mRSlwzbWqawA5Nndgw?purpose=inline)

[dribbble.com](https://dribbble.com/shots/26971918-PulseOps-SaaS-E-commerce-Analytics-Operations-Platform?utm_source=chatgpt.com)

Customer Intelligence helps businesses understand their customer relationships.

It integrates with the Doku Business Intelligence Centre and Doku Intelligence Platform.

### **15.1 V1 customer intelligence**

Basic V1 analytics should include:

- New customers over time.
- Returning customer count.
- Customer purchase frequency.
- Customer purchasing history.
- Customer groups.
- Outstanding customer balances.
- Overdue customer accounts.
- Customer order activity.
- Customer issue summaries.

### **15.2 Future customer intelligence**

Later releases may support:

- Customer lifetime value estimation.
- Churn risk indicators.
- Purchase pattern analysis.
- Customer demand forecasting.
- Customer segmentation recommendations.
- Customer retention strategies.
- Product and service recommendations.
- Customer satisfaction analysis.

### **15.3 Evidence-based intelligence**

Every intelligence result should identify:

- Data sources.
- Reporting period.
- Calculation method.
- Data completeness.
- Assumptions.
- Confidence or uncertainty, where relevant.

Doku must not present correlation as proof of customer behaviour or intent.

### **15.4 Customer privacy**

Customer intelligence must be based on authorised business data.

Doku Prime must not receive unrestricted customer profiles, contact information or private transaction histories.

Any permitted data transfer must follow Doku's Privacy Gateway and data governance policies.

## **16. Doku Customer Assistant**

The Customer Assistant helps authorised employees manage customer relationships more efficiently.

### **16.1 V1 capabilities**

The assistant may:

- Find customers.
- Summarise customer profiles.
- Summarise purchase history.
- Explain outstanding balances.
- Identify overdue customer invoices.
- Summarise recent customer interactions.
- Draft customer communication.
- Suggest follow-up tasks.
- Summarise complaints.
- Explain customer activity trends.

### **16.2 Example interactions**

**Employee:**

"Find the customer who submitted the printing job yesterday."

**Doku:**

Searches authorised customer and printing records and displays matching results.

**Business owner:**

"Which customers have outstanding balances?"

**Doku:**

Displays authorised receivables and relevant invoice information from Finance.

**Employee:**

"Summarise this customer's recent activity."

**Doku:**

Summarises purchases, printing orders, payments and customer interactions within the employee's access rights.

**Business owner:**

"Draft a message reminding this customer about their outstanding invoice."

**Doku:**

Drafts a message for review. The employee confirms the recipient, wording and sending action.

### **16.3 Assistant restrictions**

The Customer Assistant must not:

- Invent customer information.
- Reveal information beyond the user's permissions.
- Merge customer profiles without approval.
- Change credit limits without authority.
- Send unsolicited marketing messages.
- Issue refunds without approval.
- Delete customer records independently.
- Make unsupported claims about customer behaviour.

### **16.4 Human approval**

Actions that affect customer relationships or communicate externally must follow the appropriate authority and consent controls.

## **17. Customer Data Quality and Duplicate Management**

Customer duplication is a common problem in business records.

Doku should provide mechanisms to identify and manage duplicate customer profiles.

### **17.1 Duplicate detection**

Possible matching indicators:

- Similar names.
- Matching phone numbers.
- Matching email addresses.
- Matching business names.
- Matching customer references.

### **17.2 Duplicate review**

When a possible duplicate is identified, Doku should show:

- Existing customer record.
- New customer record.
- Matching fields.
- Differences.
- Related transactions.
- Documents and account references.

The user decides whether the records represent the same customer.

### **17.3 Customer merging**

Where merging is permitted, it should be a controlled operation.

The merge process must:

1. Identify the surviving customer record.
2. Review the records being merged.
3. Check financial and order relationships.
4. Preserve original identifiers as historical references.
5. Reassign permitted relationships.
6. Record the responsible employee.
7. Maintain an audit trail.

Financial records must not be rewritten in a way that destroys their original transaction history.

### **17.4 Data validation**

The system should validate:

- Required fields.
- Contact formats.
- Duplicate references.
- Customer type requirements.
- Invalid or incomplete data.

Validation must be configurable where different regions use different formats.

## **18. Customer Centre Permissions**

Customer Centre permissions must use the central Doku Identity and Authority services.

### **18.1 Suggested role templates**

| Role                     | Responsibilities                            |
| ------------------------ | ------------------------------------------- |
| Business Owner           | Overall customer relationship authority     |
| Customer Manager         | Customer management and oversight           |
| Sales Assistant          | Customer lookup and permitted updates       |
| Customer Service Officer | Customer interactions and issues            |
| Cashier                  | Limited customer lookup and account actions |
| Finance Officer          | Financial customer account information      |
| Marketing Officer        | Approved marketing and segmentation         |
| Auditor                  | Read-only authorised inspection             |

### **18.2 Proposed permission matrix**

| Action                               | Cashier | Sales Assistant | Customer Service | Customer Manager | Owner |
| ------------------------------------ | ------- | --------------- | ---------------- | ---------------- | ----- |
| Search customers                     | Yes     | Yes             | Yes              | Yes              | Yes   |
| View basic profiles                  | Yes     | Yes             | Yes              | Yes              | Yes   |
| Create customers                     | Limited | Yes             | Yes              | Yes              | Yes   |
| Edit contact information             | Limited | Limited         | Yes              | Yes              | Yes   |
| View purchase history                | Limited | Yes             | Yes              | Yes              | Yes   |
| View financial balances              | Limited | Limited         | Limited          | Yes              | Yes   |
| Record interactions                  | Limited | Yes             | Yes              | Yes              | Yes   |
| Manage complaints                    | No      | Limited         | Yes              | Yes              | Yes   |
| Approve credit applications          | No      | No              | No               | Limited          | Yes   |
| Merge customer records               | No      | No              | No               | Limited          | Yes   |
| Export customer data                 | No      | Limited         | Limited          | Yes              | Yes   |
| Delete or anonymise eligible records | No      | No              | No               | Limited          | Yes   |

Actual access must be configurable by business, branch, department and role.

Sensitive financial and identity data should have separate permission controls.

## **19. Integration with Other Doku Centres**

The Customer Centre is the central relationship layer across the Doku environment.

### **19.1 POS Terminal**

Customer Centre provides:

- Customer lookup.
- Customer selection.
- Customer account references.
- Customer-specific pricing references.
- Customer purchase history access, where authorised.

POS remains responsible for sales transactions and receipts.

### **19.2 Finance Centre**

Customer Centre provides customer relationship context.

Finance remains authoritative for:

- Receivables.
- Customer balances.
- Invoices.
- Payments.
- Credit accounting.
- Financial adjustments.

### **19.3 Printing Centre**

Customer Centre provides:

- Customer identity.
- Contact information.
- Previous printing service history.
- Customer preferences.
- Relevant communication records.

Printing Centre remains authoritative for print production and job workflows.

### **19.4 Inventory Centre**

Customer-related demand and sales information may be used to support product and service analysis.

Inventory remains authoritative for stock quantities and movements.

### **19.5 Procurement Centre**

Customer demand patterns may inform purchasing recommendations, but supplier purchasing decisions remain in Procurement.

### **19.6 Marketing Centre**

Customer Centre provides approved customer groups and communication preferences.

Marketing Centre manages campaigns and online presence.

Marketing actions must follow consent and publication approval rules.

### **19.7 Business Intelligence Centre**

Customer data may support authorised analysis of:

- Customer growth.
- Retention.
- Purchase patterns.
- Customer service performance.
- Customer account risks.
- Customer satisfaction.

### **19.8 Command Centre**

The Command Centre may display:

- New customers.
- Outstanding customer issues.
- Follow-ups due.
- Customer credit alerts.
- Important customer activity.

## **20. Proposed Customer API Architecture**

The Customer Centre communicates with Django REST Framework through versioned APIs.

These are proposed endpoint names, not implemented endpoints.

### **20.1 Customer records**

```
GET    /api/v1/customers/
POST   /api/v1/customers/
GET    /api/v1/customers/{customer_id}/
PATCH  /api/v1/customers/{customer_id}/
POST   /api/v1/customers/{customer_id}/archive/
```

### **20.2 Customer search and duplicate detection**

```
GET  /api/v1/customers/search/
POST /api/v1/customers/duplicate-check/
GET  /api/v1/customers/duplicate-candidates/
POST /api/v1/customers/merge-requests/
POST /api/v1/customers/merge-requests/{id}/approve/
```

### **20.3 Customer groups**

```
GET    /api/v1/customer-groups/
POST   /api/v1/customer-groups/
GET    /api/v1/customer-groups/{group_id}/
PATCH  /api/v1/customer-groups/{group_id}/
POST   /api/v1/customer-groups/{group_id}/assign/
POST   /api/v1/customer-groups/{group_id}/remove/
```

### **20.4 Customer activity and interactions**

```
GET  /api/v1/customers/{customer_id}/activity/
GET  /api/v1/customers/{customer_id}/interactions/
POST /api/v1/customers/{customer_id}/interactions/
GET  /api/v1/customers/{customer_id}/documents/
POST /api/v1/customers/{customer_id}/documents/
```

### **20.5 Customer orders and service history**

```
GET /api/v1/customers/{customer_id}/orders/
GET /api/v1/customers/{customer_id}/purchase-history/
GET /api/v1/customers/{customer_id}/service-history/
```

### **20.6 Customer account integration**

```
GET  /api/v1/customers/{customer_id}/account-summary/
GET  /api/v1/customers/{customer_id}/credit-status/
GET  /api/v1/customers/{customer_id}/outstanding-invoices/
POST /api/v1/customers/{customer_id}/credit-applications/
POST /api/v1/customers/{customer_id}/credit-applications/{id}/approve/
```

These endpoints should access authoritative Finance services rather than create a second financial ledger.

### **20.7 Customer issues and follow-ups**

```
GET  /api/v1/customer-issues/
POST /api/v1/customer-issues/
GET  /api/v1/customer-issues/{issue_id}/
PATCH /api/v1/customer-issues/{issue_id}/

GET  /api/v1/customer-followups/
POST /api/v1/customer-followups/
POST /api/v1/customer-followups/{id}/complete/
```

### **20.8 Customer analytics**

```
GET /api/v1/customer-analytics/overview/
GET /api/v1/customer-analytics/segments/
GET /api/v1/customer-analytics/activity/
GET /api/v1/customer-analytics/retention/
```

### **20.9 API requirements**

All customer APIs must enforce:

- Authentication.
- Business and organisation context.
- Role-based access.
- Field-level permissions where necessary.
- Data validation.
- Duplicate detection.
- Audit logging.
- Consent and communication restrictions.
- Data retention rules.
- Secure file handling.
- Appropriate API rate limits.
- Idempotency for sensitive operations.

## **21. KivyMD UI Component Architecture**

### **21.1 Proposed package structure**

```
doku/
└── components/
    └── customer_centre/
        ├── __init__.py
        ├── manifest.json
        ├── component.py
        ├── routes.py
        ├── permissions.py
        │
        ├── screens/
        │   ├── customer_overview.py
        │   ├── customer_directory.py
        │   ├── customer_profile.py
        │   ├── customer_groups.py
        │   ├── customer_orders.py
        │   ├── customer_accounts.py
        │   ├── customer_interactions.py
        │   ├── customer_issues.py
        │   ├── customer_documents.py
        │   ├── customer_preferences.py
        │   ├── customer_intelligence.py
        │   └── customer_settings.py
        │
        ├── widgets/
        │   ├── customer_kpi_card.py
        │   ├── customer_table.py
        │   ├── customer_identity_card.py
        │   ├── customer_activity_timeline.py
        │   ├── customer_order_table.py
        │   ├── customer_account_summary.py
        │   ├── customer_group_chip.py
        │   ├── customer_issue_card.py
        │   ├── customer_document_list.py
        │   ├── duplicate_comparison.py
        │   ├── customer_search.py
        │   └── followup_panel.py
        │
        ├── forms/
        │   ├── customer_form.py
        │   ├── business_customer_form.py
        │   ├── customer_group_form.py
        │   ├── interaction_form.py
        │   ├── customer_issue_form.py
        │   ├── credit_application_form.py
        │   └── followup_form.py
        │
        ├── services/
        │   ├── customer_api.py
        │   ├── customer_service.py
        │   ├── customer_search_service.py
        │   ├── customer_group_service.py
        │   ├── customer_activity_service.py
        │   ├── customer_document_service.py
        │   └── customer_intelligence_service.py
        │
        ├── models/
        │   ├── customer_view_model.py
        │   ├── customer_profile_model.py
        │   ├── customer_activity_model.py
        │   └── customer_group_model.py
        │
        ├── state/
        │   ├── customer_state.py
        │   └── customer_directory_state.py
        │
        ├── assets/
        │   └── icons/
        │
        └── tests/
            ├── test_customer_directory.py
            ├── test_customer_profile.py
            ├── test_customer_search.py
            ├── test_duplicate_detection.py
            ├── test_customer_permissions.py
            └── test_customer_activity.py
```

This is a proposed structure and must be reconciled with the established Doku V1 project architecture.

### **21.2 UI implementation rules**

- Use the shared Doku design system.
- Reuse global search and customer selection components.
- Keep authoritative customer records in the backend.
- Use stable customer identifiers.
- Do not duplicate financial balances in local UI state.
- Use paginated customer lists.
- Support large customer directories.
- Provide clear offline and synchronisation states.
- Keep customer notes and sensitive information permission-aware.
- Require confirmation for customer merging and sensitive record operations.

### **21.3 Workspace Manager integration**

Customer components should be detachable and movable across monitors.

Example:

[6 Contact Center Automation Trends Empowering Agents | Sprinklr](https://images.openai.com/static-rsc-4/DbIAD_z3feHuBdWLLuSR89PdCw9C6nw7-rWIZgz6SDDuwDPr4SmKYagmrcIpTFZFxCMlfkYQonGVEAXstWr9VaRTJwovznOREr8lTs0duq6yDKfpI2Uvng9N_LK7XRqPD2V62BcLeqKZwMRc6zIq5RYlaxYrjfvJG3ne36XrI5U?purpose=inline)

[sprinklr.com](https://www.sprinklr.com/blog/contact-center-automation-trends/?utm_source=chatgpt.com)

A customer service employee may arrange:

- Customer Directory on the main monitor.
- Customer Profile on the second monitor.
- Customer Activity Timeline in a detachable panel.
- Customer Assistant in a side panel.

All panels must retain consistent customer context and permission enforcement.

## **22. Offline and Synchronisation Behaviour**

The Customer Centre must support local operation.

### **22.1 V1 offline capabilities**

- View locally available customer records.
- Search locally available customers.
- Create basic customer records.
- Update permitted customer information.
- Record customer interactions.
- View locally available purchase history.
- Record customer issues.
- Create follow-up tasks.

External communication services may require internet access.

### **22.2 Synchronisation**

When multi-device synchronisation is introduced, Doku must handle:

- Simultaneous customer updates.
- Duplicate customer creation.
- Customer merges.
- Contact information changes.
- Customer group changes.
- Delayed activity events.
- Offline-created customer records.

### **22.3 Conflict handling**

Customer identity conflicts should be reviewed through controlled workflows.

A newer timestamp alone must not automatically determine which customer record is correct.

Financial transactions and historical records must preserve their original customer references, even when customer identities are merged.

## **23. Privacy, Security and Data Governance**

Customer records contain personal and commercially sensitive information.

The Customer Centre must follow Doku's established Security and Privacy Architecture.

### **23.1 Data protection**

- Customer information is isolated by business and organisation.
- Access follows least privilege.
- Sensitive fields have appropriate permissions.
- Customer document access is audited.
- Customer exports require appropriate authority.
- Data transfers follow the Privacy Gateway.
- Customer records are protected by backup and recovery controls.

### **23.2 Customer consent**

Doku should distinguish between:

- Processing customer information for ordinary business operations.
- Contacting customers about their orders.
- Sending service notifications.
- Sending marketing communications.
- Sharing customer information with external providers.

Consent and legal basis requirements must be configurable according to the applicable jurisdiction.

### **23.3 Data correction and deletion**

Businesses should be able to correct inaccurate customer information.

Where deletion or anonymisation is legally permissible, it should follow an authorised and auditable workflow.

Financial, contractual and other records that must be retained should remain protected and linked to appropriate historical references.

### **23.4 Employee privacy**

Customer relationship tracking must not become covert employee monitoring.

Employee accountability should be limited to transparent, legitimate business activity and governed by Doku's workforce privacy controls.

## **24. V1 Implementation Scope**

### **24.1 Included in proposed V1**

V1 scope

| Feature               | V1 implementation                     |
| --------------------- | ------------------------------------- |
| Customer Overview     | Basic customer KPIs                   |
| Customer Directory    | Search, filtering and pagination      |
| Individual Profiles   | Basic personal and contact details    |
| Business Profiles     | Organisation and contact information  |
| Customer Types        | Configurable categories               |
| Customer Groups       | Manual customer grouping              |
| Customer Search       | Name, ID, phone and email             |
| Duplicate Detection   | Basic duplicate suggestions           |
| Customer Activity     | Timeline of available business events |
| Purchase History      | POS transaction history               |
| Service History       | Printing and service activity         |
| Customer Accounts     | Finance account summaries             |
| Receivables           | Outstanding invoice visibility        |
| Customer Interactions | Manual interaction recording          |
| Customer Issues       | Basic complaints and feedback         |
| Customer Documents    | Basic secure attachment management    |
| Follow-up Tasks       | Simple follow-up records              |
| Customer Permissions  | Role-based access                     |
| Customer Audit        | Important changes and actions         |
| Offline Operation     | Basic local customer management       |

### **24.2 Future releases**

Deferred capabilities

- Advanced loyalty and rewards engine.
- Automated customer segmentation.
- Advanced customer lifetime value modelling.
- Predictive customer churn.
- AI-powered customer recommendations.
- Automated multi-channel campaigns.
- Full email and messaging integrations.
- Customer self-service portal.
- Customer mobile application.
- Advanced customer survey platform.
- Enterprise account management.
- Advanced customer contract management.
- Customer relationship automation workflows.
- Advanced marketing attribution.

### **24.3 Important V1 boundary**

The first release should focus on reliable customer records, history, accounts and service interactions.

A sophisticated CRM automation platform should not delay the essential customer management capabilities needed by the initial stationery and printing business.

## **25. Acceptance Criteria**

### **25.1 Customer records**

- Users can create individual customer profiles.
- Users can create business customer profiles.
- Each customer receives a unique stable identifier.
- Customer information can be updated with appropriate permissions.
- Duplicate candidates can be identified.
- Customer records can be archived without destroying historical transactions.

### **25.2 Customer directory**

- Users can search by customer name and identifier.
- Phone and email search work.
- Directory filters work.
- Customer lists support pagination.
- Sensitive customer information is permission-controlled.

### **25.3 Customer profile**

- Customer details are accessible.
- Purchase history is displayed.
- Relevant service history is displayed.
- Customer interactions are recorded.
- Customer activity is traceable to original records.
- Customer documents can be accessed according to permissions.

### **25.4 Customer accounts**

- Customer balances are retrieved from Finance.
- Outstanding invoices are visible to authorised users.
- Payment history is accessible.
- Credit account status is displayed.
- Credit approval follows the Authority Service.
- The Customer Centre cannot independently change financial balances.

### **25.5 Customer service**

- Customer issues can be recorded.
- Issues can be assigned.
- Issue status can be tracked.
- Interactions can be recorded.
- Follow-up tasks can be created and completed.
- Customer communications respect permission and consent rules.

### **25.6 Security and reliability**

- Customer records are isolated by business.
- Backend permission enforcement works.
- Customer exports follow access policies.
- Customer data changes are audited.
- Duplicate submissions are handled safely.
- Offline customer workflows work.
- Synchronisation conflicts preserve record history.
- Customer document access is protected.

## **26. Proposed Design Decisions Register**

The following decisions are proposals and have not yet been formally accepted.

| ID      | Proposed decision                                                                           |
| ------- | ------------------------------------------------------------------------------------------- |
| CUS-001 | Customer Centre is the central customer relationship workspace in Doku.                     |
| CUS-002 | Each customer has one primary Doku customer identity across business workspaces.            |
| CUS-003 | Customer types include individuals, businesses, government organisations and institutions.  |
| CUS-004 | Customer records support configurable groups and classifications.                           |
| CUS-005 | Customer profiles provide a unified view of authorised business activity.                   |
| CUS-006 | Customer activity timelines aggregate events while preserving original source records.      |
| CUS-007 | Customer account balances remain authoritative in Finance.                                  |
| CUS-008 | Customer orders and production workflows remain authoritative in their source modules.      |
| CUS-009 | Customer interactions and service issues are managed through Customer Centre.               |
| CUS-010 | Customer communication preferences and consent are supported.                               |
| CUS-011 | Duplicate detection suggests possible matches without automatically merging records.        |
| CUS-012 | Customer merges require an authorised and auditable workflow.                               |
| CUS-013 | Customer intelligence uses approved business data and traceable evidence.                   |
| CUS-014 | AI may assist customer management but cannot independently authorise consequential actions. |
| CUS-015 | Customer information is protected through Doku's central security and privacy architecture. |
| CUS-016 | Customer Centre supports local-first operation and future synchronisation.                  |
| CUS-017 | V1 focuses on customer identity, history, accounts and basic service management.            |
| CUS-018 | Advanced CRM, loyalty and automated marketing capabilities are deferred to later releases.  |

## **27. Final Design Position**

The Doku Customer Centre should become the unified relationship layer connecting businesses with their customers.

It should allow an employee to understand who a customer is, what they have purchased, what services they have received, what they currently owe, what issues they have raised and what the business needs to do next.

The Customer Centre should not simply store contact details. It should help businesses build lasting customer relationships through better information, service continuity and responsible customer management.

## **Doku Customer Centre — Customer lifecycle**

**Customer Identity**

Registration · Profile · Contact information

**Customer Relationship**

Orders · Purchases · Services · Interactions

**Customer Accounts**

Credit · Invoices · Payments

**Customer Service**

Communication · Feedback · Issues

**Customer Intelligence**

Activity · Segmentation · Insights

**Customer Retention**

Follow-ups · Relationships · Loyalty

**End of specification.**

**Next UI specification:** `DOKU_V1_PROCUREMENT_CENTRE_UI_SPECIFICATION.md`

This will define the supplier management, purchasing, purchase requests, quotations, purchase orders, goods receiving, supplier invoices, procurement approvals and supplier performance workflows.