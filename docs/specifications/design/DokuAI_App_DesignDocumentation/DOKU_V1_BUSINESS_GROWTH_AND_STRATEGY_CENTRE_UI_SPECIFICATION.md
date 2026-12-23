# **Doku V1 — Business Growth & Strategy Centre UI Specification**

**Filename:** `DOKU_V1_BUSINESS_GROWTH_AND_STRATEGY_CENTRE_UI_SPECIFICATION.md`

This specification defines the Business Growth & Strategy Centre as Doku's strategic planning and business development environment. It connects business objectives, market intelligence, growth opportunities, investment decisions, expansion projects and performance monitoring into one coordinated workspace.

The Centre is designed to help a business owner move from day-to-day operations to informed long-term decisions, while keeping strategic authority, financial commitments and business ownership firmly under human control.

````
# DOKU V1 — BUSINESS GROWTH & STRATEGY CENTRE UI SPECIFICATION

| Document Attribute | Specification |
|---|---|
| Document ID | DOKU-V1-UI-BGS-001 |
| Document Name | Business Growth & Strategy Centre UI Specification |
| Filename | DOKU_V1_BUSINESS_GROWTH_AND_STRATEGY_CENTRE_UI_SPECIFICATION.md |
| Product | Doku |
| Organisation | DokuAI |
| Version | 1.0 |
| Status | Design Specification |
| Target Platform | Windows Desktop — KivyMD |
| Backend | Local Django + Django REST Framework |
| Architecture | DPCA, DPIA, DCS, DIP and DAIS |
| Primary Users | Business Owners, Directors, Senior Managers, Strategy Managers |
| Document Type | V1 Desktop UI Design Specification |
| Priority | Future Capability |
| Dependencies | Business Profile, Organisation Management, Finance, Business Intelligence, Operations, Marketing, Customer, Procurement, Inventory, Administration, Project Management and Doku Intelligence |

---

# 1. DOCUMENT PURPOSE

## 1.1 Purpose

The Business Growth & Strategy Centre is Doku's strategic business development environment.

It provides business owners and authorised management personnel with the tools to understand their current business position, establish long-term objectives, investigate opportunities, evaluate risks, plan investments, manage strategic initiatives and monitor business growth.

The Centre connects operational information with long-term business planning.

Rather than treating business strategy as an isolated document or occasional management exercise, Doku makes strategy an ongoing, measurable and reviewable business activity.

The Centre should help answer questions such as:

- Where is the business today?
- Where does the business want to be in one, three or five years?
- What opportunities are available?
- Which markets or customer groups could the business serve?
- What should the business invest in?
- Can the business afford the proposed expansion?
- What resources and people are required?
- What risks could prevent the strategy from succeeding?
- Are current business activities moving the organisation towards its objectives?
- What should management prioritise next?

The Centre must make strategic planning accessible to small businesses without limiting its capabilities for larger organisations.

## 1.2 Product Position

The Business Growth & Strategy Centre is a native Doku Business Environment capability.

It is not:

- A standalone business plan document editor.
- A financial accounting application.
- A replacement for the Finance Centre.
- A replacement for Business Intelligence.
- A project management system operating independently of Doku.
- An automatic business investment or decision-making authority.

Instead, it coordinates strategic planning and connects it to the rest of the Doku environment.

## 1.3 Core Design Principle

**Doku provides the intelligence, evidence, analysis and planning tools. The authorised business owner or management authority retains control of strategic decisions.**

Doku may identify opportunities, compare scenarios, estimate potential outcomes and recommend actions.

It must not independently commit business funds, enter binding agreements, establish new branches, acquire assets, change ownership or make other consequential strategic decisions.

---

# 2. RELATIONSHIP WITH THE DOKU ECOSYSTEM

## 2.1 Strategic Position

The Business Growth & Strategy Centre sits above day-to-day business operations.

It uses information from the operational Centres to help management determine the future direction of the organisation.

```text
                 DOKU BUSINESS ENVIRONMENT
                           |
                           |
             BUSINESS GROWTH & STRATEGY
                           |
        +------------------+------------------+
        |                  |                  |
   Business Planning   Market Intelligence   Growth Strategy
        |                  |                  |
   Objectives           Research             Opportunities
   Targets              Competitors          Expansion
   Roadmaps             Customers            Investment
        |                  |                  |
        +------------------+------------------+
                           |
                    Strategic Projects
                           |
                    Execution & Delivery
                           |
             +-------------+-------------+
             |             |             |
           Finance      Operations     Marketing
             |             |             |
          Inventory     Workforce      Customers
             |             |             |
         Procurement    Production    Sales & POS
             |             |             |
             +-------------+-------------+
                           |
                 BUSINESS INTELLIGENCE
                           |
                 Performance & Monitoring
                           |
                 Strategic Review Cycle
````

## **2.2 Integration with Other Centres**

| Doku Centre                       | Relationship                                                                               |
| --------------------------------- | ------------------------------------------------------------------------------------------ |
| Command Centre                    | Displays strategic priorities, business objectives and major growth alerts.                |
| Business Intelligence Centre      | Supplies performance analysis, forecasts, trends and supporting evidence.                  |
| Finance Centre                    | Supplies financial position, budgets, cash flow, profitability and investment constraints. |
| Operations Centre                 | Supplies operational capacity, workflow performance and execution status.                  |
| Marketing Centre                  | Supports market development, customer acquisition and campaign strategy.                   |
| Customer Centre                   | Supplies customer trends, customer segments, retention and demand information.             |
| Inventory Centre                  | Supplies stock capacity, product performance and inventory requirements.                   |
| Procurement Centre                | Supports sourcing strategy, supplier capacity and purchasing implications.                 |
| Administration & Workforce Centre | Supports workforce planning, responsibilities and management capacity.                     |
| Organisation Management           | Supplies branch, department, entity and reporting structures.                              |
| Project Management capabilities   | Coordinates strategic initiatives and implementation activities.                           |
| Doku Intelligence                 | Assists with strategic research, analysis, recommendations and planning.                   |
| Integrations Centre               | Connects approved external research, market and business information services.             |
| Finance and Approval Workflows    | Enforces financial authority and approval requirements.                                    |

## **2.3 Separation of Responsibilities**

The Business Growth & Strategy Centre owns strategic planning records and strategic decision workflows.

Other Centres remain authoritative for their respective operational records.

Examples:

- A proposed new branch is recorded as a strategic initiative here.
- Its financial feasibility is evaluated using Finance Centre data.
- Its implementation is coordinated through project and operational workflows.
- Its organisation structure is configured through Organisation Management.
- Its actual sales and performance are monitored through Business Intelligence.

The Strategy Centre must not create duplicate financial, inventory, employee or customer records.

# **3. DESIGN OBJECTIVES**

The Centre must:

1. Make business planning understandable to non-specialists.
2. Support informal planning and formal strategic management.
3. Help owners define measurable business objectives.
4. Provide evidence-based market and competitor research.
5. Identify and evaluate business growth opportunities.
6. Support business expansion and diversification.
7. Provide investment and financial scenario analysis.
8. Connect strategy to operational execution.
9. Track strategic projects and milestones.
10. Monitor progress against business objectives.
11. Identify strategic risks and constraints.
12. Support multiple branches, departments and business entities.
13. Support different planning horizons.
14. Allow Doku Intelligence to assist without taking ownership of decisions.
15. Preserve historical strategic decisions and their supporting evidence.

# **4. TARGET USERS AND ACCESS LEVELS**

## **4.1 Primary Users**

### **Business Owner**

The primary strategic authority for an independently owned business.

Capabilities may include:

- Establishing business direction.
- Approving strategic plans.
- Creating business objectives.
- Reviewing growth opportunities.
- Evaluating investments.
- Approving expansion proposals.
- Assigning strategic responsibilities.
- Reviewing strategic performance.
- Approving major strategic changes.

### **Director / Executive**

For organisations with multiple directors or executive management.

Capabilities depend on assigned authority.

### **Strategy Manager**

Responsible for:

- Coordinating planning activities.
- Maintaining strategic objectives.
- Conducting research.
- Preparing recommendations.
- Monitoring strategic initiatives.
- Preparing management reviews.

### **Regional Manager**

Responsible for regional or multi-branch strategic implementation where authorised.

### **Department Manager**

Responsible for departmental objectives and strategic initiatives.

### **Financial Manager**

Supports:

- Investment evaluation.
- Financial projections.
- Budget feasibility.
- Capital requirements.
- Financial risk assessment.

Financial authority remains governed by the Finance Centre and Authority Service.

### **Doku Intelligence**

Provides analytical and planning assistance.

It does not become a human business decision-maker.

## **4.2 Access Control**

The Centre must distinguish between:

- Viewing strategic information.
- Creating strategic proposals.
- Editing strategic plans.
- Submitting recommendations.
- Approving strategic objectives.
- Approving investments.
- Authorising strategic expenditure.
- Activating strategic projects.
- Closing or cancelling strategic initiatives.

A person may have permission to prepare a proposal without having authority to approve it.

## **4.3 Example Role Permissions**

| Capability                  | Owner                   | Strategy Manager   | Department Manager | Analyst            |
| --------------------------- | ----------------------- | ------------------ | ------------------ | ------------------ |
| View organisation strategy  | Yes                     | Yes                | Scoped             | Scoped             |
| Create strategic objectives | Yes                     | Yes, if authorised | Departmental       | No                 |
| Edit strategic plans        | Yes                     | Yes, if authorised | Scoped             | No                 |
| Conduct market research     | Yes                     | Yes                | Scoped             | Yes, if authorised |
| Create growth proposals     | Yes                     | Yes                | Yes, scoped        | Yes, if authorised |
| Approve major investments   | According to authority  | No by default      | No by default      | No                 |
| Assign strategic projects   | Yes                     | If authorised      | Departmental       | No                 |
| View financial scenarios    | According to permission | Scoped             | Scoped             | Scoped             |
| Close strategic plans       | Yes                     | If authorised      | No by default      | No                 |

The table describes suggested role templates. Actual permissions must be configured through Doku Authority Service.

# **5. GLOBAL CENTRE LAYOUT**

## **5.1 Main Layout**

The Business Growth & Strategy Centre follows the established Doku V1 desktop shell.

```
+-----------------------------------------------------------------------+
| DOKU GLOBAL NAVIGATION                                                |
| Logo | Business Context | Branch | Command Bar | Notifications       |
+--------------------+--------------------------------------------------+
|                    |                                                  |
| STRATEGY           | BUSINESS GROWTH & STRATEGY CENTRE                 |
| NAVIGATION         |                                                  |
|                    | +----------------------------------------------+ |
| Overview           | | Strategic Overview                           | |
|                    | | Current Position | Objectives | Opportunities | |
| Planning           | +----------------------------------------------+ |
| Objectives         |                                                  |
| Business Plans     | +----------------------+-----------------------+ |
| Market Research    | | Strategic Priorities | Growth Opportunities   | |
| Competitors        | |                      |                       | |
| Opportunities      | +----------------------+-----------------------+ |
| Expansion          |                                                  |
| Investment         | +----------------------+-----------------------+ |
| Strategic Projects | | Strategic Projects   | Risk & Constraints    | |
| Performance        | |                      |                       | |
| Reviews            | +----------------------+-----------------------+ |
| Reports            |                                                  |
|                    | DOKU INTELLIGENCE ASSISTANT                       |
+--------------------+--------------------------------------------------+
```

## **5.2 Centre Navigation**

Primary navigation:

1. Overview
2. Business Planning
3. Objectives & Targets
4. Business Plans
5. Market Research
6. Competitor Intelligence
7. Growth Opportunities
8. Expansion & Diversification
9. Investment & Financial Scenarios
10. Strategic Projects
11. Risks & Constraints
12. Growth Performance
13. Strategy Reviews
14. Reports & Documents
15. Centre Settings

Navigation items must be permission-aware.

## **5.3 Global Strategy Command Bar**

The Command Bar supports:

- Search strategic records.
- Create business objective.
- Create strategic plan.
- Record a growth opportunity.
- Start market research.
- Create expansion proposal.
- Compare investment scenarios.
- Create strategic project.
- Generate strategic review.
- Ask Doku Intelligence.

Example conversational commands:

- "Help me develop a three-year growth plan."
- "Show our strongest growth opportunities."
- "Evaluate whether we can afford another branch."
- "Compare opening a new branch with expanding our current premises."
- "Prepare a business development strategy."
- "Show which strategic objectives are behind schedule."

Commands must respect the user's permissions and current organisation context.

# **6. STRATEGIC OVERVIEW DASHBOARD**

## **6.1 Purpose**

The Overview dashboard provides a consolidated view of the organisation's strategic position.

It should help management understand the relationship between current business performance and long-term ambitions.

## **6.2 Dashboard Regions**

### **A. Business Direction**

Displays:

- Current strategic plan.
- Business vision.
- Mission statement.
- Long-term direction.
- Current planning period.
- Strategic status.

### **B. Strategic Objectives**

Displays:

- Total active objectives.
- Objectives on track.
- Objectives requiring attention.
- Completed objectives.
- Delayed objectives.

### **C. Growth Opportunities**

Displays:

- Identified opportunities.
- Opportunities under investigation.
- Opportunities awaiting approval.
- Approved opportunities.
- Opportunities rejected or deferred.

### **D. Strategic Projects**

Displays:

- Active projects.
- Upcoming milestones.
- Delayed projects.
- Projects requiring management decisions.
- Projects awaiting funding.

### **E. Financial Growth Position**

Displays authorised financial indicators:

- Revenue trends.
- Profitability trends.
- Available investment budget.
- Capital commitments.
- Financial capacity indicators.
- Forecast uncertainty.

All financial values must be retrieved from authoritative Finance Centre records or approved financial scenario models.

### **F. Market Position**

Displays:

- Target market segments.
- Research activities.
- Competitor developments.
- Customer demand indicators.
- Market opportunities.
- Research confidence and freshness.

### **G. Strategic Risks**

Displays:

- High-priority risks.
- Emerging constraints.
- Financial exposure.
- Operational capacity limitations.
- External market threats.
- Unresolved strategic assumptions.

### **H. Doku Intelligence Briefing**

Provides a concise, evidence-linked explanation of:

- What is changing.
- What requires attention.
- What opportunities have emerged.
- What strategic objectives are at risk.
- What decisions may be required.

Recommendations must distinguish evidence from assumptions and forecasts.

## **6.3 Dashboard Perspectives**

The dashboard supports three perspectives:

| Perspective          | Purpose                                                     |
| -------------------- | ----------------------------------------------------------- |
| Strategic Overview   | Understand the organisation's overall direction.            |
| Growth Performance   | Review progress and measurable outcomes.                    |
| Management Attention | Identify risks, delayed initiatives and decisions required. |

Users can configure dashboard components through Workspace Manager.

# **7. BUSINESS PLANNING WORKSPACE**

## **7.1 Purpose**

The Business Planning workspace provides the main environment for developing and maintaining business plans.

It supports both simple business planning and formal strategic planning.

## **7.2 Planning Modes**

### **Simple Planning**

Designed for small businesses and individual owners.

Includes:

- Business goals.
- Current business position.
- Target customers.
- Products and services.
- Sales targets.
- Business improvement priorities.
- Basic financial expectations.
- Action plan.

### **Professional Planning**

Designed for established businesses.

Includes:

- Strategic analysis.
- Market positioning.
- Competitor analysis.
- Financial forecasts.
- Operational requirements.
- Workforce planning.
- Marketing strategy.
- Risk assessment.
- Implementation roadmap.

### **Advanced Strategic Planning**

Designed for larger organisations.

Includes:

- Corporate strategy.
- Multi-year objectives.
- Multi-branch planning.
- Departmental strategy.
- Capital allocation.
- Scenario modelling.
- Portfolio management.
- Strategic governance.
- Enterprise risk.
- Executive reporting.

Planning modes change the complexity of the interface, not the underlying authority or integrity of records.

## **7.3 Business Planning Lifecycle**

```
Planning Initiated
       |
       v
