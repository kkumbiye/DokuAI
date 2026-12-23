# 4. Doku Autonomous Agents and Human--AI Workforce

## 4.1 Doku Autonomous Intelligence System (DAIS)

DAIS is the proactive intelligence layer that detects business events,
opportunities and problems and initiates suitable workflows.

The orchestration framework coordinates work. DAIS determines when work
should be initiated.

DAIS operates within the business-authorised environment. Doku Prime
remains an ecosystem control and management environment, not a general
reader of private business data.

## 4.2 Event Intelligence Engine

The Event Intelligence Engine receives events from modules such as POS,
Inventory, Finance, Procurement, Workforce, Business Services, Device
Manager and Security.

Agents subscribe to relevant events rather than repeatedly scanning
every database.

Events may be generated locally while offline and synchronised later.

Example: 1. A sale is completed. 2. Inventory records are updated. 3. An
inventory threshold is reached. 4. An event is raised. 5. The Inventory
Agent prepares an alert or recommendation. 6. A task or approval request
is created.

## 4.3 Specialised agents

Potential logical agent roles: - Business Manager Agent. - Finance
Agent. - Inventory Agent. - Sales Agent. - Procurement Agent. - Customer
Agent. - Employee Agent. - Marketing Agent. - Creative Agent. - Device
Agent. - Security Agent. - Administration Agent.

These are logical responsibilities, not necessarily separate AI models.

## 4.4 Autonomy levels

Proposed autonomy levels:

  -----------------------------------------------------------------------
  Level                   Name                    Meaning
  ----------------------- ----------------------- -----------------------
  0                       Observe                 Monitor permitted
                                                  information

  1                       Recommend               Suggest actions

  2                       Prepare                 Prepare tasks, reports
                                                  or transactions

  3                       Delegated Execution     Execute specifically
                                                  authorised action
                                                  categories

  4                       Managed Autonomy        Operate within strict
                                                  policies and limits
  -----------------------------------------------------------------------

Autonomy should be configured **per action category**, not as one global
setting.

For example, an agent may automatically generate an internal report and
notify a manager, prepare a purchase order, but require approval before
sending it to a supplier.

New installations should start conservatively. Businesses can set
limits, quotas, spending controls, suspension and override mechanisms.

## 4.5 Agent Manager and authority

The Agent Manager handles: - Agent registration and identity. -
Responsibilities. - Permissions and branch scope. - Tool access. - Model
assignment. - Activation and suspension. - Resource limits. -
Performance and execution history.

Each agent has a distinct identity and must not inherit all permissions
of the person who created it.

The proposed **Hybrid Agent Authority Model** is: - DokuAI maintains the
agent infrastructure. - The business determines agent responsibilities,
access, autonomy, schedules, spending limits and approvals.

Agents cannot grant themselves permissions or modify their own
authority.

## 4.6 Agent Studio

Agent Studio allows authorised users to create, customise, test and
manage agents.

Guiding concept:

> Create an AI agent as easily as creating an employee's job
> description.

### Three areas

1.  Agent Builder.
2.  Agent Control Centre.
3.  Agent Library.

### Creation modes

-   Conversational: user describes the desired agent; Doku drafts a
    configuration.
-   Structured: guided configuration of identity, responsibilities,
    tools, access, autonomy, triggers, memory and security.

### Agent configuration

Each agent should have: - Unique identity. - Name and description. -
Department and business. - Assigned branches. - Agent owner. - Status:
Draft, Testing, Active or Suspended. - Responsibilities and
restrictions. - Tools and capabilities. - Permissions. - Autonomy per
action category. - Triggers. - Memory settings. - Resource limits. -
Version history.

### Tool Registry

Tools should be narrow and explicit, such as Inventory Reader, Sales
Analytics, Supplier Directory, Stock Alert, Purchase Order Builder,
Notification Service and Reporting Engine.

An agent must not receive unrestricted database access merely because it
needs selected records.

### Triggers

-   Event-based.
-   Time-based.
-   Condition-based.
-   User-initiated.
-   Combinations of the above.

### Agent Sandbox

Testing is mandatory before activation. It should support sample data,
approved read-only data, simulated events, failure scenarios, permission
tests, autonomy-boundary tests and execution logs.

The sandbox must be isolated from production. Tests must not
accidentally issue real purchase orders or modify live stock.

### Deployment lifecycle

Create → Define Purpose → Configure Tools → Configure Access → Set
Autonomy → Set Triggers → Test in Sandbox → Owner Review → Approve →
Activate → Monitor.

### Agent Control Centre

Shows agent status, responsibilities, current activity, completed tasks,
approvals, failures, resource usage, costs and performance indicators.

### Agent Library

Potential templates: - Inventory Monitoring. - Daily Finance. - Customer
Follow-up. - Marketing Assistant. - Printing Operations. - Device
Monitoring. - Employee Task Coordinator. - Business Briefing.

Templates are starting points, not rigid configurations.

## 4.7 Human--AI Collaborative Workforce

The proposed Doku Human--AI Workforce System brings human employees and
AI agents into one organised workforce environment while preserving
their distinct identities and authority.

### Workforce categories

**Human workforce:** owners, directors, managers, supervisors, employees
and contractors where applicable.

**AI workforce:** registered agents with defined responsibilities,
permissions and limits.

### Workforce Manager

The proposed Doku Workforce Manager connects: - Organisation Manager. -
Agent Studio. - Task Centre. - Business Administration. - Human--AI
Workforce. - Trust Ledger.

### Unified task assignment

Tasks may be assigned to: - One human. - One AI agent. - Multiple
humans. - Multiple agents. - A human-and-agent combination.

### Work Allocation Engine

May recommend assignments based on capability, permissions,
availability, workload, branch/location, urgency, dependencies and cost.

It must not assign work to a participant lacking the necessary
permissions or capability.

### Delegation patterns

1.  Human → Human.
2.  Human → AI.
3.  AI → Human, as a request or recommendation subject to authority.
4.  Human + AI → Shared Work.

### Task lifecycle

Proposed → Assigned → Accepted → In Progress → Blocked/Awaiting
Information → Submitted for Review → Awaiting Approval → Completed.

Failed and cancelled states are also required. Handover must preserve
the original assignment, reason, new assignment and history.

### Accountability

-   Humans and agents have distinct identities.
-   Every action is attributed to its actual performer.
-   Agent preparation and human approval are separately recorded.
-   Approval authority follows business policy.
-   Significant actions are recorded in the Trust Ledger.
-   No agent may grant itself additional permissions.

### Workforce communication

A proposed Workforce Communication Centre supports human-to-human,
human-to-agent and agent-to-human work communication, task discussions,
project discussions, notifications and handovers.

It must not provide agents unrestricted access to private employee
communications.

### Performance management

Human performance and AI performance should be measured using
appropriate, distinct indicators. Collaborative workflows can be
measured for quality, reliability, time saved and outcomes.

Avoid simplistic productivity scores and covert employee surveillance.

### Human authority restrictions

For the initial design, agents must not independently: - Hire or
terminate employees. - Make disciplinary decisions. - Change employee
salaries. - Approve their own financial transactions. - Change their own
permissions. - Change business ownership or organisational authority. -
Make consequential employment decisions.

Agents may prepare drafts and recommendations for authorised human
review.

## 4.8 Proactive Business Briefing

Doku may provide role-specific daily briefings using verified records: -
Sales and revenue. - Expenses and debts. - Inventory status. - Pending
orders. - Task completion. - Alerts and opportunities. - Recommended
next actions.

A briefing must distinguish verified facts from estimates and
recommendations. Managers see only information within their authorised
scope.
