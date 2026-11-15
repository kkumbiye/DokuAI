Next is the **Doku V1 Business Intelligence Centre**. This specification defines how Doku transforms business records into reliable, understandable and actionable intelligence, connecting performance monitoring, analytics, forecasting, risk detection and opportunity discovery.

It builds on the previously established BI architecture, evidence-based intelligence principles and Doku Intelligence Platform.

**Proposed filename:** `DOKU_V1_BUSINESS_INTELLIGENCE_CENTRE_UI_SPECIFICATION.md`

# **DOKU V1 BUSINESS INTELLIGENCE CENTRE UI SPECIFICATION**

```
# Doku V1 Business Intelligence Centre UI Specification

**Product:** Doku
**Company:** DokuAI
**Document:** Business Intelligence Centre UI Specification
**Version:** 1.0
**Status:** Proposed UI Specification
**Platform:** Doku V1 Desktop
**Primary UI Framework:** KivyMD
**Backend:** Django + Django REST Framework
**Architecture:** Doku V1 Modular Monolith

---

# 1. Purpose

The Doku Business Intelligence Centre (BI Centre) is the
central environment for understanding business performance,
investigating business activity, identifying risks, discovering
opportunities and supporting informed management decisions.

It transforms business information from connected Doku
services into structured, understandable and actionable insights.

The BI Centre should help business owners and authorised
managers answer questions such as:

1. Is my business performing well?
2. Which products and services generate the most revenue?
3. Where is the business losing money?
4. Which expenses are increasing?
5. Which products are selling slowly?
6. When should I replenish stock?
7. Are sales improving or declining?
8. Which customers are contributing most to revenue?
9. Are operational activities becoming less efficient?
10. What risks should management investigate?
11. Where are the best opportunities for growth?
12. What decisions should management consider next?

The BI Centre is not simply a collection of charts.

It is a business intelligence environment that connects
historical records, current performance, trends, analysis,
forecasts and management decisions.

Its central principle is:

**Every important business insight must be traceable to
the information and methods that produced it.**

---

# 2. Design Principles

## 2.1 Evidence-Based Intelligence

Doku must distinguish between:

- Recorded facts.
- Calculated metrics.
- Historical trends.
- Forecasts.
- AI interpretations.
- Recommendations.
- Hypothetical scenarios.

These must never be presented as if they have the same
level of certainty.

For example:

Recorded fact:
"Sales revenue for October was K18,500."

Calculated metric:
"Sales increased by 12% compared with September."

Forecast:
"Based on the available historical data, next month's
sales may fall between K17,000 and K20,000."

AI interpretation:
"The decline in sales appears concentrated in two
product categories."

Recommendation:
"Management could investigate the availability and pricing
of products in those categories."

Each type of information must be clearly identifiable.

## 2.2 Source Traceability

Every important metric and insight should allow users to
inspect its source.

Where practical, users should be able to navigate from:

BI Insight
    |
    v
Metric
    |
    v
Calculation Definition
    |
    v
Source Records
    |
    v
Original Business Transactions

Users must be able to understand where a number came from.

## 2.3 Deterministic Financial Information

Financial calculations must be performed by trusted
backend business services.

AI must never invent financial figures or independently
modify financial calculations.

For example:

- Revenue comes from authoritative sales and accounting records.
- Expenses come from recorded expense and journal entries.
- Profit calculations use defined accounting rules.
- Stock valuation uses the approved inventory valuation method.

AI may explain the results, identify patterns and recommend
investigation.

It must not replace the underlying accounting calculations.

## 2.4 Progressive Complexity

The BI Centre must support users with different levels
of analytical experience.

A small stationery shop owner should be able to understand
business performance without needing advanced accounting
or statistical knowledge.

Experienced managers should still have access to deeper analysis.

## 2.5 Business Context

Intelligence must respect:

- Business profile.
- Branch.
- Department.
- Product and service categories.
- Reporting periods.
- Currency.
- Business operating calendar.
- Data availability.
- User permissions.

## 2.6 Human-Controlled Decisions

Doku may recommend actions but must not automatically
make consequential business decisions.

For example, Doku may recommend increasing inventory
for a fast-selling product.

A purchase order must still follow procurement authority
and approval requirements.

---

# 3. BI Centre UI Architecture

The BI Centre uses the established Doku global interface shell.

It contains seven primary regions:

1. BI Navigation Panel.
2. BI Command Bar.
3. Business Performance Overview.
4. Analytics Explorer.
5. Predictive Intelligence.
6. Risk and Opportunity Intelligence.
7. Doku Intelligence Assistant and Evidence Panel.

## 3.1 Overall Layout

 --------------------------------------------------------------
| DOKU GLOBAL NAVIGATION                                       |
|--------------------------------------------------------------|
| Business Intelligence       Search       Context       User  |
|--------------------------------------------------------------|
| BI Navigation        | Main BI Workspace                    |
|                      |                                       |
| Overview             | Performance KPI Cards                 |
| Analytics Explorer   |---------------------------------------|
| Predictive Intel.    | Performance Charts                    |
| Risk Intelligence    |                                       |
| Opportunity Intel.   |---------------------------------------|
| Report Studio        | Business Insights                     |
| Saved Analyses       |                                       |
|                      |---------------------------------------|
|                      | Evidence / Source Details             |
|--------------------------------------------------------------|
| DOKU INTELLIGENCE ASSISTANT                                  |
 --------------------------------------------------------------

The interface must support the established Doku Workspace
Manager.

BI panels should be detachable and reusable across monitors.

For example, a manager may keep a performance dashboard
on one monitor while investigating sales transactions
on another.

---

# 4. BI Navigation Panel

The navigation panel provides access to the main intelligence
workspaces.

Business Intelligence
|
|-- Overview
|
|-- Performance
|   |-- Business Performance
|   |-- Sales Performance
|   |-- Financial Performance
|   |-- Product Performance
|   |-- Customer Performance
|   |-- Operational Performance
|
|-- Analytics Explorer
|   |-- Sales Analysis
|   |-- Product Analysis
|   |-- Customer Analysis
|   |-- Inventory Analysis
|   |-- Procurement Analysis
|   |-- Operational Analysis
|
|-- Predictive Intelligence
|   |-- Sales Forecasts
|   |-- Demand Forecasts
|   |-- Cash Flow Forecasts
|   |-- Trend Analysis
|
|-- Risk Intelligence
|   |-- Business Risks
|   |-- Financial Risks
|   |-- Inventory Risks
|   |-- Operational Risks
|
|-- Opportunity Intelligence
|   |-- Sales Opportunities
|   |-- Product Opportunities
|   |-- Customer Opportunities
|   |-- Growth Opportunities
|
|-- Report Studio
|
|-- Saved Analyses
|
|-- BI Settings

The navigation structure must adapt to enabled modules,
business profile and user permissions.

For example, a business without Fleet & Logistics
should not receive fleet analytics navigation.

---

# 5. BI Command Bar

The Command Bar provides global analytical controls.

## 5.1 Components

- Business context selector.
- Branch selector where applicable.
- Reporting period selector.
- Comparison period selector.
- Global BI search.
- Data freshness indicator.
- Filter controls.
- Save Analysis.
- Export.
- Doku Assistant.
- User and role menu.

## 5.2 Reporting Periods

Suggested presets:

- Today.
- Yesterday.
- This Week.
- Last Week.
- This Month.
- Last Month.
- This Quarter.
- Last Quarter.
- This Year.
- Last Year.
- Financial Year.
- Custom Date Range.

Financial year configuration must be controlled by
business settings and applicable regional configuration.

## 5.3 Comparison Options

Users may compare:

- Current period versus previous period.
- Current period versus same period last year.
- Branch versus branch.
- Department versus department.
- Product category versus product category.
- Actual versus budget.
- Actual versus forecast.

Comparison must only be offered when the required
data is available and definitions are consistent.

## 5.4 Data Freshness

The Command Bar must show whether information is:

- Current.
- Recently synchronised.
- Cached.
- Delayed.
- Incomplete.
- Unavailable.

Example:

"Last updated: 15 November 2026, 1:25 PM"

A stale data indicator must not be hidden simply because
a chart can still be rendered.

---

# 6. BI Overview

The Overview is the default landing workspace.

It provides a high-level view of business performance
and areas requiring management attention.

## 6.1 Performance KPI Cards

Recommended KPI cards:

| KPI | Description |
|---|---|
| Total Revenue | Recorded revenue for the selected period |
| Gross Profit | Revenue less applicable cost of goods sold |
| Operating Expenses | Recorded operating expenses |
| Net Profit | Profit calculated under the configured accounting basis |
| Sales Transactions | Number of completed sales |
| Average Transaction Value | Revenue divided by qualifying transactions |
| Outstanding Receivables | Unpaid customer amounts |
| Inventory Value | Value calculated under the approved inventory method |

KPI availability depends on data completeness and accounting
configuration.

A card must not display a financial metric as authoritative
when required source records are missing or incomplete.

## 6.2 Performance Trend Panel

Displays selected business performance trends.

Suggested charts:

- Revenue over time.
- Expenses over time.
- Gross profit over time.
- Sales transaction volume.
- Product category performance.
- Cash flow trend.

Users may change:

- Date range.
- Grouping interval.
- Comparison period.
- Business branch.
- Department.
- Product category.

Charts must display units and clearly identify the selected
reporting period.

## 6.3 Business Intelligence Briefing

The briefing is an AI-generated summary of relevant
business information.

Example:

"Business Performance Briefing

1. Revenue increased compared with the previous reporting
   period.

2. Two product categories contributed most of the increase.

3. Several fast-moving stationery products are approaching
   their reorder levels.

4. Operating expenses increased, with transport expenses
   contributing significantly.

5. One customer account has remained overdue beyond its
   configured payment terms.

Suggested management attention:
Review stock replenishment, transport expenses and
the overdue customer account."

Every briefing must provide access to supporting evidence.

The assistant must identify missing or incomplete data
that could affect its conclusions.

## 6.4 Business Health Indicators

The BI Overview may display indicators for:

- Financial performance.
- Sales performance.
- Inventory health.
- Customer activity.
- Operational efficiency.
- Procurement performance.

These are analytical indicators, not guarantees of
business health or future success.

The system must display the rules used to calculate them.

---

# 7. Performance Intelligence

Performance Intelligence allows users to investigate
how different parts of the business are performing.

## 7.1 Business Performance

The Business Performance workspace presents the overall
performance of the organisation.

It may include:

- Revenue.
- Cost of goods sold.
- Gross profit.
- Operating expenses.
- Net profit.
- Cash flow.
- Sales volume.
- Customer activity.
- Inventory performance.

Users may switch between:

- Summary.
- Trend.
- Comparison.
- Breakdown.
- Detailed Records.

## 7.2 Sales Performance

Sales analysis includes:

- Total sales.
- Revenue by period.
- Number of transactions.
- Average transaction value.
- Sales by employee where authorised.
- Sales by branch.
- Sales by product.
- Sales by category.
- Returns and refunds.
- Discount activity.
- Customer account sales.

The system should help identify:

- Best-selling products.
- Declining products.
- Seasonal sales patterns.
- Unusual sales movements.
- Revenue concentration.
- Changes in customer purchasing behaviour.

Sales figures must distinguish gross sales, discounts,
returns, refunds and net revenue according to defined
reporting rules.

## 7.3 Financial Performance

Financial analytics should connect with the Finance Centre.

Suggested views:

- Profit and Loss.
- Revenue Breakdown.
- Expense Breakdown.
- Cash Flow.
- Receivables.
- Payables.
- Budget Performance.
- Financial Trends.

The BI Centre must not create its own financial ledger.

All accounting figures must come from authoritative
Finance services.

## 7.4 Product Performance

Product analytics includes:

- Units sold.
- Sales revenue.
- Gross margin where reliable cost data exists.
- Sales frequency.
- Stock turnover.
- Slow-moving products.
- Fast-moving products.
- Product returns.
- Product category contribution.

Product performance should support investigation of
individual products and groups.

## 7.5 Customer Performance

Customer analytics includes:

- Number of active customers.
- New customers.
- Returning customers.
- Customer purchasing frequency.
- Customer revenue contribution.
- Average purchase value.
- Outstanding account balances.
- Customer retention indicators where measurable.

Sensitive customer data must remain permission-controlled.

Customer segmentation must use transparent, explainable
criteria.

## 7.6 Operational Performance

Operational analytics includes:

- Orders completed.
- Order fulfilment time.
- Printing job completion time.
- Delayed workflows.
- Task completion rates.
- Production throughput.
- Supplier delivery performance.
- Inventory receiving delays.

Operational metrics must use consistent definitions.

For example, an average printing completion time must
specify which job statuses define the beginning and end
of the measurement.

---

# 8. Analytics Explorer

Analytics Explorer is the interactive analysis environment.

It allows authorised users to investigate business data
without needing to write SQL or Python.

## 8.1 Explorer Layout

The proposed interface contains:

- Data Domain Panel.
- Dimension Selector.
- Metric Selector.
- Filter Builder.
- Date and Comparison Controls.
- Visualisation Canvas.
- Data Table.
- Evidence Panel.

## 8.2 Data Domains

The initial domains include:

- Sales.
- Products.
- Inventory.
- Customers.
- Finance.
- Procurement.
- Printing.
- Operations.

Only domains available to the business and user should
be displayed.

## 8.3 Dimensions

Examples of dimensions:

- Date.
- Month.
- Quarter.
- Branch.
- Department.
- Product.
- Product Category.
- Customer.
- Supplier.
- Employee.
- Transaction Type.
- Order Status.

## 8.4 Metrics

Examples:

- Revenue.
- Transaction Count.
- Units Sold.
- Gross Profit.
- Expenses.
- Outstanding Receivables.
- Stock Quantity.
- Stock Value.
- Order Completion Time.
- Printing Job Count.

Metric definitions must be controlled centrally.

Users must not be able to create ambiguous financial metrics
by combining incompatible measures.

## 8.5 Filter Builder

The Filter Builder supports:

- Date range.
- Branch.
- Department.
- Product category.
- Customer segment.
- Supplier.
- Employee.
- Transaction status.
- Order status.

Filter availability depends on the selected data domain.

## 8.6 Visualisation Types

V1 should support:

- Line charts.
- Bar charts.
- Stacked bar charts.
- Pie charts for suitable part-to-whole comparisons.
- KPI cards.
- Data tables.
- Basic trend comparisons.

Visualisations must include readable labels, units,
legends and accessible alternatives.

Charts must not imply precision or certainty beyond
the underlying data.

## 8.7 Drill-Down Analysis

Users may move from a summary to more detailed information.

Example:

Business Revenue
    |
    v
Revenue by Category
    |
    v
Revenue by Product
    |
    v
Individual Sales
    |
    v
Source Transaction

Drill-down access must respect permissions.

## 8.8 Save Analysis

Users may save an analysis with:

- Analysis name.
- Description.
- Data domain.
- Selected metrics.
- Dimensions.
- Filters.
- Visualisation configuration.
- Reporting period settings.
- Sharing scope.

Sharing scopes:

- Personal.
- Department.
- Organisation.

Saved analysis configuration must not grant access
to underlying data that the recipient cannot otherwise view.

---

# 9. Predictive Intelligence

Predictive Intelligence provides estimates about possible
future business conditions.

It must clearly distinguish forecasts from recorded results.

## 9.1 Sales Forecasting

The Sales Forecast workspace may display:

- Historical sales.
- Forecast sales.
- Forecast range.
- Forecast horizon.
- Trend direction.
- Confidence or uncertainty indicator.
- Important assumptions.

Example:

Historical sales:
K12,000
K14,500
K13,800
K16,000

Forecast:
K15,000–K17,500

This is an illustrative display only, not an actual
forecast from business records.

## 9.2 Demand Forecasting

Demand forecasting estimates future product demand.

It may consider:

- Historical sales.
- Sales frequency.
- Seasonal patterns.
- Stock availability.
- Recorded promotions.
- Known business events.
- Lead times where available.

The system should identify when there is insufficient
historical information to produce a reliable estimate.

## 9.3 Cash Flow Forecasting

Cash flow forecasting integrates with Finance.

It may consider:

- Opening cash position.
- Expected customer receipts.
- Recorded payment obligations.
- Supplier payments.
- Recurring expenses.
- Approved budgets.
- Known future commitments.

Forecasts must distinguish confirmed obligations
from estimated or uncertain amounts.

The BI Centre must not automatically schedule payments
or transfer funds.

## 9.4 Forecast Explanation

Every forecast should provide:

- Forecast period.
- Data period used.
- Model or calculation method.
- Important assumptions.
- Data completeness.
- Uncertainty.
- Known limitations.

Users should be able to inspect historical performance
alongside forecast results.

## 9.5 Forecast Limitations

Doku must not present a forecast as a guarantee.

If data is insufficient, inconsistent or unreliable,
the system must say so.

AI explanations must not invent reasons for predicted
changes.

---

# 10. Risk Intelligence

Risk Intelligence identifies conditions that may threaten
business performance or continuity.

## 10.1 Risk Categories

- Financial.
- Sales.
- Inventory.
- Procurement.
- Customer.
- Operational.
- Workforce.
- Equipment.
- Delivery.
- Data Quality.

## 10.2 Financial Risk Examples

- Increasing overdue receivables.
- Declining cash position.
- Rising operating expenses.
- Increasing supplier obligations.
- Persistent negative operating results.

## 10.3 Inventory Risk Examples

- Frequently unavailable products.
- Products approaching expiry where expiry tracking exists.
- Excessive slow-moving stock.
- Repeated stock discrepancies.
- Reorder delays.
- Supplier lead-time problems.

## 10.4 Operational Risk Examples

- Repeatedly delayed orders.
- Production bottlenecks.
- High exception volumes.
- Critical equipment failures.
- Excessive task backlogs.
- Dependence on a single operational resource.

## 10.5 Risk Details Panel

Each risk record should display:

- Risk reference.
- Risk category.
- Description.
- Severity.
- Detection date.
- Affected business area.
- Supporting evidence.
- Detection method.
- Confidence or certainty.
- Potential consequences.
- Suggested investigation.
- Assigned owner.
- Current status.

## 10.6 Risk Lifecycle

Detected
  |
  v
Under Review
  |
  +------> False Positive
  |
  v
Confirmed
  |
  v
Action Required
  |
  v
Mitigation in Progress
  |
  v
Resolved / Accepted

A risk must not be marked resolved simply because
an AI-generated recommendation was displayed.

## 10.7 Risk Scoring

V1 may use configurable rule-based risk scoring.

Risk scoring should consider:

- Likelihood.
- Potential impact.
- Data confidence.
- Time sensitivity.

The system must show the basis for a risk classification.

Risk scores must not be treated as objective certainty.

---

# 11. Opportunity Intelligence

Opportunity Intelligence identifies potential areas
where the business may improve or grow.

## 11.1 Opportunity Categories

- Revenue Growth.
- Product Expansion.
- Customer Growth.
- Pricing Review.
- Inventory Improvement.
- Operational Efficiency.
- Procurement Savings.
- Branch Expansion.
- Service Development.
- Marketing Opportunities.

## 11.2 Example Opportunities

### Product Opportunity

A product category has experienced increasing demand.

Doku may recommend reviewing stock availability
and supplier lead times.

### Customer Opportunity

Existing customers may be purchasing one product category
but not another related category.

Doku may recommend investigating possible cross-selling.

### Operational Opportunity

A recurring delay is occurring at a particular
production stage.

Doku may recommend reviewing workflow allocation
or equipment capacity.

### Procurement Opportunity

Repeated purchases are being made from several suppliers.

Doku may recommend comparing quotations and delivery
performance.

## 11.3 Opportunity Details

Each opportunity should include:

- Opportunity reference.
- Title.
- Description.
- Category.
- Supporting evidence.
- Estimated potential impact where calculable.
- Assumptions.
- Confidence.
- Risks and limitations.
- Suggested next steps.
- Related business records.
- Management decision.
- Current status.

Estimated impact must be clearly labelled as an estimate.

## 11.4 Opportunity Lifecycle

Identified
  |
  v
Under Review
  |
  +------> Rejected
  |
  v
Accepted for Investigation
  |
  v
Action Proposed
  |
  v
Approved
  |
  v
Implementation
  |
  v
Outcome Review
  |
  v
Completed

Acceptance of an opportunity is not the same as approval
to spend money or commit business resources.

Those actions must follow existing authority controls.

---

# 12. Report Studio

Report Studio allows users to create, configure and export
business reports.

## 12.1 Standard Reports

### Business Performance
- Business Performance Summary.
- Monthly Performance Report.
- Quarterly Performance Report.
- Annual Performance Report.

### Sales
- Daily Sales.
- Monthly Sales.
- Product Sales.
- Category Sales.
- Customer Sales.
- Sales by Branch.

### Finance
- Profit and Loss.
- Expense Analysis.
- Cash Flow.
- Receivables.
- Payables.

### Inventory
- Stock Valuation.
- Stock Movement.
- Slow-Moving Stock.
- Fast-Moving Stock.
- Reorder Analysis.

### Procurement
- Supplier Performance.
- Purchase History.
- Procurement Spending.
- Delivery Performance.

### Operations
- Operational Summary.
- Task Completion.
- Workflow Performance.
- Production Performance.
- Operational Exceptions.

## 12.2 Report Builder

Users may configure:

- Report title.
- Description.
- Data domain.
- Reporting period.
- Metrics.
- Grouping.
- Filters.
- Sorting.
- Charts.
- Tables.
- Summary text.

Report configuration must validate metric compatibility.

## 12.3 Report Output

V1 supports:

- On-screen preview.
- PDF export.
- CSV export where appropriate.
- Printing.

Exports must preserve reporting periods, units,
source information and important qualifications.

## 12.4 Report Templates

Doku should provide useful templates for small business
owners and managers.

Templates should be understandable without advanced
accounting or analytics knowledge.

---

# 13. Evidence Panel

The Evidence Panel is a fundamental part of Doku BI.

It allows users to inspect how an insight or metric
was produced.

## 13.1 Evidence Information

The panel should display:

- Insight or metric name.
- Source service.
- Source records or record references.
- Reporting period.
- Calculation definition.
- Data freshness.
- Data completeness.
- Assumptions.
- Exclusions.
- Method or model.
- Uncertainty where relevant.

## 13.2 Example

Insight:
"Product category revenue declined by 15%."

Evidence:

Source:
POS and Finance services.

Reporting period:
October compared with September.

Calculation:
Percentage change in net revenue.

Source records:
Authorised sales transactions and adjustments.

Data status:
Complete for the selected reporting period.

Interpretation:
The decline is concentrated in two product groups.

The user may open the underlying records if authorised.

## 13.3 Evidence Requirements

The Evidence Panel must distinguish:

- Directly recorded data.
- Derived calculations.
- AI interpretations.
- Forecast estimates.
- External reference information.

A user must not be led to believe that an AI interpretation
is a recorded business fact.

---

# 14. Doku BI Assistant

The BI Assistant is the conversational intelligence interface
for business analysis.

It integrates with the Doku Intelligence Platform.

## 14.1 Assistant Capabilities

The assistant may:

- Answer questions about business performance.
- Explain financial and operational metrics.
- Compare reporting periods.
- Investigate sales changes.
- Identify unusual patterns.
- Summarise product performance.
- Explain inventory trends.
- Prepare reports.
- Generate analytical views.
- Explain forecasts.
- Identify potential risks.
- Recommend areas for further investigation.

## 14.2 Example Interactions

User:
"How much did my business make last month?"

Doku:
The assistant must clarify or use the configured meaning
of "make", distinguishing revenue, gross profit and net profit.

It should display the relevant calculated figures and
their reporting period.

User:
"Which products are selling best?"

Doku:
The assistant may rank products by units sold or revenue.

It should identify which measure is being used.

User:
"Why are my expenses increasing?"

Doku:
The assistant may compare expense categories and periods,
identify the categories contributing to the increase,
and provide access to the underlying records.

It must not invent explanations that are not supported
by available evidence.

User:
"Where should I focus next month?"

Doku:
The assistant may prepare a prioritised management briefing
based on recorded performance, risks and opportunities.

Recommendations must identify assumptions and uncertainty.

## 14.3 Natural Language Analytics

Users should eventually be able to request analytical views
using ordinary language.

Example:

"Compare printing revenue and stationery sales over
the last six months."

The assistant should translate the request into a validated
analytics configuration.

The generated analysis must be inspectable and reproducible.

## 14.4 AI Restrictions

The BI Assistant cannot:

- Change authoritative financial records.
- Modify inventory balances.
- Approve procurement.
- Execute payments.
- Change business permissions.
- Alter source transactions.
- Present unsupported figures as facts.
- Hide incomplete or conflicting data.
- Claim a forecast is guaranteed.

AI-generated analysis must respect the user's data access
and business privacy permissions.

---

# 15. Saved Analyses and Personal Intelligence Workspaces

Users may save analytical work for repeated use.

## 15.1 Saved Analysis

Each saved analysis contains:

- Name.
- Description.
- Owner.
- Data domain.
- Metrics.
- Dimensions.
- Filters.
- Visualisation settings.
- Reporting period configuration.
- Sharing permissions.
- Created and updated timestamps.

## 15.2 Personal Intelligence Workspace

The BI Centre supports personal analytical workspaces.

Examples:

- Owner's Monthly Business Review.
- Branch Performance.
- Printing Performance.
- Inventory Investigation.
- Customer Analysis.
- Procurement Review.

## 15.3 Sharing

Sharing scopes:

- Personal.
- Department.
- Organisation.

Sharing an analysis configuration must not automatically
share private underlying data.

## 15.4 Workspace Profiles

Suggested profiles:

- Business Owner.
- Branch Manager.
- Finance Manager.
- Inventory Manager.
- Procurement Manager.
- Operations Manager.

These are recommended starting layouts, not fixed roles.

---

# 16. Business Benchmarking

Benchmarking is a future capability with important
privacy requirements.

Possible benchmarking categories:

- Product performance.
- Sales trends.
- Operational efficiency.
- Inventory turnover.
- Procurement performance.

Benchmarking between independent businesses must be
opt-in and subject to privacy-preserving aggregation.

Doku Prime must not receive unrestricted private business
records for benchmarking.

Any future benchmarking service must use approved
aggregated information and clearly disclose its methodology.

Benchmarking must not expose another business's
identifiable commercial information.

This capability is not required for V1.

---

# 17. BI Settings

The BI Settings workspace controls analytical preferences.

## 17.1 General Settings

- Default reporting period.
- Default comparison period.
- Default BI workspace.
- Preferred chart presentation.
- Number formatting.
- Currency presentation.
- Refresh preferences.

## 17.2 Metric Settings

- Metric definitions.
- Display names.
- Reporting categories.
- Approved calculation versions.
- Available dimensions.

Core financial definitions must not be casually changed
by ordinary users.

## 17.3 Forecast Settings

- Forecast horizon.
- Forecast display preferences.
- Minimum data requirements.
- Forecast notifications.
- Model availability.

Forecast model selection and deployment are controlled
by authorised platform administrators.

## 17.4 Report Settings

- Default report templates.
- Export preferences.
- Branding.
- Default date range.
- Report sharing rules.

## 17.5 Access Settings

- BI workspace access.
- Department-level access.
- Report sharing.
- Export permissions.
- Sensitive data access.

All settings must be governed by Doku Authority.

---

# 18. Data Domains and Service Integration

The BI Centre consumes data from authoritative Doku services.

| Data Domain | Source Service |
|---|---|
| Sales | POS |
| Financial records | Finance |
| Products | Inventory / Product Domain |
| Stock | Inventory |
| Customers | Customer Centre |
| Suppliers | Procurement |
| Purchase orders | Procurement |
| Printing jobs | Printing Centre |
| Tasks | Operations |
| Workflows | Owning workflow services |
| Employees | Identity / Organisation |
| Branches | Organisation |
| Marketing | Marketing Centre when enabled |
| Deliveries | Fleet & Logistics when enabled |

The BI Centre must not become the authoritative owner
of these source records.

## 18.1 Analytical Data Layer

For V1, the BI Centre should use controlled analytical
queries and approved reporting services.

It should not require a separate enterprise data warehouse
at the beginning of development.

The architecture must preserve the possibility of introducing:

- Reporting projections.
- Materialised analytical views.
- Dedicated analytical databases.
- Data warehouse infrastructure.
- Advanced streaming analytics.

These should be introduced only when scale and performance
justify them.

## 18.2 Metric Registry

A central Metric Registry is proposed.

It defines:

- Metric identifier.
- Display name.
- Description.
- Source service.
- Calculation method.
- Unit.
- Currency behaviour.
- Supported dimensions.
- Applicable filters.
- Version.
- Access requirements.

This prevents different screens from calculating
the same metric differently.

---

# 19. Proposed Backend API Specification

The following endpoints are conceptual examples.

All endpoints require authentication, validation and
permission enforcement.

## 19.1 BI Overview

GET /api/v1/bi/overview/

GET /api/v1/bi/kpis/

GET /api/v1/bi/performance-summary/

GET /api/v1/bi/insights/

## 19.2 Performance

GET /api/v1/bi/performance/sales/

GET /api/v1/bi/performance/finance/

GET /api/v1/bi/performance/products/

GET /api/v1/bi/performance/customers/

GET /api/v1/bi/performance/operations/

## 19.3 Analytics Explorer

GET /api/v1/bi/data-domains/

GET /api/v1/bi/metrics/

GET /api/v1/bi/dimensions/

POST /api/v1/bi/analytics/query/

GET /api/v1/bi/analytics/{analysis_id}/

POST /api/v1/bi/analytics/save/

## 19.4 Predictive Intelligence

GET /api/v1/bi/forecasts/

GET /api/v1/bi/forecasts/sales/

GET /api/v1/bi/forecasts/demand/

GET /api/v1/bi/forecasts/cash-flow/

GET /api/v1/bi/forecasts/{forecast_id}/

## 19.5 Risk and Opportunity Intelligence

GET /api/v1/bi/risks/

GET /api/v1/bi/risks/{risk_id}/

POST /api/v1/bi/risks/{risk_id}/review/

GET /api/v1/bi/opportunities/

GET /api/v1/bi/opportunities/{opportunity_id}/

POST /api/v1/bi/opportunities/{opportunity_id}/review/

## 19.6 Evidence

GET /api/v1/bi/evidence/{evidence_id}/

GET /api/v1/bi/metrics/{metric_id}/definition/

## 19.7 Reports

GET /api/v1/bi/reports/

POST /api/v1/bi/reports/generate/

GET /api/v1/bi/reports/{report_id}/

POST /api/v1/bi/reports/{report_id}/export/

## 19.8 Saved Analyses

GET /api/v1/bi/saved-analyses/

POST /api/v1/bi/saved-analyses/

PATCH /api/v1/bi/saved-analyses/{analysis_id}/

DELETE /api/v1/bi/saved-analyses/{analysis_id}/

The final API specification must define query limits,
validation, pagination, response schemas and audit behaviour.

---

# 20. KivyMD Component Architecture

Suggested package structure:

doku/
└── components/
    └── business_intelligence/
        ├── __init__.py
        ├── manifest.json
        ├── component.py
        │
        ├── navigation/
        │   ├── bi_navigation.py
        │   └── navigation_items.py
        │
        ├── command_bar/
        │   ├── bi_command_bar.py
        │   ├── date_selector.py
        │   └── filter_controls.py
        │
        ├── overview/
        │   ├── bi_overview.py
        │   ├── performance_cards.py
        │   ├── trend_panel.py
        │   └── intelligence_briefing.py
        │
        ├── performance/
        │   ├── business_performance.py
        │   ├── sales_performance.py
        │   ├── finance_performance.py
        │   ├── product_performance.py
        │   ├── customer_performance.py
        │   └── operational_performance.py
        │
        ├── analytics/
        │   ├── analytics_explorer.py
        │   ├── domain_selector.py
        │   ├── metric_selector.py
        │   ├── dimension_selector.py
        │   ├── filter_builder.py
        │   ├── visualisation_canvas.py
        │   └── drilldown_view.py
        │
        ├── predictive/
        │   ├── predictive_workspace.py
        │   ├── sales_forecast.py
        │   ├── demand_forecast.py
        │   └── cashflow_forecast.py
        │
        ├── risk/
        │   ├── risk_intelligence.py
        │   ├── risk_list.py
        │   └── risk_details.py
        │
        ├── opportunity/
        │   ├── opportunity_intelligence.py
        │   ├── opportunity_list.py
        │   └── opportunity_details.py
        │
        ├── evidence/
        │   └── evidence_panel.py
        │
        ├── reports/
        │   ├── report_studio.py
        │   ├── report_builder.py
        │   └── report_preview.py
        │
        ├── saved_analyses/
        │   ├── saved_analyses.py
        │   └── analysis_details.py
        │
        ├── assistant/
        │   └── bi_assistant.py
        │
        ├── settings/
        │   └── bi_settings.py
        │
        ├── services/
        │   ├── bi_api.py
        │   ├── analytics_service.py
        │   ├── metrics_service.py
        │   ├── forecast_service.py
        │   ├── evidence_service.py
        │   └── report_service.py
        │
        ├── state/
        │   └── bi_state.py
        │
        └── tests/
            ├── test_metrics.py
            ├── test_analytics.py
            ├── test_permissions.py
            ├── test_evidence.py
            └── test_forecasts.py

The UI must communicate with approved Django APIs.

Financial calculations and authoritative business data
must remain under their owning backend services.

---

# 21. Performance and Data Quality

BI queries can become expensive as business records grow.

The V1 implementation must include:

- Pagination for detailed records.
- Server-side filtering.
- Restricted query complexity.
- Appropriate database indexes.
- Query timeouts.
- Controlled aggregation.
- Caching where safe.
- Permission-aware caching.
- Clear loading and failure states.

## 21.1 Data Quality Indicators

The BI Centre should identify:

- Missing records.
- Incomplete reporting periods.
- Uncategorised expenses.
- Products without reliable cost information.
- Missing customer information.
- Unreconciled transactions.
- Delayed synchronisation.
- Inconsistent source data.

Data quality problems must be visible where they affect
analytical conclusions.

## 21.2 Data Completeness

A report should distinguish:

- Complete data.
- Partially complete data.
- Incomplete data.
- Unavailable data.

An incomplete reporting period must not be compared
as though it were a complete period without warning.

---

# 22. Offline and Synchronisation Behaviour

The BI Centre must support the Doku local-first architecture.

When offline:

- Previously retrieved reports may remain available.
- Cached dashboards may be displayed.
- Data freshness must be visible.
- New authoritative calculations may be unavailable.
- Forecasts must not silently use stale information.
- Pending synchronisation must be identified.

The BI Centre should prioritise essential business
operations over expensive analytical processing.

Large analytical jobs may be deferred until the local
system has sufficient resources or connectivity.

---

# 23. Security and Privacy

The BI Centre must follow Doku Security Architecture.

Requirements:

- Authenticated access.
- Role-based and contextual permissions.
- Business data isolation.
- Branch and department access controls.
- Sensitive customer data protection.
- Controlled report exports.
- Auditable analytical access where required.
- Secure saved analysis sharing.
- Permission-aware AI context.
- Privacy-controlled external AI processing.

Doku Prime must not receive unrestricted private
business data.

Any external AI analysis must pass through the established
Doku Privacy Gateway and applicable business permissions.

---

# 24. V1 Implementation Scope

The BI Centre must deliver useful intelligence without
requiring an advanced data science platform.

## 24.1 Included in V1

1. BI Overview.
2. Core business KPI cards.
3. Sales performance analysis.
4. Basic financial performance analysis.
5. Product performance analysis.
6. Basic customer performance analysis.
7. Basic operational performance analysis.
8. Date and comparison filters.
9. Basic Analytics Explorer.
10. Standard charts and tables.
11. Basic drill-down.
12. Standard business reports.
13. PDF and CSV export where appropriate.
14. Evidence Panel for important metrics.
15. Data freshness indicators.
16. Basic data quality warnings.
17. Saved personal analyses.
18. Basic AI-generated business summaries, where enabled.

## 24.2 Limited V1 Capabilities

These features may be included in a restricted form
where reliable data and methods are available:

- Basic sales forecasting.
- Basic demand forecasting.
- Cash flow projections from Finance.
- Rule-based risk identification.
- Simple opportunity recommendations.
- Natural language analytical queries.

They must not be represented as advanced predictive
capabilities without suitable validation.

## 24.3 Deferred Beyond V1

- Enterprise data warehouse.
- Advanced machine learning platform.
- Complex predictive models.
- Automated scenario optimisation.
- Cross-business benchmarking.
- Advanced market intelligence.
- Autonomous business strategy.
- Large-scale streaming analytics.
- Advanced self-service semantic modelling.
- Advanced multi-branch consolidation.
- Automated external data acquisition.

The architecture should preserve integration points
for future development.

---

# 25. Acceptance Criteria

The BI Centre V1 is acceptable when:

1. Authorised users can open the BI Centre.
2. The Overview displays valid business metrics.
3. Reporting periods can be selected.
4. Users can compare compatible reporting periods.
5. Sales analysis uses authoritative POS records.
6. Financial metrics use authoritative Finance records.
7. Product analysis uses Inventory and sales information.
8. Users can apply supported filters.
9. Users can view charts and detailed tables.
10. Users can drill down into permitted source records.
11. Important metrics expose their definitions and sources.
12. Data freshness is visible.
13. Incomplete data is clearly identified.
14. Standard reports can be generated.
15. Supported reports can be exported.
16. Saved analyses can be reopened.
17. AI-generated insights are distinguishable from facts.
18. Forecasts display assumptions and uncertainty.
19. Permissions are enforced by the backend.
20. Offline and cached states are clearly represented.
21. BI queries do not directly modify authoritative records.
22. The implementation passes automated tests.

---

# 26. Proposed UI and Architecture Decisions

The following decisions are proposed for formal review.
They are not considered accepted until explicitly approved.

| ID | Proposed Decision |
|---|---|
| BI-001 | BI Centre is the central business intelligence workspace. |
| BI-002 | All important metrics must be traceable to their source data. |
| BI-003 | The BI Centre consumes authoritative data from owning services. |
| BI-004 | Financial calculations remain deterministic and backend-controlled. |
| BI-005 | Facts, calculations, forecasts, interpretations and recommendations must be distinguishable. |
| BI-006 | BI supports progressive complexity. |
| BI-007 | Analytics Explorer is included in V1 in a controlled basic form. |
| BI-008 | Evidence Panel is a core BI capability. |
| BI-009 | Standard business reports are included in V1. |
| BI-010 | Forecasts must display assumptions and uncertainty. |
| BI-011 | Risk Intelligence begins with transparent rule-based detection. |
| BI-012 | Opportunity Intelligence provides evidence-backed recommendations. |
| BI-013 | AI may explain and recommend but cannot modify authoritative business records. |
| BI-014 | Saved Intelligence Workspaces support personal, departmental and organisational sharing. |
| BI-015 | Cross-business benchmarking is deferred and requires privacy-preserving opt-in aggregation. |
| BI-016 | V1 uses controlled analytical queries and reporting services rather than requiring a separate data warehouse. |
| BI-017 | The BI Centre supports offline cached reporting with visible freshness indicators. |
| BI-018 | All analytics respect Doku Identity, Organisation, Authority and Privacy services. |

---

# 27. Final Design Position

The Doku Business Intelligence Centre is the intelligence
and decision-support environment of the Doku Business Environment.

It transforms business records into understandable
performance information, analytical investigations,
forecasts, risk indicators and growth opportunities.

Its defining characteristics are:

- Evidence-based.
- Traceable.
- Explainable.
- Permission-controlled.
- Financially deterministic.
- Context-aware.
- AI-assisted.
- Human-governed.

The BI Centre must not merely tell a business owner
what happened.

It should help the owner understand why it happened,
what may happen next, what deserves attention and
which decisions are worth considering.

**The defining principle:**

Doku turns business information into business understanding,
and business understanding into better-informed decisions.
```

## **Next document in the UI specification sequence**

`DOKU_V1_ADMINISTRATION_AND_WORKFORCE_CENTRE_UI_SPECIFICATION.md`

This will define the workspace for managing employees, organisational structures, departments, roles, responsibilities, attendance, schedules, leave, workforce records, internal notices and administrative activities. It will also establish the human-workforce foundation needed for Doku's future Human–AI Collaborative Workforce.