Current Position Assessment
       |
       v
Vision and Mission
       |
       v
Strategic Analysis
       |
       v
Objectives and Targets
       |
       v
Strategy Development
       |
       v
Financial and Resource Assessment
       |
       v
Risk Assessment
       |
       v
Management Review
       |
       v
Approval
       |
       v
Strategic Plan Activated
       |
       v
Execution and Monitoring
       |
       v
Periodic Review
       |
       v
Renew / Revise / Close
```

A plan may be returned for revision, suspended or replaced.

## **7.4 Planning Workspace Layout**

```
+-----------------------------------------------------------------------+
| BUSINESS PLAN: THREE-YEAR GROWTH PLAN                                 |
+---------------------+-------------------------------------------------+
| PLAN SECTIONS       | PLAN CONTENT                                    |
|                     |                                                 |
| Overview            | Business Direction                             |
| Business Profile    |                                                 |
| Current Position    | Current Business Position                      |
| Market Analysis     |                                                 |
| Objectives          | Strategic Objectives                          |
| Growth Strategy     |                                                 |
| Financial Plan      | Financial Projections                          |
| Operations Plan     |                                                 |
| Workforce Plan      | Required Resources                             |
| Risk Assessment     |                                                 |
| Implementation     | Milestones and Responsibilities                |
| Review              |                                                 |
|                     |                                                 |
+---------------------+-------------------------------------------------+
| Save | Review | Submit for Approval | Export | Doku Assistant         |
+-----------------------------------------------------------------------+
```

## **7.5 Business Plan Sections**

A business plan can contain:

1. Executive Summary.
2. Business Identity.
3. Business History.
4. Current Business Position.
5. Vision.
6. Mission.
7. Business Values.
8. Market Analysis.
9. Customer Analysis.
10. Competitor Analysis.
11. Products and Services.
12. Business Model.
13. Marketing Strategy.
14. Sales Strategy.
15. Operational Strategy.
16. Workforce Strategy.
17. Financial Plan.
18. Investment Requirements.
19. Risk Assessment.
20. Growth Strategy.
21. Implementation Roadmap.
22. Performance Measures.
23. Supporting Documents.

Sections are configurable according to business type and planning mode.

## **7.6 Business Plan Editor**

The editor supports:

- Structured sections.
- Rich text.
- Tables.
- Charts.
- Financial projections.
- Research references.
- Supporting attachments.
- AI-assisted drafting.
- Version history.
- Comments and review notes.
- Export to PDF and DOCX where supported.
- Printable business plans.

Doku Intelligence may draft and improve content, but users must review important assumptions, facts and financial projections.

## **7.7 Business Plan Versions**

Every approved plan must have a preserved version.

Version information includes:

- Plan identifier.
- Version number.
- Author.
- Created date.
- Review status.
- Approval history.
- Effective period.
- Change summary.
- Supporting evidence.

An updated plan must not silently overwrite the approved version.

# **8. VISION, MISSION AND BUSINESS DIRECTION**

## **8.1 Purpose**

This workspace defines the organisation's long-term direction.

## **8.2 Vision Management**

The business owner can establish:

- Vision statement.
- Long-term ambition.
- Desired market position.
- Desired customer impact.
- Geographic ambitions.
- Future business capabilities.

Example:

"To become a trusted provider of affordable stationery, printing and digital business services across the Southern Highlands."

This is an illustrative example, not a predefined Doku business objective.

## **8.3 Mission Management**

The mission describes:

- What the business does.
- Who it serves.
- What value it provides.
- How it delivers that value.
- What distinguishes its approach.

## **8.4 Business Values**

Users may define values such as:

- Customer service.
- Reliability.
- Affordability.
- Quality.
- Innovation.
- Integrity.
- Community contribution.
- Employee development.

Values may be connected to business policies and organisational objectives.

## **8.5 Strategic Direction**

Doku should allow management to establish strategic themes.

Examples:

- Increase profitability.
- Improve customer retention.
- Expand product range.
- Improve operational efficiency.
- Expand geographically.
- Develop online sales.
- Improve service quality.
- Build workforce capability.
- Strengthen financial stability.

Strategic themes provide a structure for objectives and initiatives.

# **9. OBJECTIVES AND TARGETS CENTRE**

## **9.1 Purpose**

The Objectives workspace translates broad business ambitions into measurable results.

## **9.2 Objective Structure**

Each objective should support:

| Field            | Description                                      |
| ---------------- | ------------------------------------------------ |
| Objective ID     | Unique identifier.                               |
| Objective Name   | Short description.                               |
| Strategic Theme  | Related strategic priority.                      |
| Description      | Explanation of the desired outcome.              |
| Business Scope   | Organisation, entity, branch or department.      |
| Owner            | Responsible person.                              |
| Start Date       | Planned commencement.                            |
| Target Date      | Expected completion.                             |
| Baseline         | Starting measurement.                            |
| Target           | Desired result.                                  |
| Measurement Unit | Currency, percentage, count, time or other unit. |
| Data Source      | Authoritative source of measurement.             |
| Review Frequency | Monitoring schedule.                             |
| Status           | Current objective status.                        |
| Evidence         | Supporting information.                          |

## **9.3 Objective Categories**

Examples:

- Financial.
- Customer.
- Market.
- Operational.
- Workforce.
- Technology.
- Product and Service.
- Expansion.
- Sustainability.
- Organisational Development.

## **9.4 Objective Measurement**

Doku should support:

- Numeric targets.
- Percentage targets.
- Financial targets.
- Milestone targets.
- Completion targets.
- Qualitative outcomes.
- Composite measures.

Each measure must define how progress is calculated.

For example:

Objective: Increase monthly revenue.

Baseline: PGK 20,000.

Target: PGK 30,000.

Target period: 12 months.

Measurement: Verified monthly revenue from Finance Centre records.

The system must not treat an aspirational target as actual performance.

## **9.5 Objective Relationships**

Objectives may be organised into a hierarchy.

```
ORGANISATIONAL OBJECTIVE
        |
        +---- Increase Business Revenue
        |           |
        |           +---- Improve Retail Sales
        |           |
        |           +---- Expand Printing Services
        |           |
        |           +---- Increase Wholesale Customers
        |
        +---- Improve Profitability
        |           |
        |           +---- Reduce Operating Costs
        |           |
        |           +---- Improve Product Margins
        |
        +---- Expand Market Presence
                    |
                    +---- Develop Online Presence
                    |
                    +---- Evaluate New Branches
