# **Doku V1 — Command Centre UI Specification**



Design milestone 01

Proposed design · Version 1.0



The Command Centre will be the first screen users see after signing into Doku. It should give them a clear understanding of their business, show what needs attention, and provide quick access to their most important operations.

My design recommendation is to make it a **configurable business control centre**, not simply a page of statistics.

It should answer five questions:

1. How is my business performing?
2. What is happening right now?
3. What needs my attention?
4. What decisions or approvals are waiting for me?
5. What does Doku recommend I do next?

## **1. Screen layout**

The Command Centre will use the unified Doku application shell.

[省力化補助金を活用したシステム構築 | 株式会社UHD](https://images.openai.com/static-rsc-4/c5mjR9kFbKESalX8XEYjnhDAcjQQ3UPv-0zTGR2rA5kk-ImQSi10kV9G4Xgagfvu8Djn_RDRh5yXkwHjaAxMGveKgBEKrgKlGix0HzE7_gu-ePl6Nm55GUoUM_bytXWXgTAhZflQyKxADPOVjz9ETPsWulk4wGLB97BF3C0IMoY?purpose=inline)

[uhd-inc.jp](https://uhd-inc.jp/subsidy-development?utm_source=chatgpt.com)

### **Proposed screen regions**

# **DOKU**

Local

My Business ▾

Search Doku or enter a command...

Ctrl + K

MAIN MENU

Command Centre

Point of Sale

Inventory

Customers

Printing

Finance

Creative Studio

Reports

SYSTEM

Settings

**Good morning!**

Here is your business overview for today.

## **K 2,450**

Today's sales

## **K 850**

Today's expenses

## **12**

Active print jobs

## **5**

Pending tasks

**Business performance**

Sales performance chart

**Needs your attention**

3 low-stock products

2 jobs awaiting approval

**Doku Intelligence**

Your stock levels may require attention before the next busy trading period.

System ready

Doku Assistant

Illustrative screen composition using sample data. This is a layout prototype, not live business information.

The screen has three main structural areas:

- **Left:** Navigation and workspace access.
- **Centre:** Business information and operational widgets.
- **Top and bottom:** Global controls, notifications, system status and Doku Assistant.

The navigation panel should be collapsible, but remain visible by default.

## **2. Seven Command Centre zones**

The Command Centre should contain seven configurable zones. This follows the previously established Doku UX architecture.

[3 rodzaje oprogramowania CRM | Jak dokonać właściwego wyboru? | Creatio](https://images.openai.com/static-rsc-4/vLUgKRpjcvbY9lxG2vHRIQP7Vz8Vvv30ehJefNqmdBHpwOn8q5oE28NZVxHYU6Uw7EtYYdwo8NoUnroBFvghsJaaiFyeBc33xqFE5ys09CxEBs7zRKDkkAdn52QztP8ADBuLbhepCmt2pWYXjJwT4FCo1ErQaAh_o70_a5OKKjU?purpose=inline)

**Zone 1 — Business Identity & Context**

Displays:

- Business name and logo
- Active branch or location
- Current user and role
- Business Profile
- Operating status

Users with multiple businesses or branches can switch context here, subject to access permissions.

[La Herramienta Más Poderosa de un CFO: Informes Analíticos con Business Intelligence — Diligo](https://images.openai.com/static-rsc-4/LJOR3h7ybLc1OEnImFJ-b2yjnR-7W8nyPcgRa_I0l9tSYIhm3tGLYthopWfxwYqG0xJXJmWU0Cy4qfymuAi3xZ7VIjJfUeaSPohnPXvkZrgQbAtRiLdhpUou9dmtRorO_nRzGJUKtAtcAFjcRCTet3JsY35pVUZ2KPkIEbMw6BA?purpose=inline)

**Zone 2 — Business Performance**

Displays:

- Today's sales
- Expenses
- Gross profit where reliably calculated
- Outstanding customer balances
- Sales trends
- Comparison with previous periods

Each metric should open its corresponding detailed report.

[Multichannel Inventory Management: Software & Complete Guide](https://images.openai.com/static-rsc-4/X97i0NeWbt2vOlNImQxpDTtuGA2sIQMqhBpHNKOJ_XFnHkbuxKTwSGXNhBVZyK3LggmJ6uqK0N47qwDvigKSEWOg3z8IjwX648Eag0gq4lwpyeDybKRNRc8Jyj4aJ3ryrU0eb-uraaFhsUlc7HVliscHM0ThKgX3rBtEs7CMAII?purpose=inline)

**Zone 3 — Operational Overview**

Displays:

- Active sales transactions
- Printing jobs in progress
- Pending customer orders
- Stock receiving
- Purchase orders
- Operational issues

This is the live picture of daily business activity.

[HRMS Dashboard - Attendance by Sourav Maity for Parcelle on Dribbble](https://images.openai.com/static-rsc-4/GfXASkx4hV1DOH_uQDv7uLVIgSykAa20VE30GLzhTxNYH7sBob0i-zgIP9PBOmdpn-5pu7GlZ9K3T_rf0oebiHT56K8bqMIXVr7pSnCjNiLRzo6o7wzUgzx_aSGPgxlf9oQHXJleo7SyW7HjRLN31DxRR2CczYOhORgXmkk8FmE?purpose=inline)

**Zone 4 — Workforce Overview**

Displays:

- Employees on duty, when attendance is configured
- Assigned responsibilities
- Outstanding tasks
- Workload distribution
- Overdue tasks

Employee information is shown only to authorised roles.

**Zone 5 — Pending Approvals**

Displays:

- Discounts requiring approval
- Refunds
- Purchase requests
- Financial approvals
- Customer credit decisions
- Other controlled business actions

Approval authority is checked by the backend, not by the visual interface.

[AI analytics you can trust - Omni Analytics](https://images.openai.com/static-rsc-4/DC1Jpc-7WBS5skrj7Zedrmf8uDIHdTalTSOZdGw4DLXHKsLvg2B3lupmEjqDiOLPe4X9C0DPA2zAYMKboAlOYN885OcNWON8L5I9tJoI_j7Sx0Ea50Dc0EE96Ah-IBeKg_bcYPPUkf4qLfHBA_H0iU5aWuXGicuZXMu4aa_MMTY?purpose=inline)

**Zone 6 — Doku Intelligence Briefing**

Displays:

- Important business observations
- Unusual activity
- Stock warnings
- Trends and opportunities
- Recommended actions
- Forecasts with their assumptions

Doku distinguishes verified facts from predictions and recommendations.

[Reviewing Your Unread Messages and Comments - Teamwork.com Support](https://images.openai.com/static-rsc-4/7murf64SMH5GiWE9JioFV-rqllRq8hw3IsqlMjbR3LXnRlsCKy5Rmg2nfR5XQGFmQ8Sd_Q6ux32TSGK6jCsorcLn1vdF7TO8E9IBVNB__s6JQ-WSnu3q2O-m-QYtzfm8jB-spmdwnW5hIRozqOfGuvGbqG9CL9hNFkxvomnjQws?purpose=inline)

**Zone 7 — Notifications, Tasks & System Health**

Displays:

- Notifications
- Assigned tasks
- Reminders
- Background task status
- Printer/scanner availability
- Backup and synchronisation status

Important system warnings must remain visible even when other dashboard zones are rearranged.

## **3. Widget system**

The seven zones should not be hard-coded into one large dashboard. They should be composed of independent widgets.

A widget is a small, self-contained interface component with its own data requirements, configuration and interactions.

### **Initial widget library**

| Widget            | Information displayed                |
| ----------------- | ------------------------------------ |
| Sales Summary     | Sales totals and trends              |
| Expense Summary   | Recorded business expenses           |
| Cash Position     | Available recorded cash balances     |
| Stock Alerts      | Products requiring attention         |
| Printing Queue    | Current printing jobs                |
| Customer Debts    | Outstanding customer accounts        |
| Supplier Payments | Upcoming or outstanding payments     |
| Pending Approvals | Actions awaiting authorisation       |
| Workforce Tasks   | Assigned and overdue tasks           |
| Business Activity | Recent business events               |
| Doku Insights     | AI-generated observations            |
| System Health     | Local services and peripheral status |

Each widget should support:

- Move to another permitted dashboard position.
- Resize within supported size limits.
- Minimise or hide.
- Configure displayed information.
- Refresh its information.
- Open a detailed view.
- Display loading, empty, offline and error states.

Advanced drag-and-drop and detachable widgets can follow later. For V1, we should support configurable visibility, ordering and basic sizing.

## **4. Dashboard interactions**

The Command Centre must do more than display information.

Here are the proposed behaviours.

| User action              | Doku response                             |
| ------------------------ | ----------------------------------------- |
| Select Today's Sales     | Opens sales report                        |
| Select Low Stock         | Opens filtered inventory list             |
| Select Print Jobs        | Opens printing queue                      |
| Select Customer Debts    | Opens receivables                         |
| Select Pending Approvals | Opens approval workspace                  |
| Select Doku Insight      | Opens explanation and supporting evidence |
| Select System Health     | Opens diagnostics                         |
| Select Quick Action      | Opens the relevant workflow               |

### **Quick Actions**

A quick-action area should provide access to common tasks.

**Quick Actions**

New Sale

Add Stock

New Print Job

New Customer

New Expense

Create Document

These actions are shortcuts into actual workflows, not independent mini-applications.

For example, selecting New Print Job opens the Printing Centre with a new job form. Once saved, the job becomes available in the printing queue and relevant business records.

## **5. Doku Intelligence Briefing**

This is one of the most important parts of the design.

I recommend giving Doku a dedicated space to communicate useful business intelligence.

[Welcome to the Data Renaissance](https://images.openai.com/static-rsc-4/irtu-gdyg3aHhSJcdrRIKgs-TzXEzqXNiE1lW32xJE3lXvKVIEhbWKOawl03Wa4e-Bd6zNIZsSTxfptGEuATEDgTo018Yd0Apo5lfoWnxc3ndjxivFlgj8ZIiqZiltoCekoE1YS-tV46rkIJbYyllawkDbVS67Rusu_EabCPMWc?purpose=inline)

[thoughtspot.com](https://www.thoughtspot.com/blog/welcome-to-the-data-renaissance?utm_source=chatgpt.com)

Example:

**Doku Intelligence Briefing**

Illustrative

**Inventory attention**

Three products have reached their configured reorder levels.

**Why this matters**

These products may require replenishment to avoid interruptions to normal sales.

**Recommended action**

Review stock and prepare a purchase request.

Recommendation

Requires user review

Every intelligence card should contain:

1. What Doku observed.
2. The evidence supporting that observation.
3. Why it matters.
4. What Doku recommends.
5. The confidence or uncertainty, where applicable.
6. An action the user can take.

Doku should never turn an unverified assumption into a business fact.

## **6. Role-based Command Centre**

Not every employee should see the same dashboard.

The same application shell should present different information based on the user's responsibilities and permissions.

| Role                     | Dashboard emphasis                                    |
| ------------------------ | ----------------------------------------------------- |
| Business Owner           | Overall performance, approvals, finance, intelligence |
| Branch Manager           | Branch operations, staff tasks, stock, sales          |
| Cashier                  | POS, cash sessions, transactions                      |
| Stock Controller         | Inventory, receiving, stocktaking                     |
| Printing Operator        | Printing queue, production tasks                      |
| Administrative Assistant | Customers, documents, orders, tasks                   |

A user can hold multiple roles. Doku should combine the relevant responsibilities without automatically combining their approval authority.

**Important:** Dashboard visibility is not permission. Hiding a financial widget does not replace backend authorisation.

## **7. Workspace customisation**

The Command Centre should support three perspectives.

**Overview**

Default

A balanced view of the entire business.

[Business360 — Enterprise ERP with AI in every module](https://images.openai.com/static-rsc-4/3xiqsxdJmnOpqkx1H3MMVBBruoOszuyTJPVf822xelvwheGJckYselawjk1qD4dz4wWBK6latQr8hmqoojzPdA384fqFNSXyIa85tEZ449M3gZreYG8QcvyZOMHs4RDRF01jKVh2zpDEjPTfdQRucMUHdf9aQx4SQo7vkKFqlfY?purpose=inline)

[busi360.com](https://www.busi360.com/?utm_source=chatgpt.com)

**Performance**

A more analytical view of sales, expenses, profitability and trends.

[Open Source Business Analytics Tool | Frappe Insights](https://images.openai.com/static-rsc-4/NKkm-cRtA-A9XolRP4qoZzNdKTTJ2gTekS9NeO6--53UvYTSmIkuFKI_A1p2CX19BEXslXKvFVDR_p_zIAbJI6XZFiqh-v7wZP7wnEX92wv_UHvnxYDMoxBqtXaiOYiLwK6eS-rPK6mD06Fd4cgVc0X0WVuKJkSY5JXzlzA4m_0?purpose=inline)

[frappe.io](https://frappe.io/insights?utm_source=chatgpt.com)

**Attention**

Focuses on outstanding tasks, operational problems, warnings and pending approvals.

[AIP Now](https://images.openai.com/static-rsc-4/Awh2P5vNbNwLCx3h2uI389LBC5Lmr68v8H7P9MFEncTJnZFo7dxJqRi1Yu7wMKZ5RHOrU9f9qWhxd9r4ArHr9qY_VDgN54gHEjpLAzzh6yOqgI7MSqlu7qTfq60mCXo0gepqhpM0HpNB7TXMBB7I67lbcmYKTEXfI-JklRKSlcE?purpose=inline)

[aip.palantir.com](https://aip.palantir.com/workflow/d8d7117b-57de-41be-aba3-2955aa525c24?utm_source=chatgpt.com)

Users should be able to save their preferred layout as a personal workspace profile.

For V1, we can implement the three perspectives as predefined dashboard arrangements. Advanced freeform workspace editing can come later.

## **8. KivyMD component architecture**

Now we translate the visual design into a maintainable Python project.

The Command Centre should not contain all its business logic in one Python file.

### **Proposed package structure**

```
apps/
└── desktop/
    └── doku_desktop/
        ├── application/
        │   └── app.py
        │
        ├── shell/
        │   ├── main_shell.py
        │   ├── navigation_panel.py
        │   ├── command_bar.py
        │   ├── activity_centre.py
        │   └── status_bar.py
        │
        └── modules/
            └── command_centre/
                ├── __init__.py
                ├── screen.py
                ├── view_model.py
                ├── dashboard_config.py
                │
                ├── widgets/
                │   ├── base_widget.py
                │   ├── sales_summary.py
                │   ├── expense_summary.py
                │   ├── stock_alerts.py
                │   ├── printing_queue.py
                │   ├── pending_approvals.py
                │   ├── workforce_tasks.py
                │   ├── doku_briefing.py
                │   └── system_health.py
                │
                ├── services/
                │   └── dashboard_service.py
                │
                └── tests/
                    ├── test_view_model.py
                    └── test_dashboard_config.py
```

### **Component responsibilities**

| Component              | Responsibility                                    |
| ---------------------- | ------------------------------------------------- |
| `screen.py`            | Builds the Command Centre screen                  |
| `view_model.py`        | Holds presentation state and prepares screen data |
| `dashboard_config.py`  | Manages dashboard layouts and preferences         |
| `base_widget.py`       | Common widget behaviour and interface             |
| Individual widgets     | Display their specific information                |
| `dashboard_service.py` | Retrieves dashboard information through the API   |

The desktop should communicate with the Django backend through the API client. It must not query the business database directly.

### **Data flow**

**KivyMD Command Centre**

Displays dashboard widgets

**Desktop View Model & Dashboard Service**

Manages screen state and API requests

**Django REST API**

Authentication, permissions and validation

**Django Dashboard Services**

Collects and prepares business information

**Business Database**

Authoritative business records

The backend should provide a dashboard summary endpoint rather than requiring the desktop to make dozens of separate requests when opening the screen.

Proposed API:

```
GET /api/v1/dashboard/summary/
GET /api/v1/dashboard/widgets/
GET /api/v1/dashboard/attention/
GET /api/v1/dashboard/activity/
GET /api/v1/dashboard/briefing/
GET /api/v1/dashboard/configuration/
```

These are proposed V1 endpoint names, to be reconciled with the API specification during implementation.

## **9. Important technical and UX requirements**

| Area           | Requirement                                                             |
| -------------- | ----------------------------------------------------------------------- |
| Performance    | Dashboard must not freeze while loading data                            |
| Offline        | Show the last available data with its last-updated time                 |
| Permissions    | Filter information on the backend                                       |
| Financial data | Use deterministic calculations                                          |
| Refresh        | Allow manual refresh and controlled automatic refresh                   |
| Errors         | Show widget-level errors without breaking the whole screen              |
| Accessibility  | Keyboard navigation, readable text and accessible status indicators     |
| Screen sizes   | Support smaller desktop windows                                         |
| Security       | Never expose sensitive information through unauthorised widgets         |
| Audit          | Record important actions, not ordinary passive viewing indiscriminately |

An especially important detail: when offline, Doku must clearly distinguish current information from cached information. A cached sales figure must not look like a live figure.

## **10. V1 implementation boundary**

We should not implement the entire future dashboard architecture immediately.

| Feature                        | V1 decision                         |
| ------------------------------ | ----------------------------------- |
| Permanent navigation           | Implement                           |
| Command bar                    | Implement basic search and commands |
| Business context switcher      | Basic implementation                |
| KPI cards                      | Implement                           |
| Sales performance chart        | Implement                           |
| Stock alerts                   | Implement                           |
| Printing queue summary         | Implement                           |
| Pending approvals              | Implement basic workflows           |
| Doku Intelligence              | Basic AI briefing                   |
| Role-aware dashboards          | Implement                           |
| Widget visibility and ordering | Implement                           |
| Freeform drag-and-drop         | Later                               |
| Detachable widgets             | Later                               |
| Multi-monitor workspace        | Later                               |
| AI-generated dashboard layouts | Later                               |

## **11. Command Centre development sequence**

I recommend this implementation order:

1. **Application shell**

   Build the main window, navigation panel, command bar, workspace and status bar.
2. **Command Centre foundation**

   Build the screen layout and reusable dashboard widget base.
3. **Business summary widgets**

   Add sales, expenses, inventory and printing summaries using test data initially.
4. **Django dashboard API**

   Create the endpoints and connect real business data.
5. **Role-aware dashboard**

   Apply user permissions and role-specific dashboard configuration.
6. **Doku Intelligence**

   Integrate the briefing panel after the underlying business data is reliable.
7. **Testing and refinement**

   Test screen resizing, offline behaviour, loading, errors, accessibility and performance.

## **12. Design decisions to carry forward**

I recommend treating these as the proposed Command Centre decisions for Doku V1:

| ID     | Proposed decision                                                                 |
| ------ | --------------------------------------------------------------------------------- |
| CC-001 | Command Centre is the default post-login screen.                                  |
| CC-002 | The screen follows the seven-zone architecture.                                   |
| CC-003 | Dashboard information is displayed through independent widgets.                   |
| CC-004 | Widgets are configurable, with advanced freeform layouts deferred.                |
| CC-005 | The three perspectives are Overview, Performance and Attention.                   |
| CC-006 | Dashboards are role-aware and permission-controlled.                              |
| CC-007 | Doku Intelligence includes evidence and distinguishes recommendations from facts. |
| CC-008 | The desktop receives dashboard information through Django APIs.                   |
| CC-009 | Offline and cached information must be clearly identified.                        |
| CC-010 | The initial design prioritises a single-window desktop experience.                |

**These are design proposals at this stage, not yet formally accepted architectural decisions.**

## **What comes next**

The next screen should be the **Doku POS Terminal**. It is one of the most important screens for our first stationery and printing business pilot, and its design must prioritise transaction speed, ease of use, barcode support, cash payments, receipts and reliable offline operation.

Once the Command Centre and POS Terminal are designed together, we will have a strong foundation for the first working Doku desktop prototype.