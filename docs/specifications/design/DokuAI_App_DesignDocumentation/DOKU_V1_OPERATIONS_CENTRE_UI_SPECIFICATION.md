The Operations Centre will connect the work already defined in POS, Inventory, Printing, Procurement and Finance. Its purpose is to give business owners and authorised managers a unified view of what is happening, what needs attention, who is responsible, and what must happen next.

**Proposed filename:** `DOKU_V1_OPERATIONS_CENTRE_UI_SPECIFICATION.md`

# **DOKU V1 OPERATIONS CENTRE UI SPECIFICATION**

```
# Doku V1 Operations Centre UI Specification

**Product:** Doku
**Company:** DokuAI
**Document:** Operations Centre UI Specification
**Version:** 1.0
**Status:** Proposed UI Specification
**Platform:** Doku V1 Desktop
**Primary UI Framework:** KivyMD
**Backend:** Django + Django REST Framework
**Architecture:** Doku V1 Modular Monolith

---

# 1. Purpose

The Doku Operations Centre is the central workspace for managing,
coordinating and monitoring daily business operations.

It provides a unified operational view across business departments,
employees, tasks, customer orders, production, inventory, procurement,
deliveries and service activities.

Rather than requiring managers to open several independent modules
to understand the state of their business, the Operations Centre
brings operational information together.

It helps answer six essential questions:

1. What is happening in the business right now?
2. What work needs to be completed?
3. What is delayed, blocked or at risk?
4. Who is responsible for each activity?
5. Which departments require attention?
6. What actions should happen next?

The Operations Centre is not intended to replace specialised
business modules.

It coordinates their workflows and presents relevant operational
information through one workspace.

---

# 2. Design Principles

## 2.1 Unified Operational Visibility

The Operations Centre must present relevant operational information
from connected Doku business modules.

Examples:

- POS: sales activity and transaction exceptions.
- Printing Centre: printing jobs and production status.
- Inventory Centre: low-stock alerts and stock availability.
- Procurement Centre: outstanding purchase orders and deliveries.
- Customer Centre: unresolved customer requests and complaints.
- Finance Centre: operationally relevant payment and cash exceptions.
- Fleet & Logistics: deliveries and vehicle activities when enabled.

The Operations Centre should not maintain duplicate copies of
departmental business records.

It consumes authorised information through service APIs and events.

## 2.2 Workflow-Centred Design

The primary unit of operational coordination is the workflow.

Examples:

- Customer order fulfilment.
- Printing production.
- Stock replenishment.
- Supplier delivery receiving.
- Customer collection.
- Delivery dispatch.
- Equipment maintenance.
- Customer complaint resolution.

Each workflow must have:

- A defined lifecycle.
- A current status.
- An assigned owner or responsible team.
- A priority where applicable.
- Relevant deadlines.
- A record of significant events.
- Defined completion conditions.
- Exception and escalation handling.

## 2.3 Task-Based Operations

Operational work should be represented through actionable tasks.

A task may originate from:

- A manager.
- An employee.
- A customer order.
- A business workflow.
- A system event.
- An authorised Doku AI recommendation.

Tasks must have clear ownership and status.

## 2.4 Human Accountability

Doku may recommend assignments, identify delays and coordinate
workflows.

However, consequential decisions remain subject to the business's
authority and approval rules.

AI must not silently:

- Assign restricted work to unauthorised employees.
- Approve purchases.
- Approve financial transactions.
- Change employee authority.
- Close unresolved incidents.
- Override production quality requirements.

## 2.5 Role-Aware Interface

Different users require different operational views.

Examples:

- Business Owner: overall operational performance.
- Regional Manager: regional and branch operations.
- Branch Manager: branch activities and employee responsibilities.
- Department Supervisor: departmental workflow and task performance.
- Employee: assigned tasks and relevant operational instructions.

Visibility and action permissions must be enforced independently.

---

# 3. Operations Centre UI Architecture

The Operations Centre uses the established Doku global interface shell.

It consists of seven primary regions.

1. Operations Navigation Panel.
2. Operations Command Bar.
3. Operations Overview.
4. Live Operations Workspace.
5. Task and Workflow Centre.
6. Operational Activity Timeline.
7. Doku Operations Assistant.

## 3.1 Overall Layout

The proposed desktop arrangement:

 --------------------------------------------------------------
| DOKU GLOBAL NAVIGATION                                       |
|--------------------------------------------------------------|
| Operations Centre       Search       Context       Profile   |
|--------------------------------------------------------------|
|                                                              |
| Operations Navigation | Main Operations Workspace           |
|                       |                                      |
| Overview              | Operational KPI Cards                |
| Live Operations       |--------------------------------------|
| Task Centre           | Operational Attention                 |
| Workflow Monitor      |--------------------------------------|
| Department View       | Live Orders / Production / Tasks      |
| Schedule              |                                      |
| Exceptions            |--------------------------------------|
| Reports               | Activity Timeline                    |
|                       |                                      |
|--------------------------------------------------------------|
| DOKU OPERATIONS ASSISTANT                                    |
 --------------------------------------------------------------

The interface must support the established Doku Workspace Manager.

Individual panels may be:

- Docked.
- Detached.
- Resized.
- Minimized.
- Maximized.
- Moved to another monitor.
- Repositioned within supported workspace layouts.

The Operations Centre must also support saved workspace profiles.

---

# 4. Operations Navigation Panel

The navigation panel provides access to operational workspaces.

## 4.1 Navigation Structure

Operations Centre
|
|-- Overview
|
|-- Live Operations
|   |-- Orders & Fulfilment
|   |-- Production
|   |-- Customer Service
|   |-- Deliveries
|   |-- Equipment & Resources
|
|-- Task Centre
|   |-- My Tasks
|   |-- Team Tasks
|   |-- Unassigned Tasks
|   |-- Completed Tasks
|
|-- Workflow Monitor
|   |-- Active Workflows
|   |-- Delayed Workflows
|   |-- Blocked Workflows
|   |-- Workflow History
|
|-- Department View
|   |-- Sales
|   |-- Printing
|   |-- Inventory
|   |-- Procurement
|   |-- Administration
|
|-- Schedule
|   |-- Daily Schedule
|   |-- Weekly Schedule
|   |-- Upcoming Activities
|
|-- Exceptions & Alerts
|
|-- Operational Reports
|
|-- Operations Settings

The available departments and navigation items depend on the
business profile, enabled modules and user permissions.

---

# 5. Operations Command Bar

The Command Bar provides global operational controls.

## 5.1 Components

- Current business and branch context.
- Workspace title.
- Global operational search.
- Date and time context.
- Operational filters.
- Create Task.
- Create Workflow.
- Notifications.
- Doku Assistant.
- User and role menu.

## 5.2 Global Search

Search must support:

- Task references.
- Order references.
- Printing job references.
- Employee names.
- Customer names.
- Supplier names.
- Workflow references.
- Equipment references.
- Incident references.

Search results must respect the user's permissions.

## 5.3 Quick Actions

Authorised users may access:

- Create Task.
- Assign Task.
- Create Operational Notice.
- Create Workflow.
- Record Operational Issue.
- Open Live Operations.
- Review Exceptions.
- View Team Schedule.

Actions must invoke the relevant business service rather than
creating duplicate records inside the Operations Centre.

---

# 6. Operations Overview

The Overview is the default landing workspace.

It provides a concise operational picture of the business.

## 6.1 KPI Cards

Recommended KPI cards:

| KPI | Description |
|---|---|
| Active Orders | Orders currently being fulfilled |
| Active Tasks | Tasks not yet completed |
| Overdue Tasks | Tasks past their deadlines |
| Active Workflows | Workflows currently in progress |
| Blocked Workflows | Workflows awaiting intervention |
| Production Jobs | Jobs currently being produced |
| Pending Deliveries | Deliveries not yet completed |
| Open Exceptions | Unresolved operational issues |

Each KPI must support drill-down into its underlying records.

A KPI must not display a misleading total when its source data
is unavailable or incomplete.

## 6.2 Operational Attention

This section highlights activities requiring intervention.

Examples:

- Customer order delayed.
- Printing job awaiting approval.
- Printer unavailable.
- Stock shortage affecting an order.
- Supplier delivery overdue.
- Customer collection overdue.
- Task unassigned.
- Workflow blocked.
- Equipment maintenance required.

Each item should display:

- Issue title.
- Related record.
- Department.
- Priority.
- Time detected.
- Responsible person or team, if assigned.
- Current status.
- Recommended next action, where available.

The interface must distinguish between confirmed problems,
potential risks and AI-generated recommendations.

## 6.3 Operational Performance

Suggested indicators:

- Orders completed today.
- Tasks completed today.
- Workflows completed.
- Average order fulfilment time.
- Average task completion time.
- Production completion rate.
- Outstanding operational workload.

Performance indicators must include their measurement period
and calculation definition.

Comparisons must use consistent periods and data definitions.

## 6.4 Department Activity Summary

Each enabled department receives a summary card.

Example:

PRINTING
- Jobs received.
- Jobs in production.
- Jobs awaiting approval.
- Jobs ready for collection.
- Delayed jobs.

INVENTORY
- Low-stock products.
- Pending stock receipts.
- Open stocktaking activities.
- Stock discrepancies.

PROCUREMENT
- Pending purchase requests.
- Orders awaiting approval.
- Outstanding supplier deliveries.
- Receiving discrepancies.

CUSTOMER SERVICE
- Open customer requests.
- Unresolved complaints.
- Orders awaiting customer response.

The cards must be configurable according to the business profile.

---

# 7. Live Operations Workspace

Live Operations provides a real-time or near-real-time view of
business activities.

It is designed for managers and supervisors coordinating daily work.

## 7.1 Main Views

The workspace supports five primary views:

1. Live Operations.
2. Order and Fulfilment Board.
3. Production Board.
4. Department Board.
5. Resource and Schedule View.

Users can switch between supported views without losing
their selected business context.

## 7.2 Live Operations View

Displays active operational records grouped by their current
status or department.

Example:

| Activity | Department | Status | Priority |
|---|---|---|---|
| Customer Order 1042 | Sales | Processing | Normal |
| Print Job 2081 | Printing | In Production | High |
| Stock Receipt 332 | Inventory | Awaiting Inspection | Normal |
| Supplier Order 118 | Procurement | Awaiting Delivery | Normal |

Selecting a record opens its detail panel or the owning module.

## 7.3 Order and Fulfilment Board

The board coordinates customer orders across departments.

Suggested columns:

- Received.
- Confirmed.
- Awaiting Resources.
- Processing.
- Quality Check.
- Ready for Collection.
- Out for Delivery.
- Completed.
- Exception.

Not every order uses every stage.

The owning order workflow defines which transitions are valid.

Examples:

A stationery order may move from confirmation to picking,
packing and collection.

A printing order may move through file inspection, quotation,
approval, production, quality check and collection.

The Operations Centre displays the authoritative order status
provided by the Order Management service.

## 7.4 Production Board

The Production Board provides a unified view of active
production activities.

For the initial Stationery & Printing business profile,
this includes:

- Printing jobs.
- Photocopying jobs.
- Scanning jobs.
- Document preparation.
- Creative production jobs where enabled.

Production cards should display:

- Job reference.
- Customer.
- Job description.
- Required completion time.
- Assigned operator.
- Production status.
- Priority.
- Related task.
- Relevant warnings.

Production-specific settings and quality requirements remain
managed by the Printing Centre or Creative Studio.

The Operations Centre coordinates; it does not replace
production controls.

## 7.5 Department Board

The Department Board provides a department-specific operational
overview.

Users may switch between departments they are authorised to view.

Each department can display:

- Active tasks.
- Pending approvals.
- Active workflows.
- Staff assignments.
- Exceptions.
- Upcoming deadlines.
- Department notices.

Department managers may create and assign work within their
authority.

---

# 8. Task Centre

The Task Centre is one of the most important parts of the
Operations Centre.

It manages operational responsibilities across the business.

## 8.1 Task Categories

Tasks may be classified as:

- Operational.
- Customer Service.
- Sales.
- Printing and Production.
- Inventory.
- Procurement.
- Administration.
- Maintenance.
- Delivery.
- Compliance.
- Management.
- AI-Generated Recommendation.

The category list must be configurable.

## 8.2 Task Lifecycle

Proposed task lifecycle:

Draft
  |
  v
Assigned
  |
  v
Accepted
  |
  v
In Progress
  |
  +------> Blocked
  |           |
  |           v
  |       Unblocked
  |           |
  +-----------+
  |
  v
Awaiting Review
  |
  +------> Rejected / Reopened
  |
  v
Completed

Cancelled tasks must retain their history.

Not every task requires a review stage.

The task configuration determines whether review is mandatory.

## 8.3 Task Creation

The Create Task screen includes:

### General Information
- Task title.
- Description.
- Category.
- Priority.
- Related department.
- Related customer, order or workflow.
- Attachments where permitted.

### Responsibility
- Assigned employee.
- Assigned team.
- Task creator.
- Reviewing supervisor, if required.

### Scheduling
- Start date.
- Due date.
- Expected duration.
- Reminder configuration.

### Completion Requirements
- Completion description.
- Checklist.
- Required evidence or attachments.
- Supervisor review requirement.

### Permissions
Only authorised users may assign work to other employees.

An employee may create a task for themselves where permitted.

## 8.4 Task Details Panel

The task details panel includes:

- Task title and reference.
- Description.
- Current status.
- Priority.
- Assigned employee.
- Department.
- Created date.
- Due date.
- Related workflow.
- Checklist.
- Attachments.
- Comments.
- Activity history.

Available actions depend on task permissions and status.

## 8.5 Task Views

The Task Centre supports:

### My Tasks
Work assigned to the current user.

### Team Tasks
Tasks belonging to the user's authorised team.

### Unassigned Tasks
Tasks awaiting assignment.

### Overdue Tasks
Tasks whose due dates have passed and remain incomplete.

### Completed Tasks
Historical completed tasks.

### Task Board
A visual status-based task board.

### Task List
A sortable and filterable table.

### Task Calendar
Tasks arranged by due date.

## 8.6 Task Dependencies

V1 should support basic task dependencies.

Example:

1. Receive customer document.
2. Inspect document.
3. Prepare quotation.
4. Obtain approval.
5. Complete production.

A dependent task must not be treated as ready when its required
predecessor is incomplete.

Complex project scheduling is deferred.

---

# 9. Workflow Monitor

The Workflow Monitor provides visibility into business processes.

A workflow is a structured sequence of activities and transitions.

## 9.1 Workflow Categories

- Customer Order Fulfilment.
- Printing Production.
- Stock Replenishment.
- Procurement.
- Supplier Receiving.
- Customer Complaint Resolution.
- Delivery Fulfilment.
- Equipment Maintenance.
- Employee Administration.

Only workflows enabled for the business are displayed.

## 9.2 Workflow Monitor Overview

Each workflow record displays:

- Workflow reference.
- Workflow type.
- Related business record.
- Current stage.
- Current responsible party.
- Started date.
- Expected completion.
- Last activity.
- Overall status.

## 9.3 Workflow Status

Proposed standard statuses:

- Draft.
- Active.
- Awaiting Action.
- Awaiting Approval.
- Blocked.
- Delayed.
- Completed.
- Cancelled.
- Failed.

A workflow may also have a separate health indicator:

- On Track.
- At Risk.
- Delayed.
- Blocked.

Health indicators are calculated from workflow rules,
deadlines and unresolved dependencies.

## 9.4 Workflow Details

The details panel contains:

- Workflow overview.
- Workflow stage diagram.
- Completed steps.
- Current step.
- Upcoming steps.
- Responsible employees.
- Dependencies.
- Related records.
- Approval history.
- Exceptions.
- Event timeline.

Users may open the owning module to perform specialised
operations.

## 9.5 Workflow Exceptions

An exception occurs when normal workflow progression cannot
continue.

Examples:

- Required stock unavailable.
- Customer has not approved a quotation.
- Supplier delivery incomplete.
- Printer failure.
- Required employee unavailable.
- Payment condition not satisfied.
- Approval rejected.

Each exception must include:

- Exception type.
- Description.
- Related workflow.
- Detection time.
- Severity.
- Responsible party.
- Resolution status.

Exceptions must not be silently discarded.

---

# 10. Schedule and Operational Calendar

The Schedule workspace helps managers plan operational activities.

## 10.1 Calendar Views

- Daily.
- Weekly.
- Monthly.
- Department Schedule.
- Employee Schedule.
- Workflow Schedule.

## 10.2 Scheduled Activities

Examples:

- Task deadlines.
- Customer collection times.
- Production commitments.
- Supplier deliveries.
- Stocktaking.
- Equipment maintenance.
- Scheduled meetings.
- Delivery assignments.

The calendar should display activities from connected services
without duplicating their source records.

## 10.3 Employee Availability

Where workforce scheduling is enabled, authorised managers
may view:

- Scheduled working hours.
- Approved leave.
- Assigned shifts.
- Task commitments.
- Availability indicators.

Employee scheduling must integrate with the Administration
and Workforce services.

The Operations Centre must not independently create a separate
employee attendance or leave ledger.

## 10.4 Conflict Detection

The system may identify:

- Overlapping assignments.
- Employee over-allocation.
- Conflicting deadlines.
- Unavailable resources.
- Production capacity conflicts.

AI may explain conflicts and recommend alternatives.

Managers retain authority over assignments.

---

# 11. Exceptions and Operational Alerts

This workspace centralises issues that require attention.

## 11.1 Alert Categories

- Customer.
- Sales.
- Orders.
- Production.
- Inventory.
- Procurement.
- Finance.
- Workforce.
- Equipment.
- Delivery.
- System and Synchronisation.

## 11.2 Alert Severity

Proposed severity levels:

| Level | Meaning |
|---|---|
| Informational | Useful operational information |
| Low | Minor issue requiring awareness |
| Medium | Issue requiring attention |
| High | Significant operational disruption |
| Critical | Immediate intervention required |

Severity must be based on defined rules.

AI-generated severity suggestions must be distinguishable
from confirmed system classifications.

## 11.3 Alert Lifecycle

Detected
  |
  v
Open
  |
  v
Acknowledged
  |
  v
Assigned
  |
  v
Investigating
  |
  +------> Escalated
  |
  v
Resolved
  |
  v
Closed

A closed alert must retain its resolution history.

## 11.4 Escalation Rules

Authorised administrators may configure escalation rules.

Examples:

- Overdue task escalates to supervisor.
- Blocked production job escalates to department manager.
- Critical equipment failure notifies the branch manager.
- Supplier delivery delay notifies procurement.
- Unresolved customer complaint escalates to customer service
  management.

Escalation must respect notification preferences, authority
and organisational hierarchy.

---

# 12. Operational Activity Timeline

The Activity Timeline provides a chronological view of
significant operational events.

Examples:

- New customer order received.
- Printing job approved.
- Task assigned.
- Task accepted.
- Stock received.
- Supplier delivery discrepancy recorded.
- Production started.
- Customer order completed.
- Exception raised.
- Manager approval recorded.

Each event should contain:

- Event reference.
- Event type.
- Date and time.
- Originating service.
- Related record.
- Actor or service identity.
- Relevant status transition.

The timeline must not expose private employee or customer
information beyond the user's permissions.

The event timeline is a presentation of source events.
It is not a replacement for authoritative audit records.

---

# 13. Doku Operations Assistant

The Operations Assistant provides AI-supported operational
analysis and coordination.

It is part of the established Doku Intelligence environment.

## 13.1 Assistant Capabilities

The assistant may:

- Summarise current operational activity.
- Identify delayed workflows.
- Identify unassigned tasks.
- Explain operational exceptions.
- Highlight resource conflicts.
- Recommend task assignments.
- Recommend workflow adjustments.
- Identify recurring operational bottlenecks.
- Prepare daily operational summaries.
- Answer questions about authorised operational records.

## 13.2 Example Interactions

User:
"Show me everything that needs attention today."

Doku:
"Three operational issues require attention:

1. Two printing jobs are overdue.
2. One supplier delivery is incomplete.
3. One customer order is waiting for stock.

The printing jobs are assigned to the Printing Department.
The supplier delivery is assigned to Procurement."

User:
"Which employee has the most outstanding tasks?"

Doku:
The assistant may provide a permission-appropriate workload
summary, including task counts and due dates.

The assistant must explain the measurement period and
avoid treating task quantity alone as employee performance.

User:
"Can you prepare tomorrow's operational schedule?"

Doku:
The assistant may prepare a proposed schedule using known
tasks, availability and operational requirements.

The schedule must be reviewed and approved by an authorised
manager before consequential assignments are applied.

## 13.3 AI Authority Restrictions

The assistant cannot:

- Approve its own recommendations.
- Change employee permissions.
- Approve purchases or payments.
- Modify financial records.
- Delete operational history.
- Override department controls.
- Close critical exceptions without required evidence.
- Bypass customer approval.
- Change production requirements without authority.

AI recommendations must display their supporting evidence
and uncertainty where relevant.

---

# 14. Departmental Coordination

The Operations Centre connects department activities while
preserving each department's ownership.

## 14.1 Sales and POS

Operations Centre receives:

- Sales activity events.
- Order status changes.
- Held orders where operationally relevant.
- Customer fulfilment requirements.
- Sales exceptions.

POS remains responsible for:

- Transactions.
- Payments.
- Cash register sessions.
- Receipts.
- Returns and refunds.

## 14.2 Printing Centre

Operations Centre receives:

- Printing job status.
- Production progress.
- Job assignment.
- Completion events.
- Quality exceptions.
- Collection readiness.

Printing Centre remains responsible for:

- File inspection.
- Print configuration.
- Quotation calculation.
- Production controls.
- Print quality records.
- Material consumption records.

## 14.3 Inventory Centre

Operations Centre receives:

- Low-stock alerts.
- Stock shortages.
- Stock receiving events.
- Stocktaking exceptions.
- Inventory-related order constraints.

Inventory Centre remains responsible for stock balances,
movements, adjustments and valuation.

## 14.4 Procurement Centre

Operations Centre receives:

- Purchase request status.
- Purchase order status.
- Supplier delivery events.
- Receiving exceptions.
- Delayed supplier deliveries.

Procurement Centre remains responsible for purchasing
records, supplier quotations, purchase orders and receiving.

## 14.5 Finance Centre

Operations Centre receives selected operational indicators:

- Payment-related order exceptions.
- Outstanding operational approvals.
- Cash-management alerts where authorised.
- Relevant customer account restrictions.

Finance Centre remains responsible for:

- Accounting records.
- Journal entries.
- Receivables.
- Payables.
- Financial reconciliation.
- Financial reports.

## 14.6 Customer Centre

Operations Centre receives:

- Customer service requests.
- Complaints requiring action.
- Customer order issues.
- Customer response requirements.

Customer Centre remains responsible for customer profiles,
communications and customer history.

---

# 15. Operational Reports

The Reports workspace provides operational summaries.

## 15.1 Standard Reports

- Daily Operations Summary.
- Outstanding Tasks.
- Overdue Tasks.
- Task Completion.
- Workflow Performance.
- Workflow Delays.
- Department Workload.
- Order Fulfilment.
- Printing Production.
- Supplier Delivery Performance.
- Operational Exceptions.
- Resource Utilisation.

## 15.2 Report Filters

- Date range.
- Business.
- Branch.
- Department.
- Employee.
- Task category.
- Workflow type.
- Priority.
- Status.

Available filters depend on permissions and enabled services.

## 15.3 Report Output

V1 should support:

- On-screen report viewing.
- PDF export.
- CSV export where appropriate.
- Print.
- Scheduled report generation as a later enhancement.

Reports must identify their data period and source.

---

# 16. Operational Settings

The Operations Settings workspace manages operational behaviour.

## 16.1 Settings Categories

### General
- Default Operations workspace.
- Default date range.
- Refresh behaviour.
- Default operational view.

### Task Settings
- Task categories.
- Priority levels.
- Default task statuses.
- Task review requirements.
- Task reminder rules.

### Workflow Settings
- Enabled workflow types.
- Workflow notifications.
- Escalation rules.
- Default workflow views.

### Department Settings
- Department visibility.
- Department supervisors.
- Department dashboards.
- Operational responsibilities.

### Alert Settings
- Alert categories.
- Severity rules.
- Notification preferences.
- Escalation configuration.

### Schedule Settings
- Business operating hours.
- Calendar defaults.
- Reminder rules.
- Time zone.

Settings must be permission-controlled and versioned where
changes affect operational behaviour.

---

# 17. Record Details and Navigation

The Operations Centre must provide consistent navigation
to source records.

Examples:

- Selecting a printing job opens its details in Printing Centre.
- Selecting a product shortage opens the Inventory Centre record.
- Selecting a purchase order opens Procurement Centre.
- Selecting a customer complaint opens Customer Centre.
- Selecting a payment exception opens the relevant Finance or
  POS record according to the issue type.

The user should retain the current Operations workspace
context when navigating to a related record where practical.

The Workspace Manager should support opening related records
in a docked panel, tab, floating window or separate monitor.

---

# 18. Permissions and Access Control

Operations Centre permissions are governed by Doku Identity,
Organisation and Authority services.

## 18.1 Example Permission Matrix

| Capability | Owner | Branch Manager | Supervisor | Employee |
|---|---|---|---|---|
| View overall operations | Yes | Scoped | Department | Limited |
| View department activity | Yes | Scoped | Assigned | Limited |
| Create tasks | Yes | Yes | Yes | Configurable |
| Assign tasks | Yes | Yes | Department | Restricted |
| Change task status | Yes | Yes | Yes | Assigned tasks |
| Create workflows | Yes | Yes | Configurable | Restricted |
| Approve workflows | Configurable | Scoped | Scoped | No |
| View exceptions | Yes | Scoped | Department | Assigned |
| Resolve exceptions | Yes | Scoped | Department | Assigned |
| Change operational settings | Yes | Restricted | No | No |
| View operational reports | Yes | Scoped | Department | Limited |

This is a proposed baseline.

Actual permissions must be configurable through Doku Authority.

## 18.2 Separation of Duties

A user must not automatically receive approval authority
merely because they can view or coordinate an activity.

For example:

- A task creator may not be its required reviewer.
- A purchase requester may not approve their own purchase.
- An employee may not override a manager's restricted decision.
- AI cannot approve its own generated recommendation.

---

# 19. Data Ownership and Integrity

The Operations Centre is a coordination and presentation layer.

It must not become a second source of truth for departmental data.

## 19.1 Record Ownership

| Record | Authoritative Service |
|---|---|
| Sales transaction | POS |
| Payment | POS / Finance according to payment type |
| Stock balance | Inventory |
| Stock movement | Inventory |
| Printing job | Printing |
| Purchase order | Procurement |
| Supplier record | Procurement / Supplier domain |
| Customer profile | Customer Centre |
| Financial journal | Finance |
| Employee identity | Identity |
| Department structure | Organisation |
| Task | Task / Operations domain |
| Workflow state | Owning workflow service |

Where a record belongs to another service, the Operations Centre
must use its reference and authorised API.

## 19.2 Data Consistency

The Operations Centre must:

- Display source timestamps where relevant.
- Identify stale information.
- Handle unavailable services.
- Avoid presenting incomplete information as complete.
- Respect event-processing delays.
- Support refresh and recovery.
- Prevent duplicate task creation from repeated events.

## 19.3 Operational Event Processing

The initial implementation should use the established
Doku V1 database-backed outbox/event architecture.

Events must be:

- Persistently recorded.
- Identifiable.
- Versioned.
- Idempotently processed.
- Traceable.
- Recoverable after application restart.

A broker may be introduced later when justified.

---

# 20. Proposed Backend API Specification

The following endpoints are proposed examples for the
Doku V1 API architecture.

All endpoints require authentication and permission checks.

## 20.1 Operations Overview

GET /api/v1/operations/overview/

GET /api/v1/operations/kpis/

GET /api/v1/operations/department-summary/

GET /api/v1/operations/attention/

## 20.2 Tasks

GET /api/v1/operations/tasks/

POST /api/v1/operations/tasks/

GET /api/v1/operations/tasks/{task_id}/

PATCH /api/v1/operations/tasks/{task_id}/

POST /api/v1/operations/tasks/{task_id}/assign/

POST /api/v1/operations/tasks/{task_id}/accept/

POST /api/v1/operations/tasks/{task_id}/start/

POST /api/v1/operations/tasks/{task_id}/block/

POST /api/v1/operations/tasks/{task_id}/complete/

POST /api/v1/operations/tasks/{task_id}/review/

POST /api/v1/operations/tasks/{task_id}/comments/

## 20.3 Workflows

GET /api/v1/operations/workflows/

GET /api/v1/operations/workflows/{workflow_id}/

GET /api/v1/operations/workflows/{workflow_id}/timeline/

GET /api/v1/operations/workflows/{workflow_id}/exceptions/

POST /api/v1/operations/workflows/{workflow_id}/actions/

## 20.4 Exceptions

GET /api/v1/operations/exceptions/

GET /api/v1/operations/exceptions/{exception_id}/

POST /api/v1/operations/exceptions/{exception_id}/acknowledge/

POST /api/v1/operations/exceptions/{exception_id}/assign/

POST /api/v1/operations/exceptions/{exception_id}/resolve/

## 20.5 Schedule

GET /api/v1/operations/schedule/

GET /api/v1/operations/schedule/availability/

POST /api/v1/operations/schedule/proposals/

POST /api/v1/operations/schedule/proposals/{proposal_id}/approve/

## 20.6 Reports

GET /api/v1/operations/reports/

POST /api/v1/operations/reports/generate/

POST /api/v1/operations/reports/export/

These endpoints are conceptual contracts, not final serializers
or implementation commitments.

The final API specification must define request schemas,
response schemas, permissions, validation and error handling.

---

# 21. KivyMD Component Architecture

Suggested package structure:

doku/
└── components/
    └── operations_centre/
        ├── __init__.py
        ├── manifest.json
        ├── component.py
        │
        ├── navigation/
        │   ├── operations_navigation.py
        │   └── navigation_items.py
        │
        ├── command_bar/
        │   ├── operations_command_bar.py
        │   └── search.py
        │
        ├── overview/
        │   ├── overview_screen.py
        │   ├── kpi_cards.py
        │   ├── attention_panel.py
        │   ├── department_summary.py
        │   └── performance_panel.py
        │
        ├── live_operations/
        │   ├── live_operations_screen.py
        │   ├── order_board.py
        │   ├── production_board.py
        │   ├── department_board.py
        │   └── resource_view.py
        │
        ├── tasks/
        │   ├── task_centre.py
        │   ├── task_list.py
        │   ├── task_board.py
        │   ├── task_calendar.py
        │   ├── task_form.py
        │   ├── task_details.py
        │   └── task_checklist.py
        │
        ├── workflows/
        │   ├── workflow_monitor.py
        │   ├── workflow_list.py
        │   ├── workflow_details.py
        │   ├── workflow_timeline.py
        │   └── workflow_exceptions.py
        │
        ├── schedule/
        │   ├── schedule_screen.py
        │   ├── daily_schedule.py
        │   └── weekly_schedule.py
        │
        ├── exceptions/
        │   ├── exception_centre.py
        │   ├── exception_details.py
        │   └── escalation_panel.py
        │
        ├── activity/
        │   └── activity_timeline.py
        │
        ├── assistant/
        │   └── operations_assistant.py
        │
        ├── reports/
        │   ├── operations_reports.py
        │   └── report_filters.py
        │
        ├── settings/
        │   └── operations_settings.py
        │
        ├── services/
        │   ├── operations_api.py
        │   ├── task_service.py
        │   ├── workflow_service.py
        │   ├── exception_service.py
        │   └── schedule_service.py
        │
        ├── state/
        │   └── operations_state.py
        │
        └── tests/
            ├── test_task_views.py
            ├── test_workflow_views.py
            ├── test_permissions.py
            └── test_operational_states.py

The UI must communicate with Django through approved Doku APIs.

It must not directly modify database records.

---

# 22. Loading, Empty, Error and Offline States

Every major Operations Centre view must support:

## Loading
Display skeletons or loading indicators while information
is being retrieved.

## Empty
Explain that no records currently match the selected view.

Example:
"No active workflows found."

## Error
Display a clear explanation and an appropriate retry action.

## Offline
Display the last successfully synchronised information,
including its timestamp.

Users must be able to distinguish between:

- Current information.
- Cached information.
- Pending local changes.
- Unavailable information.
- Failed synchronisation.

The interface must never imply that a task or workflow
was successfully updated when the backend has not confirmed it.

---

# 23. Notifications and Reminders

The Operations Centre integrates with Doku's Notification Centre.

Supported notification types:

- Task assignment.
- Task deadline.
- Task overdue.
- Workflow blocked.
- Workflow delayed.
- Approval required.
- Operational exception.
- Schedule change.
- Department notice.

Notifications must respect user preferences and authority.

Repeated events must not create uncontrolled duplicate alerts.

---

# 24. Security and Audit Requirements

The Operations Centre must follow Doku's established security
architecture.

Requirements:

- Authenticated access.
- Role and permission enforcement.
- Business and branch data isolation.
- Department-level access controls.
- Secure attachment handling.
- Auditable task assignments.
- Auditable status transitions.
- Auditable workflow actions.
- Approval history.
- Controlled exports.
- Privacy-aware employee information.
- Secure API communication.

Sensitive operational records must not be exposed through
AI context unless authorised.

---

# 25. V1 Implementation Scope

The Operations Centre must be useful without requiring
the full future Doku ecosystem.

## 25.1 Included in V1

1. Operations Overview.
2. Operational KPI cards.
3. Operational Attention panel.
4. Department summaries.
5. Basic Live Operations view.
6. Task creation and assignment.
7. My Tasks and Team Tasks.
8. Task list and basic status board.
9. Task details and activity history.
10. Basic task deadlines and reminders.
11. Workflow visibility.
12. Workflow status and exception display.
13. Basic operational alerts.
14. Operational Activity Timeline.
15. Integration with POS, Printing, Inventory and Procurement.
16. Basic operational reports.
17. Role-aware navigation and permissions.
18. Cached information and offline status indicators.

## 25.2 Limited V1 Capabilities

The following should be implemented only where the underlying
service already supports them:

- Department schedules.
- Employee availability.
- Workflow dependencies.
- Automated escalation.
- AI-generated task recommendations.
- AI operational summaries.

## 25.3 Deferred Beyond V1

- Advanced workforce scheduling.
- Complex project management.
- Automated resource optimisation.
- Multi-branch command orchestration.
- Advanced production capacity planning.
- Full logistics route optimisation.
- Autonomous operational agents.
- Advanced predictive operational analytics.
- Complex workflow designer.
- Third-party operational workflow marketplace.

The architecture should preserve integration points for these
capabilities without implementing them prematurely.

---

# 26. Acceptance Criteria

The Operations Centre V1 is acceptable when:

1. Authorised users can open the Operations Centre.
2. The Overview displays operational information from
   connected business modules.
3. KPI cards link to relevant source records.
4. Users can create operational tasks.
5. Authorised users can assign tasks.
6. Employees can view their assigned tasks.
7. Task status changes are validated by the backend.
8. Task history is retained.
9. Managers can view team tasks within their authority.
10. Active workflows can be monitored.
11. Blocked and delayed workflows can be identified.
12. Operational exceptions can be reviewed.
13. The Activity Timeline displays relevant events.
14. The Operations Centre does not duplicate authoritative
    departmental records.
15. Permissions are enforced by Django.
16. Cached and live information are distinguishable.
17. Failed updates are not falsely reported as successful.
18. The interface integrates with the Doku Workspace Manager.
19. The Operations Centre works with the Stationery & Printing
    business profile.
20. The implementation passes relevant automated tests.

---

# 27. Proposed UI and Architecture Decisions

The following decisions are proposed for formal review.
They are not considered accepted until explicitly approved.

| ID | Proposed Decision |
|---|---|
| OPS-001 | Operations Centre is the central daily operational coordination workspace. |
| OPS-002 | The workspace uses the established Doku global UI shell. |
| OPS-003 | Workflow and task visibility are core functions. |
| OPS-004 | Departmental records remain owned by their respective services. |
| OPS-005 | The Operations Centre does not duplicate POS, Inventory, Finance or Procurement ledgers. |
| OPS-006 | The Operations Centre supports role-aware operational dashboards. |
| OPS-007 | Task management is included in V1. |
| OPS-008 | Workflow monitoring is included in V1. |
| OPS-009 | Operational exceptions are centrally visible. |
| OPS-010 | Operational reports are included in V1 at a basic level. |
| OPS-011 | The Operations Assistant may analyse and recommend actions but cannot bypass authority controls. |
| OPS-012 | Department-specific operational views are configurable. |
| OPS-013 | The Operations Centre integrates with the Doku Workspace Manager. |
| OPS-014 | The Operations Centre uses the database-backed outbox/event architecture in V1. |
| OPS-015 | Advanced workflow design and autonomous coordination are deferred. |
| OPS-016 | The Operations Centre must support offline and cached operational visibility. |

---

# 28. Final Design Position

The Doku Operations Centre is the operational coordination
layer of the Doku Business Environment.

Its purpose is to connect the work of different business
departments into a unified operational picture.

It gives managers visibility, gives employees clarity about
their responsibilities, and gives Doku Intelligence the
context needed to provide useful operational assistance.

The Operations Centre must remain:

- Unified.
- Role-aware.
- Workflow-centred.
- Task-driven.
- Auditable.
- Permission-controlled.
- Offline-conscious.
- AI-assisted but human-governed.

The defining principle is:

**Doku should not merely show business information.
It should help the business coordinate and complete its work.**
```

## **Next document in the UI specification sequence**

`DOKU_V1_BUSINESS_INTELLIGENCE_CENTRE_UI_SPECIFICATION.md`

This will define how Doku turns operational and financial records into meaningful business insights, performance analysis, forecasts, risks, opportunities and management reports—while keeping every insight traceable to its source data.