```

A lower-level objective may contribute to multiple higher-level objectives where appropriate.

## **9.6 Objective Status**

Suggested statuses:

- Draft.
- Proposed.
- Awaiting Approval.
- Approved.
- Active.
- On Track.
- At Risk.
- Delayed.
- Completed.
- Suspended.
- Cancelled.
- Superseded.

Status must be derived from actual workflow conditions and authorised updates.

## **9.7 Objective Detail Workspace**

The objective detail screen contains:

- Objective description.
- Strategic alignment.
- Owner and responsibilities.
- Baseline and target.
- Progress chart.
- Supporting indicators.
- Linked projects.
- Linked risks.
- Milestones.
- Evidence.
- Activity history.
- Review notes.
- Doku Intelligence analysis.

## **9.8 Objective Reviews**

Management can review:

- Current progress.
- Performance against target.
- Delays.
- Resource constraints.
- New assumptions.
- Required changes.
- Corrective actions.

Every material review should be recorded.

# **10. MARKET RESEARCH CENTRE**

## **10.1 Purpose**

The Market Research workspace helps businesses understand their market, customers, demand, competitors and external conditions.

It should support research for both small local businesses and larger organisations.

## **10.2 Research Dashboard**

Displays:

- Active research projects.
- Completed research.
- Pending research.
- Market segments under investigation.
- Important findings.
- Research sources.
- Evidence freshness.
- Research confidence.
- Unresolved questions.

## **10.3 Research Project Creation**

A user can create a research project with:

- Research title.
- Research objective.
- Business question.
- Geographic scope.
- Industry or market.
- Target customer group.
- Research period.
- Required information.
- Research methods.
- Assigned personnel.
- Supporting documents.

Example:

"Investigate demand for school stationery and photocopying services in nearby communities."

## **10.4 Research Categories**

### **Market Size and Demand**

Investigate:

- Potential customers.
- Customer demand.
- Market size estimates.
- Market growth.
- Seasonal patterns.
- Geographic distribution.

### **Customer Research**

Investigate:

- Customer needs.
- Buying behaviour.
- Customer preferences.
- Price sensitivity.
- Customer satisfaction.
- Unmet demand.

### **Industry Research**

Investigate:

- Industry trends.
- New technologies.
- Regulatory changes.
- Supply conditions.
- Industry opportunities.
- Market threats.

### **Geographic Research**

Investigate:

- Local markets.
- Regional markets.
- Population and settlement patterns.
- Transport access.
- Customer distribution.
- Business location suitability.

### **Product and Service Research**

Investigate:

- New product demand.
- Service gaps.
- Product pricing.
- Customer acceptance.
- Supplier availability.
- Potential margins.

## **10.5 Research Methods**

Doku should support:

- Desk research.
- Customer surveys.
- Interviews.
- Observation.
- Existing business data analysis.
- Competitor observation.
- Supplier research.
- Public statistical information.
- External research services.
- User-supplied documents.

Research may be conducted manually or assisted by Doku Intelligence.

## **10.6 Research Source Register**

Every research finding should have traceable sources where available.

Source details include:

- Source title.
- Publisher or author.
- Source type.
- URL or document reference.
- Publication date.
- Access date.
- Geographic relevance.
- Research notes.
- Reliability assessment.
- Relevant findings.

Doku must distinguish:

1. Verified facts.
2. User-provided information.
3. Third-party estimates.
4. AI-generated interpretations.
5. Unverified assumptions.

AI-generated content must not be presented as independently verified market evidence.

## **10.7 Research Findings**

Findings may be organised into:

- Market observations.
- Customer insights.
- Demand estimates.
- Competitive conditions.
- Opportunities.
- Risks.
- Uncertainties.
- Recommendations.

Each finding may be linked to a business objective or growth opportunity.

## **10.8 Research Confidence**

Doku may display a confidence assessment based on:

- Source quality.
- Source independence.
- Data freshness.
- Geographic relevance.
- Sample size.
- Methodology.
- Consistency between sources.

A confidence label must not imply statistical certainty where the research does not support it.

## **10.9 PNG Market Research Considerations**

For businesses operating in Papua New Guinea, the Centre should support research involving:

- Local and provincial markets.
- District and LLG-level markets.
- Rural and urban customer access.
- Transport and distribution challenges.
- Seasonal demand.
- Import dependence.
- Supplier availability.
- Local purchasing power.
- Infrastructure constraints.
- Regional business opportunities.

Country-specific statistics, laws and market information must be sourced and verified.

Doku must not fabricate local population, economic, tax or market figures.

# **11. COMPETITOR INTELLIGENCE WORKSPACE**

## **11.1 Purpose**

This workspace helps authorised users understand competitive conditions.

## **11.2 Competitor Register**

A competitor record may contain:

- Competitor name.
- Business type.
- Location.
- Products and services.
- Target customers.
- Price observations.
- Market position.
- Public online presence.
- Strengths.
- Weaknesses.
- Observed developments.
- Research sources.
- Last reviewed date.

## **11.3 Competitor Categories**

- Direct competitors.
- Indirect competitors.
- Substitute services.
- Potential new entrants.
- Online competitors.
- Regional competitors.

## **11.4 Competitor Comparison**

Users can compare selected competitors by:

| Comparison Area  | Example Information                              |
| ---------------- | ------------------------------------------------ |
| Products         | Range and availability                           |
| Pricing          | Publicly observed prices                         |
| Customer Service | Publicly available or user-recorded observations |
| Location         | Geographic accessibility                         |
| Online Presence  | Website and social media                         |
| Delivery         | Publicly known delivery capability               |
| Market Position  | Evidence-supported assessment                    |
| Differentiation  | Identified competitive advantages                |

## **11.5 Competitive Intelligence Rules**

Doku must:

- Use lawful and appropriately obtained information.
- Respect website terms and access restrictions.
- Avoid unauthorised account access.
- Avoid collecting confidential competitor information.
- Record source and observation dates.
- Distinguish facts from estimates.
- Avoid presenting rumours as verified information.

Competitor information must not be used to generate defamatory or unsupported claims.

## **11.6 Competitor Activity Monitoring**

Where approved sources are available, Doku may monitor:

- Public product announcements.
- Public pricing changes.
- New branch announcements.
- Website changes.
- Public campaigns.
- Publicly announced services.

Automated monitoring must respect provider policies, legal restrictions and configured collection limits.

# **12. GROWTH OPPORTUNITIES CENTRE**

## **12.1 Purpose**

The Growth Opportunities workspace captures, evaluates, prioritises and manages potential business development opportunities.

Opportunities may originate from:

- Business owners.
- Employees.
- Customers.
- Market research.
- Competitor analysis.
- Business Intelligence.
- Doku Intelligence.
- Suppliers.
- External business advisers.

## **12.2 Opportunity Categories**

### **Market Expansion**

Examples:

- Enter a new geographic market.
- Serve another customer segment.
- Establish a new branch.
- Develop wholesale distribution.

### **Product Expansion**

Examples:

- Introduce new product categories.
- Expand existing product ranges.
- Introduce complementary products.

### **Service Expansion**

Examples:

- Add printing services.
- Offer document preparation.
- Introduce scanning and digital services.
- Offer delivery.

### **Digital Expansion**

Examples:

- Develop an online presence.
- Launch e-commerce.
- Introduce online customer ordering.
- Develop digital customer services.

### **Operational Improvement**

Examples:

- Improve stock control.
- Improve production efficiency.
- Reduce operating costs.
- Improve supplier arrangements.

### **Partnerships**

Examples:

- Establish supplier partnerships.
- Develop distribution partnerships.
- Introduce service partnerships.
- Explore institutional supply arrangements.

### **Diversification**

Examples:

- Enter another industry.
- Introduce a new business model.
- Develop a separate business activity.

## **12.3 Opportunity Register**

The opportunity register contains:

- Opportunity ID.
- Name.
- Category.
- Description.
- Origin.
- Market.
- Estimated value.
- Required investment.
- Expected benefits.
- Risks.
- Strategic alignment.
- Supporting evidence.
- Responsible person.
- Current status.
- Review date.

## **12.4 Opportunity Lifecycle**

```
Identified
    |
    v
Recorded
    |
    v
Initial Screening
    |
    +------ Rejected / Archived
    |
    v
Research
    |
    v
Feasibility Assessment
    |
    v
Financial Evaluation
    |
    v
Risk Assessment
    |
    v
Management Review
    |
    +------ Deferred
    |
    +------ Rejected
    |
    v
Approved for Development
    |
    v
Strategic Project Created
    |
    v
Implementation
    |
    v
