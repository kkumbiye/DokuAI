Next is the **Doku V1 Administration and Workforce Centre**. This specification establishes how a business manages its people, organisational structure, employee responsibilities, attendance, schedules, leave, internal communications and administrative records.

It also lays the foundation for Doku's future Human–AI Collaborative Workforce, while keeping V1 focused on practical human workforce management.

**Proposed filename:** `DOKU_V1_ADMINISTRATION_AND_WORKFORCE_CENTRE_UI_SPECIFICATION.md`

# **DOKU V1 ADMINISTRATION AND WORKFORCE CENTRE UI SPECIFICATION**

```
# Doku V1 Administration and Workforce Centre UI Specification

**Product:** Doku
**Company:** DokuAI
**Document:** Administration and Workforce Centre UI Specification
**Version:** 1.0
**Status:** Proposed UI Specification
**Platform:** Doku V1 Desktop
**Primary UI Framework:** KivyMD
**Backend:** Django + Django REST Framework
**Architecture:** Doku V1 Modular Monolith

---

# 1. Purpose

The Doku Administration and Workforce Centre is the central
workspace for managing an organisation's people, structure,
responsibilities and internal administrative activities.

It provides the tools required to organise employees,
define departments, assign responsibilities, manage workforce
records and coordinate administrative activities.

It must support businesses ranging from a single-owner
stationery shop to larger organisations with multiple
branches, departments and management levels.

The Centre should help authorised users answer questions such as:

1. Who works in this business?
2. Which departments and branches exist?
3. Who is responsible for each department?
4. What roles does each employee hold?
5. What responsibilities have been assigned?
6. Who is currently working or scheduled?
7. Which employees are on approved leave?
8. Which workforce records require attention?
9. What administrative activities are outstanding?
10. Which notices and instructions have been communicated?
11. Are responsibilities and reporting relationships clear?
12. Does the organisation have the workforce capacity
    required for its current operations?

The Centre is not simply an employee database.

It is the organisational and administrative environment
that connects people, authority, responsibilities and
business operations.

---

# 2. Design Principles

## 2.1 People-Centred Administration

Employees must be represented as people with defined
employment or organisational relationships.

The system must not reduce employees to productivity scores.

Employee information must be handled transparently,
respectfully and according to authorised business purposes.

## 2.2 Flexible Organisation

Doku must support different organisational structures.

A small business may have:

- One owner.
- One manager.
- Two employees.

A larger business may have:

- Multiple branches.
- Regional management.
- Department managers.
- Supervisors.
- Employees.
- Administrative teams.

The organisation must be configurable without requiring
a separate Doku edition.

## 2.3 Roles Are Not People

An employee may hold more than one role.

For example, one person may be both:

- Branch Manager.
- Inventory Supervisor.

These remain distinct role assignments with their own
responsibilities and authority.

A person's job title must not automatically grant
system permissions.

System permissions are governed by Doku Authority.

## 2.4 Separation of Organisational Services

The Administration and Workforce Centre provides the
user interface and workforce workflows.

It must integrate with:

- Identity Service.
- Organisation Service.
- Authority Service.
- Operations Centre.
- Notification Centre.
- Finance Centre where authorised.
- Doku Trust and Audit services.

It must not independently create conflicting copies
of identity, organisation or authority records.

## 2.5 Progressive Complexity

Small businesses should not need to configure a complex
human resources system before using Doku.

Basic employee records and role assignments should be
available without requiring advanced HR capabilities.

More sophisticated workforce functions may be enabled
as the organisation grows.

## 2.6 Human Accountability

Managers and authorised administrators remain responsible
for employment decisions.

AI may assist with administrative preparation and analysis.

It must not autonomously:

- Hire employees.
- Terminate employment.
- Discipline employees.
- Change salaries.
- Approve leave outside its authority.
- Change employee permissions.
- Make consequential employment decisions.

---

# 3. Administration and Workforce Centre UI Architecture

The Centre uses the established Doku global interface shell.

It contains eight primary regions:

1. Administration Navigation Panel.
2. Administration Command Bar.
3. Workforce Overview.
4. Organisation Manager.
5. Employee Management.
6. Workforce Operations.
7. Administrative Records and Activity.
8. Doku Administration Assistant.

## 3.1 Overall Layout

 --------------------------------------------------------------
| DOKU GLOBAL NAVIGATION                                       |
|--------------------------------------------------------------|
| Administration & Workforce     Search       Context   User  |
|--------------------------------------------------------------|
| Navigation Panel       | Main Administration Workspace      |
|                        |                                     |
| Overview               | Workforce KPI Cards                 |
| Organisation           |-------------------------------------|
| Employees              | Workforce Attention                 |
| Roles & Responsibilities|------------------------------------|
| Attendance             | Employee / Department Information    |
| Leave & Availability   |                                     |
| Notices                |-------------------------------------|
| Administration         | Activity and Administrative Records  |
| Reports                |                                     |
| Settings               |                                     |
|--------------------------------------------------------------|
| DOKU ADMINISTRATION ASSISTANT                                |
 --------------------------------------------------------------

The workspace must support:

- Docked panels.
- Floating panels.
- Detached panels.
- Resizing.
- Multi-monitor arrangements.
- Saved workspace profiles.
- Session restoration.

---

# 4. Administration Navigation Panel

The navigation panel provides access to workforce
and administrative functions.

Administration & Workforce
|
|-- Overview
|
|-- Organisation Manager
|   |-- Organisation Structure
|   |-- Branches
|   |-- Departments
|   |-- Teams
|   |-- Reporting Relationships
|
|-- Employee Management
|   |-- Employee Directory
|   |-- Employee Profiles
|   |-- Onboarding
|   |-- Employment Records
|   |-- Employee Documents
|
|-- Roles & Responsibilities
|   |-- Role Directory
|   |-- Role Templates
|   |-- Role Assignments
|   |-- Responsibility Register
|
|-- Workforce Operations
|   |-- Attendance
|   |-- Work Schedules
|   |-- Leave Management
|   |-- Availability
|   |-- Workforce Notices
|
|-- Administrative Centre
|   |-- Internal Notices
|   |-- Policies & Procedures
|   |-- Administrative Tasks
|   |-- Business Records
|   |-- Administrative Calendar
|
|-- Workforce Reports
|
|-- Settings

Navigation items depend on enabled capabilities and
the user's permissions.

---

# 5. Administration Command Bar

The Command Bar provides global controls.

## 5.1 Components

- Business and branch context.
- Workspace title.
- Employee and organisation search.
- Date selector.
- Filters.
- Add Employee.
- Create Notice.
- Create Administrative Task.
- Notifications.
- Doku Assistant.
- User profile.

## 5.2 Global Search

Search must support:

- Employee name.
- Employee reference.
- Department.
- Branch.
- Team.
- Role.
- Employment status.
- Administrative record reference.
- Notice title.
- Document reference.

Search results must respect access permissions.

## 5.3 Quick Actions

Authorised users may access:

- Add Employee.
- Create Department.
- Create Team.
- Assign Role.
- Record Attendance.
- Submit Leave Request.
- Review Leave Requests.
- Create Internal Notice.
- Create Administrative Task.

Quick actions must call the appropriate backend services.

---

# 6. Workforce Overview

The Overview is the default landing workspace.

It provides a summary of the organisation's workforce
and outstanding administrative activities.

## 6.1 Workforce KPI Cards

Recommended cards:

| KPI | Description |
|---|---|
| Total Employees | Active employee records |
| Active Departments | Departments currently enabled |
| Active Teams | Operational teams |
| Employees Scheduled | Employees scheduled for the selected period |
| Present Today | Employees recorded as present |
| On Approved Leave | Employees with approved leave |
| Pending Leave Requests | Requests awaiting a decision |
| Unassigned Responsibilities | Responsibilities without an assigned owner |

These indicators must be based on available and authorised
workforce records.

## 6.2 Workforce Attention

This section highlights items requiring administrative
attention.

Examples:

- Employee onboarding incomplete.
- Employment document awaiting review.
- Leave request awaiting approval.
- Employee schedule conflict.
- Department without an assigned manager.
- Role assignment awaiting confirmation.
- Administrative task overdue.
- Important policy acknowledgement outstanding.

Each item should show:

- Issue title.
- Employee or department reference.
- Priority.
- Date detected.
- Responsible person.
- Current status.
- Required action.

Sensitive employee matters must only appear to authorised
users.

## 6.3 Organisation Summary

Displays:

- Organisation name.
- Branch count.
- Department count.
- Team count.
- Active employee count.
- Current organisation structure.

Users may open the Organisation Manager directly
from this panel.

## 6.4 Workforce Activity

Displays relevant recent events:

- Employee added.
- Role assigned.
- Department created.
- Leave approved.
- Attendance recorded.
- Notice published.
- Employee record updated.

Activity visibility must respect privacy and permissions.

---

# 7. Organisation Manager

The Organisation Manager provides tools for defining
and maintaining the business structure.

It connects with the Doku Organisation Service.

## 7.1 Organisation Structure

Doku should support configurable structures such as:

Organisation
|
|-- Head Office
|   |
|   |-- Administration
|   |-- Finance
|   |-- Procurement
|   |
|-- Branch A
|   |
|   |-- Sales
|   |-- Inventory
|   |-- Printing
|   |
|-- Branch B
    |
    |-- Sales
    |-- Inventory

This is an illustrative structure, not a mandatory template.

An organisation may use centralised or decentralised
management.

## 7.2 Organisation Structure View

The interface should provide:

### Tree View
A hierarchical view of the organisation.

### Diagram View
A visual organisation chart.

### List View
A searchable and filterable list of organisational units.

### Details View
Information about the selected organisation unit.

## 7.3 Organisation Unit Types

Supported organisational units:

- Organisation.
- Legal Entity.
- Region.
- Branch.
- Department.
- Team.
- Business Unit.

The structure must support applicable relationships
without assuming every business needs every level.

## 7.4 Create Organisation Unit

The form includes:

- Unit name.
- Unit type.
- Unique reference.
- Parent unit.
- Manager.
- Description.
- Location.
- Status.
- Effective date.

Changes must be validated against organisation rules.

## 7.5 Branch Management

Branch records may include:

- Branch name.
- Branch reference.
- Physical address.
- Contact information.
- Branch manager.
- Departments.
- Operating status.
- Business hours.
- Time zone where relevant.

Branch configuration must integrate with Doku context
and data isolation rules.

## 7.6 Department Management

Department records include:

- Department name.
- Description.
- Department reference.
- Parent organisation unit.
- Department manager.
- Assigned employees.
- Responsibilities.
- Operational status.

Departments may be created, updated or deactivated
by authorised administrators.

Historical records must retain their original
organisational context.

## 7.7 Team Management

Teams provide smaller operational groupings.

Examples:

- Printing Operators.
- Sales Assistants.
- Inventory Controllers.
- Administration Team.

A team may belong to a department or another approved
organisational unit.

Employees may participate in multiple teams where
the organisation configuration allows it.

## 7.8 Reporting Relationships

The system must distinguish between:

- Organisational hierarchy.
- Management reporting relationship.
- Task assignment relationship.
- Approval authority.

These relationships may overlap but are not identical.

An employee's reporting manager does not automatically
gain permission to access every private employee record.

---

# 8. Employee Management

Employee Management provides the central employee directory
and individual workforce profiles.

## 8.1 Employee Directory

The directory displays:

- Employee reference.
- Employee name.
- Profile image where provided.
- Primary role or job title.
- Department.
- Branch.
- Employment status.
- Start date.

Supported filters:

- Branch.
- Department.
- Team.
- Role.
- Employment status.
- Start date.

Sensitive information must not appear in ordinary
directory results.

## 8.2 Add Employee

The Add Employee workflow contains several sections.

### Section A: Personal Information

- Full name.
- Preferred display name.
- Contact information.
- Address where required.
- Emergency contact where authorised and appropriate.

### Section B: Employment Information

- Employee reference.
- Employment type.
- Job title.
- Department.
- Branch.
- Start date.
- Employment status.
- Reporting manager.

### Section C: Role Assignment

- Primary role.
- Additional roles.
- Responsibility assignments.
- Permission profile proposal.

Role assignments and system permissions must be
validated by the appropriate services.

### Section D: Documents

Where enabled:

- Employment agreement.
- Identification documentation.
- Qualifications.
- Certificates.
- Other authorised employment documents.

The system must support secure storage and restricted access.

### Section E: System Access

Optional account creation:

- Doku user account.
- Login identifier.
- Assigned organisation.
- Initial role proposal.
- Account activation state.

Employee records and user accounts are separate concepts.

Creating an employee record must not automatically
grant application access.

## 8.3 Employee Profile

The Employee Profile contains:

1. Overview.
2. Employment.
3. Roles & Responsibilities.
4. Department & Reporting.
5. Attendance.
6. Leave.
7. Documents.
8. Administrative History.

Tabs displayed depend on the user's permissions.

## 8.4 Employee Overview

Displays:

- Employee reference.
- Employee name.
- Job title.
- Department.
- Branch.
- Employment status.
- Reporting manager.
- Assigned responsibilities.
- Start date.
- Relevant administrative notices.

## 8.5 Employment Records

Employment information may include:

- Employment type.
- Contract dates.
- Job title history.
- Department history.
- Branch history.
- Status changes.
- Approved employment changes.

Historical changes must be preserved.

The system should support effective dates so that
historical reports use the correct employment context.

## 8.6 Employee Documents

Documents must support:

- Secure upload.
- Document classification.
- Expiry date where applicable.
- Access restrictions.
- Review status.
- Document history.

The system must not expose sensitive documents
to employees or managers without appropriate permission.

---

# 9. Employee Onboarding

The Onboarding workspace manages the process of bringing
a new employee into the organisation.

## 9.1 Onboarding Workflow

Proposed workflow:

Employee Proposed
    |
    v
Employee Record Created
    |
    v
Employment Information Completed
    |
    v
Required Documents Reviewed
    |
    v
Department and Role Assigned
    |
    v
System Access Prepared
    |
    v
Orientation and Training
    |
    v
Onboarding Completed

The exact stages are configurable.

## 9.2 Onboarding Checklist

Example checklist:

- Employee information recorded.
- Employment details verified.
- Relevant documents received.
- Department assigned.
- Supervisor assigned.
- Responsibilities explained.
- Required access prepared.
- Doku account activated where applicable.
- Workplace orientation completed.
- Required training recorded.

The checklist must support organisation-specific
requirements.

## 9.3 Onboarding Responsibilities

Each checklist item may have:

- Responsible person.
- Due date.
- Status.
- Completion evidence.
- Reviewer where required.

Onboarding tasks may be created in the Operations
Task Centre.

---

# 10. Roles and Responsibilities

This workspace manages organisational roles and
employee responsibility assignments.

It integrates with the Doku Authority Service.

## 10.1 Role Categories

Suggested categories:

- Executive.
- Management.
- Supervisory.
- Administration.
- Finance.
- Sales.
- Inventory.
- Procurement.
- Printing.
- Customer Service.
- Technical.
- General Employee.

The categories are organisational labels, not
automatic permission templates.

## 10.2 Role Directory

Displays:

- Role name.
- Role reference.
- Role category.
- Department.
- Assigned employees.
- Status.

## 10.3 Create Role

The role form includes:

- Role name.
- Description.
- Role category.
- Department.
- Responsibilities.
- Reporting relationship.
- Required skills where configured.
- Suggested permission template.

The system must distinguish between a job role
and an application permission set.

## 10.4 Role Templates

Doku may provide templates such as:

- Business Owner.
- Branch Manager.
- Department Supervisor.
- Sales Assistant.
- Cashier.
- Inventory Controller.
- Printing Operator.
- Administration Assistant.
- Procurement Officer.

Templates are starting configurations.

The business must be able to modify role responsibilities
and approved permission assignments.

## 10.5 Multiple Role Assignments

An employee may hold multiple roles.

Example:

Employee: Staff Member A

Role 1:
Printing Operator

Role 2:
Inventory Assistant

Each role assignment must have:

- Effective date.
- Expiry date where applicable.
- Assigned department.
- Assignment status.
- Authorising person.

## 10.6 Responsibility Register

The Responsibility Register provides a clear list
of duties assigned to people and teams.

Each responsibility contains:

- Responsibility title.
- Description.
- Department.
- Responsible person or team.
- Reporting manager.
- Review frequency where applicable.
- Status.
- Effective date.

Responsibilities must not automatically grant
system permissions.

## 10.7 Permission Management

Actual application permissions are managed by
Doku Authority.

The Administration Centre may display permission
summaries to authorised administrators.

It must not independently override Authority Service.

High-risk permission changes should require approval
and be recorded in the audit system.

---

# 11. Attendance Management

Attendance Management provides a basic record of
employee attendance.

It must be configurable according to business needs
and local requirements.

## 11.1 Attendance Overview

Displays:

- Employees scheduled today.
- Present.
- Absent.
- Late.
- On approved leave.
- Attendance records requiring review.

The dashboard must distinguish recorded attendance
from inferred availability.

## 11.2 Attendance Recording

Supported methods for V1:

- Manager records attendance.
- Authorised employee self-recording.
- Manual attendance correction by authorised users.

Automatic biometric attendance is not required for V1.

## 11.3 Attendance Record

Fields include:

- Employee.
- Date.
- Scheduled start time.
- Recorded arrival time.
- Recorded departure time.
- Attendance status.
- Recording method.
- Recorded by.
- Correction history.
- Notes where appropriate.

## 11.4 Attendance Statuses

Proposed statuses:

- Present.
- Absent.
- Late.
- On Approved Leave.
- Off Duty.
- Public Holiday.
- Unconfirmed.

Status rules must be configurable.

## 11.5 Attendance Corrections

Corrections must:

- Require appropriate permission.
- Record the original value.
- Record the corrected value.
- Identify the person making the correction.
- Capture the reason.
- Retain the correction history.

The system must not silently overwrite attendance records.

## 11.6 Attendance Privacy

Attendance information must only be used for approved
workforce and administrative purposes.

Doku must not introduce covert employee surveillance.

GPS tracking, biometric identification and continuous
location monitoring are not default V1 features.

---

# 12. Work Schedules and Availability

The Work Schedule workspace provides visibility into
employee working arrangements.

## 12.1 Schedule Views

- Daily.
- Weekly.
- Monthly.
- Employee.
- Department.
- Branch.

## 12.2 Schedule Information

A schedule may include:

- Employee.
- Working date.
- Start time.
- End time.
- Break periods.
- Department.
- Branch.
- Shift reference.
- Assigned supervisor.

## 12.3 Schedule Creation

Authorised managers may:

- Create a schedule.
- Assign employees.
- Modify schedules.
- Record changes.
- Publish schedules.
- Notify affected employees.

Employees should be able to view their own schedules.

## 12.4 Availability

Availability may consider:

- Published schedules.
- Approved leave.
- Recorded unavailability.
- Existing assignments.
- Configured working hours.

The system should flag obvious conflicts.

It must not assume that an employee is available
merely because no leave record exists.

## 12.5 Schedule Change History

The system must retain:

- Original schedule.
- Updated schedule.
- Person making the change.
- Change time.
- Reason where required.
- Notification status.

---

# 13. Leave Management

Leave Management provides a structured process for
requesting, reviewing and recording employee leave.

Applicable leave types and entitlements must be
configured according to verified local requirements
and employment arrangements.

Doku must not invent legal entitlements.

## 13.1 Leave Types

Potential configurable types:

- Annual Leave.
- Sick Leave.
- Personal Leave.
- Compassionate Leave.
- Unpaid Leave.
- Study Leave.
- Other Organisation-Defined Leave.

Availability depends on business policy and
applicable legal requirements.

## 13.2 Leave Request

The employee request form includes:

- Leave type.
- Start date.
- End date.
- Requested duration.
- Reason where required.
- Supporting documentation where appropriate.
- Contact information during leave where appropriate.

Sensitive medical information must be restricted.

## 13.3 Leave Approval Workflow

Submitted
   |
   v
Under Review
   |
   +------> Rejected
   |
   v
Approved
   |
   v
Recorded in Employee Calendar
   |
   v
Completed

A request may also be withdrawn according to policy.

## 13.4 Leave Management Dashboard

Displays:

- Pending requests.
- Approved upcoming leave.
- Employees currently on leave.
- Conflicting schedules.
- Leave records requiring review.

## 13.5 Leave Approval

Approval must consider:

- Approver authority.
- Organisational policy.
- Employee schedule.
- Relevant supporting information.
- Conflicting leave arrangements where relevant.

AI may summarise schedule conflicts.

AI cannot approve leave independently unless a
separately authorised and explicitly governed
automation is introduced in a future version.

## 13.6 Leave History

Each employee profile should display authorised
leave history.

Changes and decisions must be auditable.

---

# 14. Administrative Centre

The Administrative Centre manages internal notices,
policies, procedures and general administrative records.

## 14.1 Internal Notices

Notices may communicate:

- Operational changes.
- Business announcements.
- Policy updates.
- Meetings.
- Training.
- Safety information.
- Important deadlines.
- Branch instructions.

## 14.2 Create Notice

The form includes:

- Notice title.
- Notice category.
- Content.
- Issuing department.
- Authorised publisher.
- Publication date.
- Expiry date.
- Target audience.
- Attachments.
- Acknowledgement requirement.

## 14.3 Notice Audience

Notices may target:

- Entire organisation.
- Selected branches.
- Departments.
- Teams.
- Specific employees.
- Users with selected roles.

Access must follow organisation and permission rules.

## 14.4 Notice Lifecycle

Draft
  |
  v
Review
  |
  v
Approved
  |
  v
Published
  |
  v
Acknowledged / Expired / Archived

Publication authority must be configurable.

## 14.5 Acknowledgements

For notices requiring acknowledgement, Doku records:

- Employee.
- Notice reference.
- Acknowledgement status.
- Acknowledgement date.
- Relevant version.

Acknowledgement confirms receipt or review where
the business policy defines it.

It must not be misrepresented as proof of legal agreement.

## 14.6 Policies and Procedures

The Centre should support a controlled document library.

Document categories may include:

- Business policies.
- Standard operating procedures.
- Employee guidelines.
- Safety procedures.
- Administrative forms.
- Training material.

Document management must support:

- Version history.
- Approval status.
- Effective date.
- Review date.
- Document owner.
- Access controls.

---

# 15. Administrative Tasks and Calendar

Administrative activities should integrate with the
Operations Centre Task Centre.

Examples:

- Review employee documents.
- Prepare a staff meeting.
- Renew a business licence.
- Review an internal policy.
- Conduct workplace orientation.
- Complete onboarding.
- Prepare administrative reports.

The Administration Centre should not create
a separate competing task system.

The Operations Centre remains responsible for
central task coordination.

The Administrative Calendar may display:

- Meetings.
- Training sessions.
- Policy review dates.
- Employee onboarding.
- Contract review dates.
- Administrative deadlines.
- Organisational events.

---

# 16. Workforce Reports

The Reports workspace provides administrative summaries.

## 16.1 Standard Reports

- Employee Directory.
- Workforce Summary.
- Employee Status.
- Department Structure.
- Role Assignments.
- Responsibility Register.
- Attendance Summary.
- Leave Summary.
- Work Schedule.
- Onboarding Progress.
- Training Records where enabled.
- Notice Acknowledgements.

## 16.2 Filters

- Branch.
- Department.
- Team.
- Employee.
- Role.
- Employment status.
- Reporting period.

## 16.3 Export

V1 should support:

- On-screen viewing.
- PDF export.
- CSV export where appropriate.
- Printing.

Sensitive employee information must be excluded
from exports unless the user has the necessary authority.

---

# 17. Doku Administration Assistant

The Administration Assistant provides AI support for
routine administrative activities.

It integrates with Doku Intelligence Platform.

## 17.1 Assistant Capabilities

The assistant may:

- Summarise workforce information.
- Explain organisational structure.
- Identify incomplete onboarding.
- Prepare administrative notices.
- Draft internal communications.
- Identify schedule conflicts.
- Summarise pending leave requests.
- Prepare administrative reports.
- Identify missing organisational responsibilities.
- Explain workforce records to authorised users.

## 17.2 Example Interactions

User:
"Show me all employees who have not completed onboarding."

Doku:
The assistant may identify incomplete onboarding records
and show the outstanding checklist items.

User:
"Prepare a notice about our new operating hours."

Doku:
The assistant may draft a notice for management review.

It must not publish the notice without the required
approval.

User:
"Which departments do not have an assigned manager?"

Doku:
The assistant may inspect the organisation structure
and report departments without assigned managers.

User:
"Prepare next week's staff schedule."

Doku:
The assistant may prepare a schedule proposal using
available employee records, published availability
and business operating requirements.

An authorised manager must review and approve
the proposed schedule.

## 17.3 AI Authority Restrictions

The assistant cannot autonomously:

- Hire or terminate employees.
- Change employee salaries.
- Discipline employees.
- Modify employment contracts.
- Approve sensitive employment decisions.
- Change employee permissions.
- Publish restricted notices.
- Alter attendance history.
- Access restricted employee documents.

AI-generated workforce analysis must be explainable
and must not rely on hidden or covert employee monitoring.

---

# 18. Future Human–AI Collaborative Workforce Foundation

The Administration and Workforce Centre must preserve
the architecture needed for Doku's future Human–AI
Collaborative Workforce.

This is not a requirement to implement the full system
in V1.

## 18.1 Distinct Identity Types

Future Doku workforce architecture must distinguish:

- Human Employee.
- AI Agent.
- External Contractor.
- Service Identity.
- Application User.

An AI agent must never be represented as a human employee.

## 18.2 Workforce Responsibilities

The future system may support:

- Human task assignment.
- AI task assignment.
- Shared workflows.
- Human review of AI output.
- AI support for human work.
- Workload coordination.
- Accountability tracking.

## 18.3 AI Workforce Authority

AI identities must have:

- Their own identity.
- Explicit permissions.
- Defined responsibilities.
- Execution boundaries.
- Assigned authority levels.
- Auditable actions.

An AI agent cannot grant itself additional permissions.

## 18.4 Human Oversight

Humans retain authority over:

- Employment decisions.
- Organisational ownership.
- Management appointments.
- Employee discipline.
- Salary decisions.
- Restricted approvals.

The existing Doku DAIS autonomy levels and
Authority Service remain applicable.

---

# 19. Proposed Backend API Specification

The following endpoints are conceptual examples.

All requests require authentication and appropriate
permission enforcement.

## 19.1 Organisation

GET /api/v1/organisation/structure/

GET /api/v1/organisation/units/

POST /api/v1/organisation/units/

GET /api/v1/organisation/units/{unit_id}/

PATCH /api/v1/organisation/units/{unit_id}/

GET /api/v1/organisation/branches/

GET /api/v1/organisation/departments/

GET /api/v1/organisation/teams/

## 19.2 Employees

GET /api/v1/workforce/employees/

POST /api/v1/workforce/employees/

GET /api/v1/workforce/employees/{employee_id}/

PATCH /api/v1/workforce/employees/{employee_id}/

GET /api/v1/workforce/employees/{employee_id}/history/

POST /api/v1/workforce/employees/{employee_id}/documents/

## 19.3 Onboarding

GET /api/v1/workforce/onboarding/

POST /api/v1/workforce/onboarding/

GET /api/v1/workforce/onboarding/{record_id}/

POST /api/v1/workforce/onboarding/{record_id}/complete-step/

## 19.4 Roles and Responsibilities

GET /api/v1/organisation/roles/

POST /api/v1/organisation/roles/

GET /api/v1/organisation/responsibilities/

POST /api/v1/organisation/assignments/

POST /api/v1/organisation/assignments/{assignment_id}/end/

Permission changes must use Authority Service contracts.

## 19.5 Attendance

GET /api/v1/workforce/attendance/

POST /api/v1/workforce/attendance/

PATCH /api/v1/workforce/attendance/{record_id}/correction/

GET /api/v1/workforce/attendance/summary/

## 19.6 Schedules

GET /api/v1/workforce/schedules/

POST /api/v1/workforce/schedules/

PATCH /api/v1/workforce/schedules/{schedule_id}/

POST /api/v1/workforce/schedules/{schedule_id}/publish/

## 19.7 Leave

GET /api/v1/workforce/leave/

POST /api/v1/workforce/leave/

GET /api/v1/workforce/leave/{request_id}/

POST /api/v1/workforce/leave/{request_id}/approve/

POST /api/v1/workforce/leave/{request_id}/reject/

## 19.8 Notices

GET /api/v1/administration/notices/

POST /api/v1/administration/notices/

GET /api/v1/administration/notices/{notice_id}/

POST /api/v1/administration/notices/{notice_id}/publish/

POST /api/v1/administration/notices/{notice_id}/acknowledge/

## 19.9 Reports

GET /api/v1/workforce/reports/

POST /api/v1/workforce/reports/generate/

POST /api/v1/workforce/reports/export/

These endpoints are proposed contracts.

The final API specification must define serializers,
validation, permission rules, audit requirements and
error handling.

---

# 20. KivyMD Component Architecture

Suggested package structure:

doku/
└── components/
    └── administration_workforce/
        ├── __init__.py
        ├── manifest.json
        ├── component.py
        │
        ├── navigation/
        │   ├── administration_navigation.py
        │   └── navigation_items.py
        │
        ├── command_bar/
        │   └── administration_command_bar.py
        │
        ├── overview/
        │   ├── workforce_overview.py
        │   ├── workforce_kpis.py
        │   └── workforce_attention.py
        │
        ├── organisation/
        │   ├── organisation_manager.py
        │   ├── organisation_tree.py
        │   ├── organisation_chart.py
        │   ├── branch_management.py
        │   ├── department_management.py
        │   └── team_management.py
        │
        ├── employees/
        │   ├── employee_directory.py
        │   ├── employee_form.py
        │   ├── employee_profile.py
        │   ├── employment_records.py
        │   └── employee_documents.py
        │
        ├── onboarding/
        │   ├── onboarding_centre.py
        │   ├── onboarding_checklist.py
        │   └── onboarding_details.py
        │
        ├── roles/
        │   ├── role_directory.py
        │   ├── role_form.py
        │   ├── role_assignments.py
        │   └── responsibility_register.py
        │
        ├── attendance/
        │   ├── attendance_centre.py
        │   ├── attendance_form.py
        │   └── attendance_history.py
        │
        ├── schedules/
        │   ├── schedule_centre.py
        │   ├── daily_schedule.py
        │   ├── weekly_schedule.py
        │   └── availability_view.py
        │
        ├── leave/
        │   ├── leave_centre.py
        │   ├── leave_request.py
        │   └── leave_review.py
        │
        ├── administration/
        │   ├── notice_centre.py
        │   ├── notice_form.py
        │   ├── policy_library.py
        │   └── administrative_calendar.py
        │
        ├── reports/
        │   └── workforce_reports.py
        │
        ├── assistant/
        │   └── administration_assistant.py
        │
        ├── settings/
        │   └── workforce_settings.py
        │
        ├── services/
        │   ├── workforce_api.py
        │   ├── organisation_api.py
        │   ├── employee_service.py
        │   ├── attendance_service.py
        │   ├── leave_service.py
        │   └── administration_service.py
        │
        ├── state/
        │   └── workforce_state.py
        │
        └── tests/
            ├── test_employee_records.py
            ├── test_organisation.py
            ├── test_role_assignments.py
            ├── test_attendance.py
            ├── test_leave.py
            └── test_permissions.py

The UI must use approved Doku APIs.

Identity, organisation and authority records remain
owned by their respective platform services.

---

# 21. Offline and Synchronisation Behaviour

The Administration and Workforce Centre must support
the established Doku local-first architecture.

Where appropriate, the system should support:

- Cached employee directory information.
- Cached organisation structure.
- Cached schedules.
- Cached notices.
- Offline access to approved policy documents.

Sensitive documents must follow local security
and encryption policies.

Actions that require backend authority must not be
presented as completed until confirmed.

Pending changes must be identifiable.

Conflicting changes to employee, organisation,
attendance and leave records must be handled through
explicit conflict resolution rules.

The system must preserve historical records.

---

# 22. Security, Privacy and Audit

The Centre handles sensitive employee and organisational
information.

It must follow Doku Security Architecture.

Requirements:

- Authenticated access.
- Least-privilege permissions.
- Business and branch isolation.
- Department-level access controls.
- Restricted employee documents.
- Secure attachment storage.
- Permission-controlled exports.
- Auditable employment record changes.
- Auditable role assignments.
- Auditable attendance corrections.
- Auditable leave decisions.
- Auditable notice publication.
- Retention policies.
- Controlled employee data access.

## 22.1 Employee Privacy

Doku must not provide hidden employee monitoring.

The system must not introduce:

- Covert screen monitoring.
- Hidden keystroke logging.
- Secret location tracking.
- Unauthorised camera monitoring.
- Default facial recognition.
- Unexplained employee productivity scoring.

Any future workforce analytics must use transparent,
lawful and proportionate methods.

## 22.2 Sensitive Information

Sensitive employee information must be accessible
only to authorised users.

Examples include:

- Identification documents.
- Medical supporting documents.
- Private contact details.
- Employment agreements.
- Restricted employment records.

The Administration Centre must not expose these
through ordinary department dashboards.

---

# 23. V1 Implementation Scope

The initial release must provide practical workforce
and administrative functionality without becoming
a complete enterprise HR platform.

## 23.1 Included in V1

1. Workforce Overview.
2. Organisation structure management.
3. Basic branch management.
4. Department management.
5. Team management.
6. Employee directory.
7. Employee profiles.
8. Basic employment records.
9. Employee onboarding checklist.
10. Role and responsibility assignment.
11. Integration with Doku Identity and Authority.
12. Basic attendance recording.
13. Basic work schedules.
14. Leave requests and approval.
15. Internal notices.
16. Basic policy and document library.
17. Administrative tasks through Operations Centre.
18. Basic workforce reports.
19. Audit and access controls.

## 23.2 Limited V1 Capabilities

Where practical and justified:

- Employee self-service.
- Schedule conflict warnings.
- Notice acknowledgements.
- Basic training records.
- Administrative reminders.

## 23.3 Deferred Beyond V1

- Payroll engine.
- Complex compensation management.
- Advanced performance management.
- Recruitment and applicant tracking.
- Advanced learning management.
- Biometric attendance.
- Automated workforce optimisation.
- Advanced workforce analytics.
- Multi-country HR compliance engine.
- Advanced employee self-service portal.
- Full Human–AI Collaborative Workforce.
- Autonomous AI workforce management.

Payroll is deliberately deferred.

Finance must still support authorised employee-related
financial transactions where required, but the V1
Administration Centre does not become a payroll system.

---

# 24. Acceptance Criteria

The Administration and Workforce Centre V1 is acceptable when:

1. Authorised users can access the Centre.
2. The organisation structure can be viewed and managed.
3. Branches, departments and teams can be configured.
4. Employee records can be created and updated.
5. Employee profiles display authorised information.
6. Employees can hold multiple role assignments.
7. Role assignments are distinct from application permissions.
8. Onboarding checklists can be completed.
9. Attendance can be recorded.
10. Attendance corrections preserve history.
11. Basic schedules can be created and published.
12. Employees can submit leave requests.
13. Authorised managers can review leave requests.
14. Internal notices can be created and published.
15. Administrative tasks integrate with Operations Centre.
16. Employee information is permission-controlled.
17. Sensitive documents are protected.
18. Changes are auditable.
19. Offline and cached information is clearly identified.
20. The system integrates with Identity, Organisation and Authority.
21. The implementation passes automated tests.

---

# 25. Proposed UI and Architecture Decisions

The following decisions are proposed for formal review.
They are not considered accepted until explicitly approved.

| ID | Proposed Decision |
|---|---|
| ADM-001 | Administration and Workforce Centre is the central human workforce and administrative workspace. |
| ADM-002 | The Centre uses the established Doku global UI shell. |
| ADM-003 | Organisation structure is configurable. |
| ADM-004 | Employees may hold multiple organisational roles. |
| ADM-005 | Job roles and application permissions remain distinct. |
| ADM-006 | Identity, Organisation and Authority services retain ownership of their respective records. |
| ADM-007 | Employee directory and profile management are included in V1. |
| ADM-008 | Basic onboarding is included in V1. |
| ADM-009 | Basic attendance recording is included in V1. |
| ADM-010 | Basic work scheduling is included in V1. |
| ADM-011 | Leave requests and approvals are included in V1. |
| ADM-012 | Internal notices and policy documents are included in V1. |
| ADM-013 | Administrative tasks use the Operations Centre Task system. |
| ADM-014 | Sensitive employee information requires explicit access permissions. |
| ADM-015 | Employee monitoring must remain transparent and governed. |
| ADM-016 | Payroll is deferred beyond the initial V1 scope. |
| ADM-017 | The architecture preserves a foundation for the future Human–AI Collaborative Workforce. |
| ADM-018 | AI cannot autonomously make consequential employment decisions. |

---

# 26. Final Design Position

The Doku Administration and Workforce Centre is the
organisational and people-management environment of Doku.

It connects the structure of the business with the people
who work within it.

It gives owners and managers tools to organise their
business, clarify responsibilities, manage workforce
activities and maintain important administrative records.

It must remain:

- People-centred.
- Flexible.
- Role-aware.
- Permission-controlled.
- Privacy-conscious.
- Auditable.
- Integrated.
- Scalable.

It also establishes the foundation for the future
Doku Human–AI Collaborative Workforce.

**The defining principle:**

Doku should help a business organise not only its work,
but also the people and responsibilities that make
that work possible.
```

## **Next document in the UI specification sequence**

`DOKU_V1_CREATIVE_STUDIO_UI_SPECIFICATION.md`

This will define the complete creative production environment: document creation, graphic design, photo editing, presentations, vector design, asset management, AI Creation Mode, Manual Creative Mode, Live AI Creation and the AI Action Timeline. It will build on the established Doku Creative Intelligence architecture and unified workspace principles.