Outcome Evaluation
```

An opportunity being approved for further investigation does not mean the business has approved its investment.

## **12.5 Opportunity Scoring**

Doku may support a configurable evaluation model.

Potential dimensions:

- Strategic alignment.
- Customer demand.
- Market potential.
- Financial attractiveness.
- Operational feasibility.
- Resource availability.
- Risk exposure.
- Time to benefit.
- Competitive advantage.

A scoring model must expose its criteria and weights.

Doku must not present a composite score as an objective fact.

Users must be able to inspect and modify assessment assumptions where authorised.

## **12.6 Opportunity Comparison**

Users can compare opportunities side by side.

Example:

| Factor                 | New Product Range | New Branch  | Online Sales |
| ---------------------- | ----------------- | ----------- | ------------ |
| Initial Investment     | Estimate          | Estimate    | Estimate     |
| Operational Complexity | Low/Medium/High   | Medium/High | Medium       |
| Market Potential       | Assessed          | Assessed    | Assessed     |
| Time to Implement      | Estimate          | Estimate    | Estimate     |
| Risk                   | Assessed          | Assessed    | Assessed     |
| Strategic Alignment    | Score             | Score       | Score        |

All values must be based on available evidence or clearly labelled estimates.

# **13. EXPANSION & DIVERSIFICATION CENTRE**

## **13.1 Purpose**

This workspace supports the evaluation and planning of business expansion.

It must connect expansion proposals with organisation structure, finance, operations, workforce, procurement and other relevant Centres.

## **13.2 Expansion Types**

### **Geographic Expansion**

- New branch.
- New retail location.
- New service location.
- Regional expansion.
- New warehouse.
- New distribution location.

### **Operational Expansion**

- Larger premises.
- Additional equipment.
- Increased production capacity.
- Extended operating hours.
- Additional workforce.

### **Product and Service Expansion**

- New product categories.
- New services.
- New production capabilities.
- New customer segments.

### **Digital Expansion**

- Website.
- Online catalogue.
- E-commerce.
- Digital customer ordering.
- Online marketing.

### **Corporate Expansion**

- New legal entity.
- Subsidiary.
- Joint venture.
- Partnership.
- Acquisition proposal.
- Franchise or licensing model.

Corporate structures require appropriate legal and professional review.

## **13.3 Expansion Proposal**

Each proposal includes:

1. Proposal name.
2. Expansion type.
3. Business justification.
4. Strategic objective.
5. Target location or market.
6. Expected benefits.
7. Required investment.
8. Expected operating costs.
9. Revenue assumptions.
10. Required resources.
11. Staffing requirements.
12. Supplier requirements.
13. Infrastructure requirements.
14. Implementation timeline.
15. Risks.
16. Legal and regulatory considerations.
17. Supporting evidence.
18. Approval requirements.

## **13.4 Branch Expansion Workspace**

A branch proposal should support:

- Proposed branch name.
- Geographic location.
- Premises requirements.
- Target customers.
- Product and service range.
- Estimated customer demand.
- Initial stock requirements.
- Equipment requirements.
- Workforce requirements.
- Management structure.
- Expected revenue.
- Expected operating expenses.
- Startup investment.
- Cash flow requirements.
- Proposed opening date.

The proposal remains separate from the actual branch record until the relevant approval and organisation-creation process is completed.

## **13.5 Location Evaluation**

Doku may help compare proposed business locations using:

- Customer accessibility.
- Geographic coverage.
- Nearby businesses.
- Competitor presence.
- Transport access.
- Premises suitability.
- Utility availability.
- Distribution costs.
- Rent or acquisition cost.
- Local market demand.

Map and location providers are optional integrations.

Location recommendations must identify their data sources and assumptions.

## **13.6 Expansion Readiness Assessment**

A readiness assessment may evaluate:

- Financial capacity.
- Management capacity.
- Workforce readiness.
- Operational maturity.
- Supplier reliability.
- Inventory capacity.
- Technology readiness.
- Legal and regulatory requirements.
- Risk exposure.

The result should be a transparent readiness assessment, not an automatic approval or guarantee of success.

## **13.7 Expansion Implementation**

Once authorised, an approved proposal can create linked implementation work.

Possible activities:

- Establish organisation branch.
- Secure premises.
- Acquire equipment.
- Register required business activities.
- Establish supplier relationships.
- Recruit and assign employees.
- Configure inventory.
- Establish cash management.
- Configure POS.
- Prepare marketing.
- Test operations.
- Open branch.

Each activity must be managed by its owning Centre or approved project workflow.

# **14. INVESTMENT & FINANCIAL SCENARIO CENTRE**

## **14.1 Purpose**

This workspace helps management understand the financial implications of proposed strategic decisions.

It provides scenario modelling, investment comparisons and financial feasibility analysis.

It does not replace the Finance Centre or independently execute financial transactions.

## **14.2 Investment Categories**

- New business premises.
- Branch establishment.
- Equipment acquisition.
- Printing machinery.
- Vehicles.
- Inventory expansion.
- Technology infrastructure.
- Digital services.
- Marketing investment.
- Workforce development.
- Business acquisition.
- Product development.

## **14.3 Investment Scenario Builder**

The scenario builder supports:

- Initial investment.
- Recurring operating costs.
- Expected revenue.
- Expected sales volume.
- Gross margin.
- Staffing costs.
- Rent.
- Utilities.
- Transport.
- Maintenance.
- Financing costs.
- Tax assumptions.
- Working capital.
- Depreciation assumptions.
- Forecast period.

Country-specific tax and accounting assumptions must come from verified financial configuration, not arbitrary AI-generated values.

## **14.4 Scenario Types**

### **Conservative Scenario**

Uses cautious assumptions.

### **Expected Scenario**

Uses the best-supported planning assumptions.

### **Optimistic Scenario**

Explores a favourable outcome.

### **Custom Scenario**

Allows authorised users to define their own assumptions.

These scenarios are planning tools, not predictions of guaranteed outcomes.

## **14.5 Scenario Comparison**

Example:

| Indicator                 | Conservative | Expected   | Optimistic  |
| ------------------------- | ------------ | ---------- | ----------- |
| Initial Investment        | PGK 80,000   | PGK 80,000 | PGK 80,000  |
| Monthly Revenue           | PGK 18,000   | PGK 25,000 | PGK 33,000  |
| Monthly Operating Costs   | PGK 15,000   | PGK 17,000 | PGK 20,000  |
| Monthly Operating Surplus | PGK 3,000    | PGK 8,000  | PGK 13,000  |
| Annual Operating Surplus  | PGK 36,000   | PGK 96,000 | PGK 156,000 |

**Illustrative figures only.** These figures are not a recommendation or verified forecast.

## **14.6 Financial Analysis**

Where sufficient data is available, the Centre may calculate:

- Startup capital requirement.
- Monthly operating costs.
- Gross profit.
- Operating surplus.
- Cash flow.
- Break-even point.
- Payback period.
- Return on investment.
- Net present value.
- Internal rate of return.
- Debt servicing requirements.
- Working capital requirements.

Advanced financial metrics must display:

- Calculation methodology.
- Inputs.
- Assumptions.
- Time period.
- Currency.
- Limitations.

## **14.7 Break-Even Analysis**

The Centre may estimate the sales volume or revenue needed to cover relevant costs.

For a simplified contribution-margin model:

Break-even units:

Fixed Costs / (Selling Price per Unit - Variable Cost per Unit)

The calculation must use properly defined cost and pricing inputs.

The interface should explain the calculation in understandable language.

## **14.8 Sensitivity Analysis**

Users may change assumptions to understand their effects.

Examples:

- What happens if sales are 20% lower?
- What happens if rent increases?
- What happens if supplier prices rise?
- What happens if the project takes three months longer?
- What happens if equipment maintenance costs increase?
- What happens if customer demand grows more slowly?

Doku should show the effect on cash flow, profitability and project viability.

## **14.9 Funding and Financing Scenarios**

The Centre may support planning for:

- Owner capital.
- Retained earnings.
- Bank loans.
- Asset finance.
- Investor capital.
- Partner contributions.
- Supplier credit.
- Other financing arrangements.

These are planning categories, not integrated loan applications or financial offers.

Financing terms must be supplied from verified offers or user-entered assumptions.

## **14.10 Investment Approval**

Investment scenarios may proceed through:

```
Draft Scenario
      |
      v
Financial Assessment
      |
      v
Risk Assessment
      |
      v
Management Review
      |
      v
Approval Request
      |
      v
Authorised Decision
      |
      +------ Rejected
      |
      +------ Deferred
      |
      v
Approved Investment Proposal
      |
      v
Implementation Project
```

Approval of an investment proposal does not itself execute a payment, loan, purchase or contract.

Those actions remain under their respective financial and operational controls.

# **15. STRATEGIC PROJECTS WORKSPACE**

## **15.1 Purpose**

Strategic Projects connects approved business strategies to actual implementation.

A strategic project is a coordinated body of work intended to achieve a defined business outcome.

Examples:

- Establish a second branch.
- Introduce new printing machinery.
- Launch an online store.
- Expand wholesale distribution.
- Implement a new inventory process.
- Introduce a new service category.
- Improve customer retention.

## **15.2 Project Register**

The register displays:

- Project ID.
- Project name.
- Strategic objective.
- Project sponsor.
- Project manager.
- Priority.
- Planned start.
- Target completion.
- Budget.
- Current expenditure.
- Project status.
- Overall progress.
- Major risks.

## **15.3 Project Workspace**

```
+-----------------------------------------------------------------------+
| STRATEGIC PROJECT: NEW BRANCH ESTABLISHMENT                           |
+-----------------------------------------------------------------------+
| Overview | Scope | Tasks | Milestones | Budget | Risks | Documents    |
+-----------------------------------------------------------------------+
| PROJECT STATUS                                                       |
|                                                                       |
| Progress: [Progress Indicator]                                        |
| Budget: PGK ...                                                       |
| Planned Completion: ...                                               |
| Project Owner: ...                                                    |
+-----------------------------------------------------------------------+
| MILESTONES                                                            |
|                                                                       |
| [ ] Location Assessment                                               |
| [ ] Premises Approval                                                 |
| [ ] Equipment Acquisition                                             |
| [ ] Workforce Preparation                                             |
| [ ] Inventory Setup                                                   |
| [ ] Operational Testing                                               |
| [ ] Branch Opening                                                    |
+-----------------------------------------------------------------------+
| Risks | Decisions Required | Recent Activity                          |
+-----------------------------------------------------------------------+
```

## **15.4 Project Components**

Each strategic project may contain:

- Project charter.
- Scope.
- Business justification.
- Objectives.
- Deliverables.
- Work breakdown.
- Tasks.
- Milestones.
- Schedule.
- Budget.
- Resource plan.
- Risk register.
- Dependencies.
- Approvals.
- Supporting documents.
- Completion criteria.

## **15.5 Project Statuses**

- Draft.
- Proposed.
- Awaiting Approval.
- Approved.
- Planned.
- Active.
- On Hold.
- At Risk.
- Delayed.
- Completed.
- Cancelled.
- Closed.

## **15.6 Project Views**

Supported views:

- Project List.
- Kanban Board.
- Timeline.
- Gantt-style Schedule.
- Milestone View.
- Resource View.
- Budget View.
- Risk View.
- Portfolio Overview.

The availability of advanced project scheduling may be staged according to V1 scope.

## **15.7 Project Portfolio**

Management can view all strategic projects together.

Portfolio indicators include:

- Total active projects.
- Total approved investment.
- Planned versus actual expenditure.
- Projects on schedule.
- Delayed projects.
- Projects at risk.
- Expected strategic benefits.
- Resource conflicts.

## **15.8 Project Closure**

A completed project should record:

- Completion date.
- Deliverables.
- Final cost.
- Variance from budget.
- Outcomes achieved.
- Objectives supported.
- Outstanding issues.
- Lessons learned.
- Final approval.

A project being marked completed does not automatically mean its strategic objective has been achieved.

The objective must be evaluated separately using its defined performance measures.

# **16. STRATEGIC RISK AND CONSTRAINTS WORKSPACE**

## **16.1 Purpose**

The Risk & Constraints workspace identifies factors that could affect business strategy and growth.

It complements the wider Doku security, financial and operational risk capabilities.

## **16.2 Risk Categories**

- Financial risk.
- Market risk.
- Competitive risk.
- Operational risk.
- Workforce risk.
- Supplier risk.
- Technology risk.
- Infrastructure risk.
- Legal and regulatory risk.
- Environmental risk.
- Reputational risk.
- Expansion risk.
- Project delivery risk.

## **16.3 Risk Register**

Each risk contains:

- Risk ID.
- Risk title.
- Description.
- Category.
- Related objective.
- Related project.
- Cause.
- Potential impact.
- Likelihood.
- Severity.
- Overall assessment.
- Risk owner.
- Mitigation strategy.
- Review date.
- Current status.
- Supporting evidence.

## **16.4 Risk Evaluation**

The system may use configurable likelihood and impact scales.

Example:

| Likelihood     | Description                                |
| -------------- | ------------------------------------------ |
| Rare           | Unlikely under current conditions          |
| Unlikely       | Could occur but is not expected            |
| Possible       | Could reasonably occur                     |
| Likely         | Expected under current conditions          |
| Almost Certain | Expected to occur frequently or imminently |

Impact levels:

- Insignificant.
- Minor.
- Moderate.
- Major.
- Critical.

The resulting risk matrix must be configurable and transparent.

## **16.5 Risk Mitigation**

A mitigation plan may include:

- Preventive actions.
- Contingency arrangements.
- Resource requirements.
- Responsible personnel.
- Review dates.
- Escalation conditions.
- Residual risk assessment.

## **16.6 Strategic Constraints**

Constraints may include:

- Insufficient capital.
- Limited workforce.
- Unavailable premises.
- Supplier limitations.
- Infrastructure limitations.
- Transport difficulties.
- Technology constraints.
- Regulatory requirements.
- Limited management capacity.

Doku should distinguish a risk from an existing constraint.

A risk is an uncertain event or condition. A constraint is a current limitation affecting execution.

# **17. GROWTH PERFORMANCE WORKSPACE**

## **17.1 Purpose**

The Growth Performance workspace monitors whether the business is achieving its strategic objectives.

It connects strategic targets to actual business results.

## **17.2 Performance Categories**

- Revenue growth.
- Profitability.
- Cash flow.
- Customer acquisition.
- Customer retention.
- Market expansion.
- Product development.
- Service development.
- Branch performance.
- Operational efficiency.
- Workforce development.
- Digital growth.

## **17.3 Performance Dashboard**

Displays:

- Strategic objective progress.
- Actual versus target.
- Historical trends.
- Forecast trends.
- Performance by branch.
- Performance by department.
- Performance by strategic theme.
- Delayed objectives.
- Emerging risks.

## **17.4 Performance Measurement**

Each KPI must define:

- Name.
- Description.
- Formula.
- Measurement unit.
- Source.
- Reporting period.
- Baseline.
- Target.
- Actual value.
- Responsible owner.

The Centre should retrieve actual values from the authoritative source.

For example:

| KPI                  | Source                 |
| -------------------- | ---------------------- |
| Monthly Revenue      | Finance Centre         |
| Gross Profit         | Finance Centre         |
| Inventory Turnover   | Inventory / BI         |
| Customer Retention   | Customer Centre / BI   |
| Printing Job Volume  | Printing Centre        |
| Delivery Performance | Logistics capabilities |
| Project Completion   | Strategic Projects     |

## **17.5 Performance Trends**

Users may view:

- Daily.
- Weekly.
- Monthly.
- Quarterly.
- Annually.
- Custom periods.

Comparisons may include:

- Actual versus target.
- Current versus previous period.
- Current versus baseline.
- Branch versus organisation.
- Actual versus forecast.

## **17.6 Performance Explanations**

Doku Intelligence may explain performance changes.

Example:

"Monthly revenue increased compared with the previous period. The largest contribution came from printing services. However, operating costs also increased, reducing the improvement in operating surplus."

Every explanation should reference the underlying metrics and reporting period.

## **17.7 Forecasting**

Forecasts must distinguish:

- Actual values.
- Budget values.
- Forecast values.
- Scenario values.
- Targets.

Forecasts should expose:

- Data period.
- Model or method.
- Assumptions.
- Confidence or uncertainty.
- Missing data.
- Limitations.

Doku must never display forecasts as confirmed future results.

# **18. STRATEGY REVIEW WORKSPACE**

## **18.1 Purpose**

The Strategy Review workspace provides a formal environment for periodic strategic assessment.

It supports management meetings, quarterly reviews and annual business planning.

## **18.2 Review Types**

- Monthly strategic review.
- Quarterly business review.
- Half-year review.
- Annual strategic review.
- Project review.
- Expansion review.
- Investment review.
- Special management review.

## **18.3 Review Preparation**

Doku may prepare a review pack containing:

- Current strategic plan.
- Objective progress.
- KPI performance.
- Financial position.
- Market developments.
- Opportunity register.
- Strategic project status.
- Risk register.
- Decisions pending.
- Previous review actions.

The pack must clearly identify its reporting date and data freshness.

## **18.4 Review Meeting Workspace**

Supports:

- Meeting agenda.
- Participants.
- Strategic issues.
- Performance findings.
- Management discussion notes.
- Decisions.
- Assigned actions.
- Due dates.
- Supporting evidence.

## **18.5 Review Outcomes**

A review may result in:

- Continue current strategy.
- Modify objectives.
- Change targets.
- Add new opportunities.
- Suspend initiatives.
- Approve further research.
- Request revised financial scenarios.
- Reallocate authorised resources.
- Propose a new strategic plan.

Changes requiring approval must enter the appropriate approval workflow.

## **18.6 Strategy Review History**

All completed reviews must remain accessible.

The history includes:

- Review period.
- Participants.
- Reviewed plan version.
- Findings.
- Decisions.
- Assigned actions.
- Approval records.
- Supporting documents.

# **19. BUSINESS ADVISORY AND GROWTH INTELLIGENCE**

## **19.1 Purpose**

Doku Intelligence acts as a business growth adviser within the Centre.

It assists users in interpreting business performance, identifying opportunities, understanding constraints and developing strategic options.

It is an advisory capability, not an autonomous business owner.

## **19.2 Intelligence Capabilities**

Doku Intelligence may:

- Analyse business performance.
- Identify possible growth opportunities.
- Review strategic objectives.
- Suggest business improvements.
- Compare expansion options.
- Explain financial scenarios.
- Identify resource constraints.
- Analyse customer trends.
- Summarise market research.
- Assist with business plans.
- Prepare strategic review reports.
- Identify conflicting objectives.
- Highlight unsupported assumptions.
- Suggest research questions.
- Monitor approved strategic indicators.

## **19.3 Strategic Advisory Interface**

The assistant should provide:

- User question.
- Relevant business context.
- Supporting evidence.
- Analysis.
- Alternative options.
- Potential benefits.
- Potential risks.
- Assumptions.
- Confidence limitations.
- Recommended next steps.

## **19.4 Example Interaction**

User:

"Should I open another stationery and printing shop?"

Doku:

"Opening another location may increase market coverage, but the decision depends on customer demand, available capital, management capacity and the expected operating costs.

I can help evaluate the proposal by examining:

1. Current business profitability.
2. Available working capital.
3. Demand in the proposed location.
4. Competitor presence.
5. Expected rent and operating costs.
6. Required equipment and stock.
7. Staffing and management requirements.
8. Expected sales and break-even period.

The assessment will distinguish verified business data from estimates and assumptions."

Doku may then offer to create an expansion proposal.

## **19.5 Advisory Modes**

### **Explain**

Explains business information and strategic concepts.

### **Analyse**

Investigates available evidence.

### **Recommend**

Provides potential courses of action.

### **Plan**

Develops a structured strategic plan.

### **Monitor**

Monitors approved objectives and strategic indicators.

### **Coordinate**

Creates or coordinates authorised tasks and projects.

The mode must not bypass user permissions or approval requirements.

## **19.6 Human Approval**

Doku Intelligence must not independently:

- Approve major investments.
- Commit business funds.
- Acquire or sell business assets.
- Establish or close a branch.
- Enter contracts.
- Change business ownership.
- Change legal structures.
- Hire or dismiss employees.
- Change employee salaries.
- Alter its own permissions.
- Approve its own recommendations.

Consequential actions require authorised human approval.

# **20. STRATEGIC DOCUMENTS AND REPORTS**

## **20.1 Purpose**

The Reports & Documents workspace manages strategic documents produced or referenced by the Centre.

## **20.2 Document Categories**

- Business plans.
- Strategic plans.
- Growth proposals.
- Market research reports.
- Competitor reports.
- Expansion feasibility studies.
- Investment assessments.
- Strategic project reports.
- Risk assessments.
- Management review reports.
- Annual business reports.
- Board or executive papers.

## **20.3 Document Generation**

Doku may generate documents using approved business information.

Users can:

- Select a template.
- Choose reporting period.
- Select relevant objectives.
- Include financial analysis.
- Include charts.
- Include research findings.
- Include supporting documents.
- Review generated content.
- Edit and approve the final report.

## **20.4 Export Formats**

Where supported:

- PDF.
- DOCX.
- XLSX for structured data and scenario tables.
- CSV for tabular data.
- Internal Doku document format.

## **20.5 Document Governance**

Documents must support:

- Ownership.
- Access permissions.
- Version history.
- Classification.
- Retention policies.
- Export permissions.
- Audit history.

Confidential strategic documents must not be made accessible to unauthorised employees or external AI providers.

# **21. MULTI-BRANCH AND ENTERPRISE STRATEGY**

## **21.1 Purpose**

The Centre must support strategic planning at different organisational levels.

## **21.2 Strategic Levels**

```
                    ORGANISATION STRATEGY
                            |
              +-------------+-------------+
              |                           |
        REGIONAL STRATEGY           CORPORATE FUNCTIONS
              |                           |
       +------+-------+             +-----+------+
       |              |             |            |
    BRANCH A       BRANCH B       FINANCE     MARKETING
       |              |
    DEPARTMENTS    DEPARTMENTS
       |              |
    LOCAL TARGETS  LOCAL TARGETS
```

## **21.3 Strategy Ownership**

A strategy may belong to:

- Organisation.
- Legal entity.
- Region.
- Branch.
- Department.
- Business unit.

## **21.4 Strategy Inheritance**

A branch may inherit organisational strategic objectives.

For example:

Organisation objective:

"Increase annual revenue by 20%."

Branch objectives may contribute to that target through locally assigned sales and service targets.

The system must not simply duplicate organisation targets into branch records without defining the contribution model.

## **21.5 Consolidated Performance**

Management may compare:

- Branch performance.
- Regional performance.
- Departmental performance.
- Organisation-wide performance.

Consolidation must respect:

- Reporting periods.
- Currency.
- Data completeness.
- Accounting policies.
- Organisational structure.
- Permissions.

## **21.6 Strategic Conflict Detection**

Doku may identify conflicts such as:

- A branch objective conflicting with an organisation-wide cost reduction target.
- Multiple projects requiring the same limited resources.
- An expansion plan exceeding the approved capital budget.
- Departmental targets that cannot collectively meet the organisation objective.

The system should explain the conflict and propose options for management review.

# **22. EXTERNAL MARKET AND BUSINESS INFORMATION**

## **22.1 Purpose**

The Centre may connect to approved external information sources.

## **22.2 Potential Source Categories**

- Public statistical databases.
- Government business information.
- Industry reports.
- Economic publications.
- Public company information.
- Geographic and mapping services.
- Market research providers.
- Public competitor websites.
- Approved commercial data services.

## **22.3 Source Management**

External sources are managed through Integrations & Connected Services Centre.

The Strategy Centre consumes approved information through integration services.

## **22.4 External Information Requirements**

Every external data item should identify:

- Source.
- Retrieval date.
- Publication date, where available.
- Geographic scope.
- Data period.
- Licensing restrictions.
- Reliability limitations.

## **22.5 Local Research Limitations**

Where reliable local data is unavailable, Doku must make the limitation clear.

It may help users conduct primary research rather than filling gaps with invented statistics.

# **23. NOTIFICATIONS AND STRATEGIC TASKS**

## **23.1 Strategic Notifications**

Examples:

- Strategic objective approaching its review date.
- Objective falling behind target.
- New market opportunity identified.
- Market research completed.
- Investment proposal awaiting approval.
- Strategic project delayed.
- Project budget approaching its approved limit.
- High-priority strategic risk identified.
- Quarterly review due.
- Business plan approaching renewal.

## **23.2 Task Integration**

Strategic tasks are managed through the unified Doku Notification, Activity Centre and Task Inbox.

The Strategy Centre may create tasks for:

- Research assignments.
- Financial assessments.
- Market surveys.
- Management reviews.
- Project milestones.
- Risk mitigation.
- Strategic approvals.

## **23.3 Escalation**

Escalation rules may be configured according to:

- Priority.
- Business scope.
- Responsible role.
- Due date.
- Approval authority.
- Risk level.

Doku must avoid overwhelming users with duplicate or low-value notifications.

# **24. WORKSPACE MANAGER INTEGRATION**

The Centre must follow the established Doku Workspace Manager architecture.

Users can:

- Detach the Strategy Overview.
- Open the Business Plan Editor in a separate window.
- Display financial scenarios beside a strategic proposal.
- Compare branch performance across monitors.
- Keep market research open while developing a growth opportunity.
- Save a Strategic Planning workspace profile.
- Restore a previous planning session.

Suggested workspace profiles:

| Workspace Profile     | Components                                                 |
| --------------------- | ---------------------------------------------------------- |
| Strategic Planning    | Plan Editor, Objectives, Doku Assistant                    |
| Market Research       | Research Register, Competitor Intelligence, Evidence Panel |
| Growth Assessment     | Opportunities, Financial Scenarios, Risk Register          |
| Expansion Planning    | Expansion Proposal, Location Analysis, Project Timeline    |
| Executive Review      | Strategy Overview, BI, Finance, Strategic Projects         |
| Investment Evaluation | Scenario Builder, Financial Analysis, Risk Assessment      |

Detaching a component must not change its permissions or data ownership.

# **25. DATA MODEL AND DOMAIN CONCEPTS**

The following are proposed domain concepts for implementation.

They do not replace the authoritative Doku V1 database design. Detailed schema decisions must be incorporated through the engineering specifications and architecture decision process.

## **25.1 Core Entities**

| Entity                | Purpose                                             |
| --------------------- | --------------------------------------------------- |
| StrategicPlan         | Stores a business or organisational strategic plan. |
| StrategicPlanVersion  | Preserves plan versions.                            |
| BusinessVision        | Stores business vision statements.                  |
| BusinessMission       | Stores mission statements.                          |
| StrategicTheme        | Groups strategic priorities.                        |
| StrategicObjective    | Stores measurable objectives.                       |
| ObjectiveMeasure      | Defines how an objective is measured.               |
| ObjectiveProgress     | Records progress observations.                      |
| ObjectiveReview       | Records objective reviews.                          |
| MarketResearchProject | Stores research activities.                         |
| ResearchSource        | Records source information.                         |
| ResearchFinding       | Stores research findings.                           |
| CompetitorProfile     | Stores competitor information.                      |
| CompetitorObservation | Records dated competitor observations.              |
| GrowthOpportunity     | Stores potential opportunities.                     |
| OpportunityAssessment | Records opportunity evaluations.                    |
| ExpansionProposal     | Stores expansion proposals.                         |
| InvestmentScenario    | Stores financial planning scenarios.                |
| ScenarioAssumption    | Stores scenario inputs and assumptions.             |
| StrategicProject      | Stores approved strategic initiatives.              |
| ProjectMilestone      | Stores project milestones.                          |
| StrategicRisk         | Stores strategic risks.                             |
| RiskMitigation        | Stores mitigation activities.                       |
| StrategicReview       | Stores periodic reviews.                            |
| StrategicDecision     | Records strategic decisions.                        |
| StrategicDocument     | References associated documents.                    |
| StrategicKPI          | Defines strategic performance measures.             |
| KPIObservation        | Stores measured KPI values.                         |

## **25.2 Relationship Overview**

```
StrategicPlan
    |
    +---- StrategicPlanVersion
    |
    +---- StrategicTheme
               |
               +---- StrategicObjective
               |          |
               |          +---- ObjectiveMeasure
               |          |
               |          +---- ObjectiveProgress
               |          |
               |          +---- ObjectiveReview
               |
               +---- GrowthOpportunity
               |          |
               |          +---- OpportunityAssessment
               |
               +---- ExpansionProposal
               |          |
               |          +---- InvestmentScenario
               |
               +---- StrategicProject
               |          |
               |          +---- ProjectMilestone
               |
               +---- StrategicRisk
               |          |
               |          +---- RiskMitigation
               |
               +---- StrategicReview
               |
               +---- StrategicDecision
```

## **25.3 Data Ownership**

The Strategy Centre owns:

- Strategic plans.
- Strategic objectives.
- Strategic themes.
- Growth opportunities.
- Research records.
- Strategic proposals.
- Strategic project references and governance.
- Strategic risks.
- Strategy reviews.
- Strategic decisions.
- Strategy-specific KPI definitions.

It does not own:

- General ledger transactions.
- Actual sales transactions.
- Inventory balances.
- Employee master records.
- Customer master records.
- Supplier master records.
- Payment transactions.
- Actual procurement orders.

Those remain owned by their respective Doku services.

## **25.4 Multi-Tenancy and Organisation Scope**

Every strategic record must be associated with the appropriate:

- Business installation.
- Organisation.
- Legal entity, where applicable.
- Branch or department, where applicable.
- Ownership and access scope.

Cross-business access must never occur without explicit authorisation.

# **26. API AND SERVICE INTEGRATION**

The Centre must use the Doku API Gateway and service contracts.

It must not directly access another Centre's database.

## **26.1 Proposed API Groups**

Illustrative endpoints:

### **Strategic Plans**

- `GET /api/v1/strategy/plans`
- `POST /api/v1/strategy/plans`
- `GET /api/v1/strategy/plans/{id}`
- `PATCH /api/v1/strategy/plans/{id}`
- `POST /api/v1/strategy/plans/{id}/submit`
- `POST /api/v1/strategy/plans/{id}/approve`
- `GET /api/v1/strategy/plans/{id}/versions`

### **Objectives**

- `GET /api/v1/strategy/objectives`
- `POST /api/v1/strategy/objectives`
- `GET /api/v1/strategy/objectives/{id}`
- `PATCH /api/v1/strategy/objectives/{id}`
- `POST /api/v1/strategy/objectives/{id}/reviews`

### **Market Research**

- `GET /api/v1/strategy/research`
- `POST /api/v1/strategy/research`
- `GET /api/v1/strategy/research/{id}`
- `POST /api/v1/strategy/research/{id}/findings`
- `POST /api/v1/strategy/research/{id}/sources`

### **Growth Opportunities**

- `GET /api/v1/strategy/opportunities`
- `POST /api/v1/strategy/opportunities`
- `GET /api/v1/strategy/opportunities/{id}`
- `POST /api/v1/strategy/opportunities/{id}/assess`
- `POST /api/v1/strategy/opportunities/{id}/submit`

### **Expansion**

- `GET /api/v1/strategy/expansion`
- `POST /api/v1/strategy/expansion`
- `GET /api/v1/strategy/expansion/{id}`
- `POST /api/v1/strategy/expansion/{id}/assess`

### **Investment Scenarios**

- `GET /api/v1/strategy/scenarios`
- `POST /api/v1/strategy/scenarios`
- `GET /api/v1/strategy/scenarios/{id}`
- `POST /api/v1/strategy/scenarios/{id}/calculate`
- `POST /api/v1/strategy/scenarios/compare`

### **Strategic Projects**

- `GET /api/v1/strategy/projects`
- `POST /api/v1/strategy/projects`
- `GET /api/v1/strategy/projects/{id}`
- `POST /api/v1/strategy/projects/{id}/milestones`

### **Risk and Reviews**

- `GET /api/v1/strategy/risks`
- `POST /api/v1/strategy/risks`
- `GET /api/v1/strategy/reviews`
- `POST /api/v1/strategy/reviews`

### **Performance**

- `GET /api/v1/strategy/performance`
- `GET /api/v1/strategy/performance/objectives`
- `GET /api/v1/strategy/performance/trends`

These endpoints are proposed contracts. Final endpoint definitions must be reconciled with the existing Doku V1 API Specification.

## **26.2 Integration Events**

Potential events include:

- `strategy.plan.created`
- `strategy.plan.submitted`
- `strategy.plan.approved`
- `strategy.objective.created`
- `strategy.objective.updated`
- `strategy.objective.at_risk`
- `strategy.opportunity.created`
- `strategy.opportunity.assessed`
- `strategy.expansion.proposed`
- `strategy.investment.scenario.completed`
- `strategy.project.created`
- `strategy.project.delayed`
- `strategy.risk.identified`
- `strategy.review.completed`

Events must use the DPIA event delivery, idempotency and retry conventions.

## **26.3 Integration Rules**

- Finance supplies authoritative financial records.
- BI supplies approved performance analysis.
- Operations supplies operational measures.
- Marketing supplies campaign and market activity.
- Customer Centre supplies customer information according to permissions.
- Organisation Management supplies organisational scope.
- Authority Service controls approvals.
- Document services manage supporting files.
- Notification Centre distributes alerts and tasks.

# **27. DOKU INTELLIGENCE PLATFORM INTEGRATION**

## **27.1 Purpose**

The Centre integrates with DIP to provide specialised strategic analysis.

## **27.2 Potential AI Capabilities**

- Business Plan Assistant.
- Market Research Assistant.
- Competitor Analysis Assistant.
- Growth Opportunity Analyst.
- Expansion Adviser.
- Investment Scenario Analyst.
- Strategic Risk Analyst.
- Performance Review Assistant.
- Executive Briefing Assistant.

These are functional capabilities, not necessarily separate deployed models.

## **27.3 Intelligence Workflow**

```
User Request
     |
     v
Request Interpreter
     |
     v
Context Manager
     |
     v
Strategic Analysis Planner
     |
     v
Permission and Privacy Checks
     |
     v
Approved Data Retrieval
     |
     v
Specialised Model Routing
     |
     v
Analysis and Recommendation
     |
     v
Result Validation
     |
     v
Evidence and Assumption Review
     |
     v
User Presentation
     |
     v
Human Decision / Approval
```

## **27.4 Data Privacy**

Strategic information may contain commercially sensitive information.

DIP must:

- Respect business data ownership.
- Apply tenant isolation.
- Enforce access controls.
- Apply Privacy Gateway policies.
- Use only authorised context.
- Avoid unrestricted transfer to external model providers.
- Record permitted external processing where required.

Doku Prime must not receive private business strategy documents or unrestricted customer business data.

Approved technical and operational telemetry may be handled under the established privacy architecture.

## **27.5 Intelligence Limitations**

Doku must not claim that:

- Market demand is guaranteed.
- An investment will be profitable.
- A competitor will behave in a particular way.
- A financial forecast is certain.
- A proposed expansion will succeed.

Recommendations must communicate uncertainty and identify missing evidence.

# **28. SECURITY, GOVERNANCE AND AUDIT**

## **28.1 Security Requirements**

The Centre must comply with Doku's established security architecture.

Requirements include:

- Identity Service authentication.
- Authority Service authorisation.
- Organisation-level data isolation.
- Role and scope-based permissions.
- Sensitive document protection.
- Secure API communication.
- Audit logging.
- Session management.
- Controlled exports.
- Secure backups.
- Approval workflows.

## **28.2 Strategic Decision Audit**

Important actions must be auditable.

Examples:

- Creation of a strategic plan.
- Modification of objectives.
- Approval of a plan.
- Changes to investment assumptions.
- Approval or rejection of expansion proposals.
- Changes to strategic budgets.
- Project activation.
- Strategic risk closure.
- Cancellation of major initiatives.

Audit information should include:

- Actor identity.
- Actor type.
- Action.
- Record.
- Timestamp.
- Previous and new values where appropriate.
- Reason or comment.
- Approval reference.
- Organisation context.

## **28.3 Separation of Duties**

Where configured, the person who prepares an investment proposal should not automatically approve it.

Approval workflows should support:

- Single approval.
- Multiple approvals.
- Sequential approval.
- Threshold-based approval.
- Conditional approval.
- Rejection with reasons.

## **28.4 Confidentiality**

Strategic plans, investment assessments and competitor research may have restricted access.

The system should support classification levels such as:

- General Business.
- Internal.
- Management.
- Confidential.
- Restricted Executive.

Classification labels do not replace access permissions.

# **29. OFFLINE AND LOCAL-FIRST BEHAVIOUR**

## **29.1 Offline Support**

The Centre must accommodate Doku's local-first architecture.

Users should be able to:

- View cached strategic plans.
- Review locally stored objectives.
- Edit permitted draft plans.
- Record research findings.
- Prepare proposals.
- Review previously downloaded reports.

## **29.2 Restricted Offline Operations**

Operations requiring unavailable external services or fresh central information must be identified.

Examples:

- External market research retrieval.
- Live mapping.
- Remote data provider queries.
- Multi-user approval coordination.
- Cross-branch consolidated analysis.

## **29.3 Synchronisation**

Offline-created and edited records must synchronise through Doku Synchronisation Service.

The system must:

- Track changes.
- Preserve authorship.
- Detect conflicting edits.
- Apply service-specific conflict resolution.
- Avoid silently overwriting approved plans.
- Preserve audit history.

Strategic documents with conflicting versions must require review or an explicitly configured merge process.

# **30. ACCESSIBILITY AND USABILITY**

The Centre must follow the Doku UI Component Library and accessibility specifications.

Requirements:

- Clear language.
- Consistent navigation.
- Keyboard access.
- Screen-reader-friendly labels where supported.
- Accessible contrast.
- Adjustable text size.
- Configurable layouts.
- Meaningful status labels.
- Charts with textual summaries.
- Avoid reliance on colour alone.
- Clear financial and statistical units.
- Progressive disclosure of advanced analysis.

## **30.1 Small Business Usability**

The interface must not assume users understand professional strategic planning terminology.

Doku should explain concepts such as:

- Objective.
- Strategy.
- Market share.
- Cash flow.
- Break-even.
- Return on investment.
- Feasibility.
- Risk exposure.

Advanced terminology may be available through explanations and contextual help.

## **30.2 Progressive Complexity**

Small business owners should be able to start with:

1. What do I want to achieve?
2. What is my current position?
3. What needs to change?
4. What resources do I need?
5. What actions should I take?
6. How will I know whether I am succeeding?

Advanced strategic planning features should remain available without overwhelming simple workflows.

# **31. PERFORMANCE REQUIREMENTS**

The Centre should follow established Doku V1 performance principles.

Suggested UI targets:

| Operation                                | Target                         |
| ---------------------------------------- | ------------------------------ |
| Open Strategy Overview using cached data | Under 2 seconds                |
| Open an existing strategic plan          | Under 2 seconds                |
| Open an objective detail screen          | Under 1.5 seconds              |
| Filter a typical objective register      | Under 1 second                 |
| Load a cached strategic project list     | Under 2 seconds                |
| Save a normal draft change               | Under 1 second where practical |
| Display cached KPI summaries             | Under 2 seconds                |

These are proposed targets and must be validated through implementation testing.

Large reports, research operations, AI analysis and financial scenario calculations may execute asynchronously.

The UI must display:

- Processing state.
- Progress where available.
- Completion status.
- Failure information.
- Retry or recovery actions.

# **32. ERROR AND RECOVERY STATES**

The Centre must provide clear recovery behaviour.

| Condition                    | Expected Behaviour                                                     |
| ---------------------------- | ---------------------------------------------------------------------- |
| No strategic plan exists     | Offer a guided planning workflow.                                      |
| No objectives exist          | Explain how to create the first objective.                             |
| Missing financial data       | Identify missing information and restrict unsupported calculations.    |
| Market source unavailable    | Display source failure and allow manual research.                      |
| Research data incomplete     | Mark findings as incomplete.                                           |
| Conflicting plan edits       | Present a conflict resolution workspace.                               |
| Approval unavailable offline | Save the request locally where permitted and show pending sync status. |
| AI analysis fails            | Preserve the user's work and offer retry or manual continuation.       |
| Project delayed              | Flag affected milestones and notify authorised personnel.              |
| Forecast assumptions invalid | Identify invalid inputs and prevent misleading output.                 |
| User lacks permission        | Explain the access restriction without exposing protected data.        |

The system must never silently discard a user's strategic work.

# **33. V1 IMPLEMENTATION SCOPE**

## **33.1 Product Position**

The Business Growth & Strategy Centre is classified as a future capability in the wider Doku ecosystem.

Its design should establish a coherent long-term interface and architecture without forcing the first Doku release to implement enterprise strategy management.

The first Doku V1 release should prioritise the operational business environment.

## **33.2 Recommended Initial Implementation**

When this Centre is introduced, the initial implementation should focus on:

1. Strategy Overview.
2. Simple Business Planning.
3. Business Vision and Mission.
4. Strategic Objectives.
5. Basic Target Tracking.
6. Growth Opportunity Register.
7. Basic Expansion Proposals.
8. Simple Investment Scenarios.
9. Strategic Project Register.
10. Basic Risk Register.
11. Periodic Strategy Reviews.
12. Doku Intelligence planning assistance.
13. PDF business plan and strategy report export.
14. Integration with Finance and Business Intelligence.

## **33.3 Later Capabilities**

The following should be staged:

- Advanced competitor monitoring.
- Automated external market research.
- Sophisticated market forecasting.
- Advanced financial modelling.
- Net present value and internal rate of return analysis.
- Advanced scenario simulation.
- Enterprise strategy portfolios.
- Multi-region strategy consolidation.
- Advanced resource optimisation.
- Strategic benchmarking.
- Acquisition and corporate development workflows.
- Advanced executive reporting.
- Automated strategic intelligence monitoring.

## **33.4 Explicitly Out of Initial Scope**

Unless separately prioritised, the initial release should not attempt to implement:

- Automated business acquisitions.
- Automated investment execution.
- Autonomous company registration.
- Automated legal advice.
- Guaranteed business success predictions.
- Unrestricted competitor surveillance.
- Automated market data scraping without source approval.
- Full enterprise portfolio optimisation.
- Automated branch establishment.
- Autonomous strategic spending.

## **33.5 Architecture Preparation**

Even if advanced features are deferred, the architecture should preserve extension points for:

- Strategic planning.
- Objective tracking.
- Research and evidence.
- Scenario analysis.
- Strategic projects.
- Risk assessment.
- Multi-branch planning.
- Doku Intelligence.
- External research providers.

# **34. STATIONERY AND PRINTING BUSINESS USE CASE**

## **34.1 Example Business**

A stationery and printing business wants to grow from one location into a stronger regional business.

The owner wants to improve the current shop, increase printing revenue and eventually consider another location.

The Business Growth & Strategy Centre provides a structured process.

## **34.2 Stage One — Current Position**

Doku gathers authorised information from:

- POS.
- Finance.
- Inventory.
- Printing Centre.
- Customer Centre.
- Business Intelligence.

The owner reviews:

- Revenue.
- Operating costs.
- Profitability.
- Product performance.
- Printing job volume.
- Customer demand.
- Inventory movement.
- Cash flow.

Doku identifies missing information and does not assume that incomplete data is reliable.

## **34.3 Stage Two — Business Direction**

The owner defines a vision:

"Build a reliable stationery and printing business serving customers across the surrounding communities."

The owner establishes strategic themes:

- Increase sales.
- Improve printing services.
- Expand customer reach.
- Improve inventory availability.
- Strengthen financial stability.

## **34.4 Stage Three — Objectives**

Example objectives:

| Objective                 | Baseline           | Target            |
| ------------------------- | ------------------ | ----------------- |
| Increase Monthly Revenue  | PGK 20,000         | PGK 30,000        |
| Increase Printing Jobs    | 300 per month      | 450 per month     |
| Reduce Stockouts          | 15 incidents/month | 5 incidents/month |
| Increase Active Customers | 500                | 750               |
| Improve Gross Margin      | 25%                | 30%               |

All figures are illustrative and must be replaced with verified business records.

## **34.5 Stage Four — Research**

The owner investigates:

- Demand for school stationery.
- Demand for photocopying.
- Demand for colour printing.
- Demand for business documents.
- Nearby competitors.
- Supplier availability.
- Customer purchasing patterns.
- Potential institutional customers.

Research findings are recorded with sources and confidence assessments.

## **34.6 Stage Five — Growth Opportunities**

Doku helps organise potential initiatives:

1. Expand the stationery product range.
2. Improve printing equipment.
3. Offer document preparation services.
4. Introduce customer ordering through a website.
5. Develop wholesale supply arrangements.
6. Evaluate a second location.

## **34.7 Stage Six — Investment Assessment**

The owner compares:

- Buying another printer.
- Expanding the current premises.
- Introducing additional stock.
- Establishing another branch.

Each scenario considers:

- Capital requirements.
- Operating expenses.
- Expected revenue.
- Cash flow.
- Workforce requirements.
- Risks.

## **34.8 Stage Seven — Strategic Project**

The owner approves an equipment improvement project.

Doku creates a linked strategic project with:

- Equipment requirements.
- Supplier research.
- Investment budget.
- Purchase approval.
- Installation.
- Staff training.
- Testing.
- Production readiness.

The actual procurement and asset records remain in their owning Centres.

## **34.9 Stage Eight — Growth Monitoring**

The owner monitors:

- Printing revenue.
- Printing job volume.
- Product sales.
- Customer activity.
- Gross margin.
- Operating costs.
- Cash flow.

Doku reports whether the initiative is achieving its intended outcomes.

## **34.10 Stage Nine — Expansion Decision**

After reviewing performance and market research, the owner decides whether a second location is financially and operationally feasible.

Doku prepares evidence and scenarios.

The owner retains the final decision.

# **35. SCREEN INVENTORY**

| ID      | Screen                          | Priority |
| ------- | ------------------------------- | -------- |
| BGS-001 | Strategic Overview Dashboard    | High     |
| BGS-002 | Business Planning Workspace     | High     |
| BGS-003 | Business Plan Editor            | High     |
| BGS-004 | Vision and Mission Manager      | High     |
| BGS-005 | Strategic Objectives Register   | High     |
| BGS-006 | Objective Detail Workspace      | High     |
| BGS-007 | Objective Review Workspace      | Medium   |
| BGS-008 | Market Research Dashboard       | Medium   |
| BGS-009 | Research Project Workspace      | Medium   |
| BGS-010 | Research Source Register        | Medium   |
| BGS-011 | Research Findings Workspace     | Medium   |
| BGS-012 | Competitor Register             | Medium   |
| BGS-013 | Competitor Detail Workspace     | Medium   |
| BGS-014 | Competitor Comparison           | Medium   |
| BGS-015 | Growth Opportunities Register   | High     |
| BGS-016 | Opportunity Detail Workspace    | High     |
| BGS-017 | Opportunity Assessment          | High     |
| BGS-018 | Expansion Dashboard             | Medium   |
| BGS-019 | Expansion Proposal Workspace    | Medium   |
| BGS-020 | Location Evaluation             | Future   |
| BGS-021 | Expansion Readiness Assessment  | Future   |
| BGS-022 | Investment Scenario Register    | High     |
| BGS-023 | Investment Scenario Builder     | High     |
| BGS-024 | Scenario Comparison             | High     |
| BGS-025 | Sensitivity Analysis            | Future   |
| BGS-026 | Strategic Project Register      | High     |
| BGS-027 | Strategic Project Workspace     | High     |
| BGS-028 | Strategic Project Portfolio     | Medium   |
| BGS-029 | Strategic Risk Register         | Medium   |
| BGS-030 | Strategic Risk Detail           | Medium   |
| BGS-031 | Growth Performance Dashboard    | High     |
| BGS-032 | KPI Detail and Trends           | Medium   |
| BGS-033 | Strategy Review Dashboard       | Medium   |
| BGS-034 | Strategy Review Workspace       | Medium   |
| BGS-035 | Strategic Documents and Reports | Medium   |
| BGS-036 | Strategic Decision Register     | High     |
| BGS-037 | Strategy Centre Settings        | Medium   |

# **36. ACCEPTANCE CRITERIA**

The Business Growth & Strategy Centre design is considered ready for implementation planning when the following conditions are satisfied.

## **36.1 Navigation and Layout**

- The Centre uses the established Doku global shell.
- Navigation reflects the user's permissions.
- Strategic workspaces support Workspace Manager.
- The Centre supports organisation and branch context.
- Dashboard components can be configured.

## **36.2 Business Planning**

- Users can create a business plan.
- Plans support structured sections.
- Plans can be saved as drafts.
- Plans support review and approval.
- Approved versions are preserved.
- Plans can reference supporting evidence.

## **36.3 Objectives**

- Users can create strategic objectives.
- Objectives support measurable targets.
- Objectives can be linked to strategic themes.
- Objectives can have responsible owners.
- Progress can be monitored.
- Objectives can be reviewed.
- Changes are auditable.

## **36.4 Market Research**

- Users can create research projects.
- Research sources can be recorded.
- Findings can be stored.
- Findings can link to opportunities.
- Research limitations are visible.
- AI-generated interpretations are distinguishable from verified facts.

## **36.5 Growth Opportunities**

- Users can create opportunities.
- Opportunities support evaluation.
- Opportunities can be prioritised.
- Supporting evidence can be attached.
- Opportunity decisions are recorded.
- Approved opportunities can initiate strategic projects.

## **36.6 Investment and Expansion**

- Users can create expansion proposals.
- Users can build investment scenarios.
- Financial assumptions are visible.
- Calculations are reproducible.
- Scenarios can be compared.
- Investment approvals use Doku Authority Service.
- The system does not execute investments automatically.

## **36.7 Strategic Projects**

- Strategic projects can be created.
- Projects can be linked to objectives.
- Projects support milestones.
- Project status can be monitored.
- Risks can be linked.
- Project completion can be reviewed.

## **36.8 Performance and Reviews**

- Performance measures have defined sources.
- Actuals are distinguishable from forecasts.
- Objective progress is visible.
- Strategy reviews can be recorded.
- Review outcomes can create follow-up actions.
- Historical reviews remain accessible.

## **36.9 Security and Privacy**

- Identity and permissions are enforced.
- Organisation isolation is enforced.
- Sensitive records are protected.
- Approval authority is separate from editing permission.
- Strategic actions are auditable.
- External AI processing follows DIP and Privacy Gateway rules.
- Prime does not receive unrestricted private business strategy data.

# **37. PROPOSED DESIGN DECISION REGISTER**

The following decisions are recommendations for formal review. They are not automatically approved merely because they appear in this specification.

| Decision ID | Proposed Decision                                                                                     | Recommendation |
| ----------- | ----------------------------------------------------------------------------------------------------- | -------------- |
| BGS-001     | Business Growth & Strategy is a native Doku Centre.                                                   | Adopt          |
| BGS-002     | The Centre supports simple, professional and advanced planning modes.                                 | Adopt          |
| BGS-003     | Business owners retain final strategic authority.                                                     | Adopt          |
| BGS-004     | Strategic plans support version history.                                                              | Adopt          |
| BGS-005     | Strategic objectives must support measurable targets.                                                 | Adopt          |
| BGS-006     | Objectives may be organised hierarchically.                                                           | Adopt          |
| BGS-007     | Market research maintains source references.                                                          | Adopt          |
| BGS-008     | Research findings distinguish evidence from assumptions.                                              | Adopt          |
| BGS-009     | Competitor information must be lawfully sourced.                                                      | Adopt          |
| BGS-010     | Growth opportunities use a structured evaluation lifecycle.                                           | Adopt          |
| BGS-011     | Expansion proposals remain separate from actual organisation records until authorised.                | Adopt          |
| BGS-012     | Investment scenarios use transparent financial assumptions.                                           | Adopt          |
| BGS-013     | Investment approval does not execute financial transactions.                                          | Adopt          |
| BGS-014     | Strategic projects link to measurable objectives.                                                     | Adopt          |
| BGS-015     | Strategic risks are recorded and reviewed.                                                            | Adopt          |
| BGS-016     | Strategic performance uses authoritative Doku data sources.                                           | Adopt          |
| BGS-017     | Strategy reviews preserve historical decisions.                                                       | Adopt          |
| BGS-018     | Doku Intelligence provides strategic advice but cannot independently approve consequential decisions. | Adopt          |
| BGS-019     | The Centre supports multi-branch strategic planning.                                                  | Adopt          |
| BGS-020     | External research providers are managed through Integrations Centre.                                  | Adopt          |
| BGS-021     | Strategic records follow organisation-level data isolation.                                           | Adopt          |
| BGS-022     | Strategic documents support classification and access control.                                        | Adopt          |
| BGS-023     | Offline draft planning is supported where practical.                                                  | Adopt          |
| BGS-024     | The initial implementation prioritises practical business planning and measurable growth.             | Adopt          |

# **38. FINAL DESIGN POSITION**

The Business Growth & Strategy Centre establishes a strategic management capability within the Doku Business Environment.

It connects the business's current position with its intended future.

Its role is to help business owners and authorised managers:

- Understand where their business stands.
- Define where they want to go.
- Establish measurable objectives.
- Understand their market.
- Identify growth opportunities.
- Evaluate expansion options.
- Assess investments.
- Manage strategic projects.
- Identify risks.
- Monitor results.
- Review and improve their strategy.

The Centre must be accessible enough for a small stationery and printing business while remaining architecturally capable of supporting multi-branch organisations and larger enterprises.

Its most important characteristic is the connection between strategy and actual business execution.

A strategic plan should not become a document that is created once and forgotten. Its objectives, projects, financial assumptions, research findings and decisions must remain connected to the operational information that determines whether the business is progressing.

Doku Intelligence provides continuous analytical assistance, but the business owner and authorised management remain responsible for strategic decisions.

**Final design principle: Doku should not merely help businesses record what they want to achieve. It should help them understand what is possible, plan how to achieve it, coordinate the work and measure whether they are succeeding.**

**END OF DOCUMENT**
