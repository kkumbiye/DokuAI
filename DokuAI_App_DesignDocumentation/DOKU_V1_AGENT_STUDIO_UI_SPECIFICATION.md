Absolutely. We'll move on to the next outstanding major workspace: **Doku Agent Studio**.

This specification will define how business owners and authorised administrators create, configure, test, approve, deploy and supervise AI agents within Doku. It will build on the established DIP, DAIS, Doku Platform Core, Authority Service and Human–AI Collaborative Workforce architecture.

**Filename:** `DOKU_V1_AGENT_STUDIO_UI_SPECIFICATION.md`

# **DOKU V1 AGENT STUDIO UI SPECIFICATION**

```
# Doku V1 Agent Studio UI Specification

**Product:** Doku
**Company:** DokuAI
**Document:** Agent Studio UI Specification
**Version:** 1.0
**Status:** Proposed UI Specification
**Platform:** Doku V1 Desktop
**Primary UI Framework:** KivyMD
**Backend:** Django + Django REST Framework
**AI Architecture:** DokuAI Intelligence Platform (DIP)
**Autonomous Intelligence Architecture:** Doku Autonomous Intelligence System (DAIS)

---

# 1. Purpose

Doku Agent Studio is the environment where
authorised users create, configure, test,
approve, deploy and manage intelligent agents
within the Doku ecosystem.

It provides a controlled environment for
introducing AI agents into business operations.

Rather than requiring business owners to
understand complex AI engineering, Agent Studio
should allow them to create useful agents through
conversational instructions and guided
configuration.

For advanced users, it should also provide
structured configuration, workflow design,
testing tools and detailed operational controls.

Agent Studio must make AI agents accessible
without compromising business security,
financial integrity, accountability or human
authority.

## 1.1 Primary Objectives

1. Create business-specific AI agents.
2. Configure existing agent templates.
3. Assign responsibilities to agents.
4. Define agent capabilities and permissions.
5. Configure human approval requirements.
6. Test agents before deployment.
7. Deploy approved agents.
8. Monitor agent activities.
9. Review agent decisions and actions.
10. Suspend, update or deactivate agents.
11. Manage agent versions.
12. Evaluate agent performance.
13. Maintain accountability and audit records.

## 1.2 Core Design Principle

**An AI agent may be capable of performing a
task, but capability does not automatically
grant authority to perform that task.**

Doku must separate:

- What an agent can technically do.
- What an agent is permitted to do.
- What an agent is authorised to do.
- What requires human approval.
- What an agent must never do.

## 1.3 Agent Studio and Doku Intelligence

Agent Studio is the management and creation
environment.

Doku Intelligence Platform (DIP) supplies
the intelligence infrastructure.

Doku Autonomous Intelligence System (DAIS)
coordinates authorised agent execution.

The relationship is:

Agent Studio
    |
    | Create and configure agents
    v
Agent Registry
    |
    | Register approved agent definitions
    v
DIP
    |
    | Model routing and intelligence
    v
DAIS
    |
    | Coordinate authorised execution
    v
Doku Business Services
    |
    | Perform approved business operations
    v
Business Results

Agent Studio must not bypass these services.

## 1.4 Intended Users

- Business Owner.
- Organisation Administrator.
- AI Administrator.
- Department Manager.
- Agent Developer.
- Agent Supervisor.
- IT Administrator.
- Authorised AI Operator.

The interface must adapt to user roles,
responsibilities and permissions.

---

# 2. Agent Studio Design Principles

## 2.1 Human Authority

Human authority remains central.

Agents cannot grant themselves additional
permissions or increase their own autonomy.

Changes to agent authority must follow
the organisation's approval configuration.

## 2.2 Least Privilege

Every agent receives only the capabilities
required for its assigned responsibilities.

## 2.3 Transparent Operations

Users must be able to understand:

- What an agent is doing.
- Why it is doing it.
- What information it is using.
- Which services it is accessing.
- Which permissions it holds.
- What actions it has completed.
- What actions require approval.

## 2.4 Controlled Autonomy

Agent autonomy must be configurable.

The business owner determines which
activities may be performed automatically
and which require human intervention.

## 2.5 Reversible Management

Agents must be suspendable or deactivatable.

Agent configuration changes must be versioned.

Deployment and rollback must be controlled.

Completed financial or business transactions
must not be reversed merely by rolling back
an agent version.

## 2.6 Progressive Complexity

Agent Studio should support:

- Guided Mode.
- Advanced Mode.

Guided Mode serves ordinary business owners
and managers.

Advanced Mode serves developers and
administrators who need detailed control.

Both modes use the same underlying security
and authority architecture.

---

# 3. Agent Studio Global UI Architecture

Agent Studio follows the established Doku
global application shell.

Its main regions are:

1. Agent Studio Navigation.
2. Agent Command Bar.
3. Agent Workspace.
4. Agent Configuration Panel.
5. Doku Intelligence Assistant.
6. Agent Activity and Notification Panel.

## 3.1 Default Layout

----------------------------------------------------------------
| DOKU GLOBAL NAVIGATION                                        |
|--------------------------------------------------------------|
| Agent Studio | Search | Organisation | Notifications         |
|--------------------------------------------------------------|
| Agent Studio | Main Workspace                | Configuration |
| Navigation   |                                | Panel         |
|              |                                |               |
| Overview     | Agent Dashboard                 | Agent Details |
| My Agents    |                                | Capabilities  |
| Agent Library|                                | Permissions   |
| Create Agent | Agent Activity                 | Autonomy      |
| Workflows    |                                | Approval      |
| Testing      | Agent Performance              | Configuration|
| Approvals    |                                |               |
| Monitoring   |                                |               |
| Settings     |                                |               |
|--------------------------------------------------------------|
| AGENT STATUS / EXECUTION / APPROVALS / SYSTEM HEALTH          |
----------------------------------------------------------------

The Configuration Panel may be hidden,
resized or detached where supported.

Agent Studio must integrate with Doku
Workspace Manager.

## 3.2 Workspace Layouts

Supported layouts:

- Overview Layout.
- Agent Builder Layout.
- Workflow Design Layout.
- Testing Layout.
- Monitoring Layout.
- Agent Administration Layout.

Users may save workspace profiles.

The same agent configuration may be opened
in a dedicated workspace without changing
its permissions or execution authority.

---

# 4. Agent Studio Navigation

Agent Studio navigation should provide
the following sections.

Agent Studio
|
|-- Overview
|
|-- My Agents
|   |-- Active Agents
|   |-- Draft Agents
|   |-- Suspended Agents
|   |-- Archived Agents
|
|-- Agent Library
|   |-- Doku Agents
|   |-- Business Agents
|   |-- Organisation Templates
|   |-- Custom Agents
|
|-- Create Agent
|
|-- Agent Builder
|
|-- Workflow Designer
|
|-- Testing Centre
|
|-- Approvals
|
|-- Agent Monitoring
|
|-- Agent Performance
|
|-- Agent Versions
|
|-- Agent Settings

Navigation visibility must be permission-based.

A user who can operate an agent must not
automatically receive permission to modify
its configuration.

---

# 5. Agent Studio Overview

The Overview workspace provides a summary
of the organisation's AI workforce.

## 5.1 Overview Layout

----------------------------------------------------------------
| AGENT STUDIO OVERVIEW                                         |
|--------------------------------------------------------------|
| Total Agents | Active | Awaiting Approval | Suspended          |
|--------------------------------------------------------------|
| Agent Activity                                                 |
|--------------------------------------------------------------|
| Agent Workforce                                                |
|--------------------------------------------------------------|
| Pending Human Approvals                                       |
|--------------------------------------------------------------|
| Agent Performance                                             |
|--------------------------------------------------------------|
| Execution Failures and Warnings                               |
|--------------------------------------------------------------|
| Doku Intelligence Briefing                                    |
----------------------------------------------------------------

## 5.2 Overview KPI Cards

### Total Agents

Number of registered agents visible to
the current user.

### Active Agents

Number of agents currently enabled
for authorised execution.

### Draft Agents

Agents being created or modified but
not approved for deployment.

### Awaiting Approval

Agents or agent changes awaiting
authorisation.

### Suspended Agents

Agents temporarily prevented from
starting new executions.

### Failed Executions

Number of executions that failed within
the selected reporting period.

## 5.3 Agent Workforce Summary

Display agents by department or function.

Examples:

- Business Management.
- Finance.
- Sales.
- Inventory.
- Procurement.
- Customer Service.
- Marketing.
- Creative Production.
- Administration.
- Operations.

Agent categories must reflect registered
agent responsibilities rather than assuming
every business uses every agent.

## 5.4 Agent Attention

Highlight:

- Agents requiring configuration review.
- Failed executions.
- Repeated workflow failures.
- Agents awaiting approval.
- Agents approaching configured resource limits.
- Agents with expired credentials or integrations.
- Agents suspended by administrators.
- Agents requiring version updates.

## 5.5 Agent Overview Filters

- Department.
- Agent type.
- Status.
- Responsible supervisor.
- Deployment environment.
- Date range.

---

# 6. My Agents

My Agents provides access to agents
available within the user's authority.

## 6.1 Agent Directory

----------------------------------------------------------------
| MY AGENTS                                  + CREATE AGENT      |
|--------------------------------------------------------------|
| Search | Department | Status | Agent Type                     |
|--------------------------------------------------------------|
| Agent Name       | Department | Status | Autonomy | Supervisor |
|--------------------------------------------------------------|
| Finance Assistant| Finance    | Active | Level 1  | Manager    |
| Stock Assistant  | Inventory  | Active | Level 2  | Manager    |
| Customer Agent   | Service    | Draft  | Level 0  | Owner      |
----------------------------------------------------------------

The entries above are illustrative.

## 6.2 Agent Card

Each agent card should display:

- Agent name.
- Agent description.
- Agent identity.
- Department.
- Current status.
- Autonomy level.
- Responsible supervisor.
- Last activity.
- Current version.
- Approval status.

## 6.3 Agent Statuses

### Draft

Agent configuration is being developed.

### Testing

Agent is undergoing controlled testing.

### Awaiting Approval

Agent is awaiting required authorisation.

### Active

Agent is authorised to execute permitted tasks.

### Paused

Agent is temporarily prevented from
starting new work.

### Suspended

Agent is disabled pending investigation
or administrative action.

### Failed

Agent has entered a failure state requiring
investigation or recovery.

### Archived

Agent is no longer available for ordinary use,
but its records are retained according to policy.

A failed execution does not necessarily mean
the agent itself is permanently failed.

## 6.4 Agent Detail Workspace

Selecting an agent opens its dedicated
management workspace.

Tabs:

1. Overview.
2. Responsibilities.
3. Capabilities.
4. Permissions.
5. Autonomy.
6. Workflows.
7. Approvals.
8. Activity.
9. Performance.
10. Versions.
11. Settings.

---

# 7. Agent Library

Agent Library provides reusable agent
templates.

It should reduce the complexity of creating
business agents from scratch.

## 7.1 Agent Categories

### Business Management Agents

- Business Manager Agent.
- Business Planning Agent.
- Business Performance Agent.
- Business Growth Advisor Agent.

### Finance Agents

- Finance Assistant.
- Accounts Receivable Agent.
- Accounts Payable Assistant.
- Cash Flow Analysis Agent.

### Inventory Agents

- Inventory Monitoring Agent.
- Reorder Recommendation Agent.
- Stocktake Assistant.

### Procurement Agents

- Procurement Planning Agent.
- Supplier Analysis Agent.
- Purchase Order Assistant.

### Customer Service Agents

- Customer Support Agent.
- Customer Enquiry Assistant.
- Customer Relationship Assistant.

### Marketing Agents

- Marketing Planning Agent.
- Campaign Assistant.
- Content Production Agent.

### Creative Agents

- Document Production Agent.
- Graphic Design Assistant.
- Creative Review Agent.

### Operations Agents

- Operations Coordinator.
- Task Coordination Agent.
- Production Monitoring Agent.

These categories are templates for future
or optional capabilities. They do not imply
that all agents are included in the initial
V1 release.

## 7.2 Template Details

Each template should provide:

- Name.
- Purpose.
- Description.
- Intended department.
- Required services.
- Required capabilities.
- Suggested permissions.
- Suggested autonomy.
- Approval requirements.
- Dependencies.
- Known limitations.

## 7.3 Create from Template

The user selects a template and chooses:

- Create a new agent.
- Customise the template.
- Preview configuration.
- Review permissions.
- Run a test.
- Save as draft.

Templates must never silently activate
an agent.

## 7.4 Template Versioning

Template updates should not silently change
the configuration of deployed agents.

The user must be able to inspect differences
and decide whether to adopt an update.

---

# 8. Create Agent

Create Agent is the entry point for building
a new business-specific agent.

## 8.1 Creation Methods

Two creation methods are supported.

### Guided Creation

The user describes what they want.

Example:

"I want an agent that monitors stock levels,
identifies products that need reordering,
and prepares purchase recommendations."

Doku Intelligence converts the description
into a proposed agent configuration.

The user reviews the configuration before
saving it.

### Advanced Creation

The user manually configures:

- Identity.
- Purpose.
- Responsibilities.
- Capabilities.
- Permissions.
- Autonomy.
- Workflows.
- Approval rules.
- Operational limits.

## 8.2 Agent Creation Wizard

Step 1: Identity

- Agent name.
- Description.
- Department.
- Business entity.
- Branch scope.
- Agent icon.
- Responsible supervisor.

Step 2: Responsibilities

- Primary responsibility.
- Secondary responsibilities.
- Tasks the agent may perform.
- Tasks the agent must not perform.

Step 3: Capabilities

Select the required capabilities.

Step 4: Permissions

Review requested service access.

Step 5: Autonomy

Configure permitted autonomy.

Step 6: Approval Requirements

Configure human review requirements.

Step 7: Testing

Run controlled tests.

Step 8: Review

Review the complete agent configuration.

Step 9: Save

Save the agent as a draft.

Deployment requires a separate approval
and activation process.

## 8.3 Creation Summary

Before saving, show:

- Agent identity.
- Responsibilities.
- Requested capabilities.
- Requested permissions.
- Autonomy level.
- Approval requirements.
- Dependencies.
- Potential risks.

The summary must clearly identify
recommended settings versus required settings.

---

# 9. Agent Builder

Agent Builder is the main configuration
workspace.

It should support guided and advanced
configuration without overwhelming ordinary
business users.

## 9.1 Agent Builder Layout

----------------------------------------------------------------
| AGENT BUILDER                               SAVE DRAFT         |
|--------------------------------------------------------------|
| Agent Identity                                                |
|--------------------------------------------------------------|
| Responsibilities            | Configuration Panel            |
|--------------------------------------------------------------|
| Capabilities                | Selected Capabilities          |
|--------------------------------------------------------------|
| Permissions                 | Access and Scope               |
|--------------------------------------------------------------|
| Autonomy                    | Authority Settings              |
|--------------------------------------------------------------|
| Approval Rules              | Human Review Rules             |
|--------------------------------------------------------------|
| Workflow                    | Execution Sequence             |
|--------------------------------------------------------------|
| Validation and Warnings                                       |
----------------------------------------------------------------

## 9.2 Agent Identity

Every agent must have a distinct identity.

Identity fields:

- Unique agent ID.
- Agent name.
- Description.
- Agent category.
- Organisation.
- Department.
- Branch scope.
- Owner.
- Supervisor.
- Version.
- Status.

Agent identities must be separate from
human user identities.

Agents must not impersonate employees.

## 9.3 Responsibilities

Responsibilities describe the agent's
intended work.

Each responsibility should include:

- Name.
- Description.
- Business purpose.
- Relevant services.
- Expected outputs.
- Restrictions.
- Success criteria.

Example:

Responsibility:
Monitor inventory.

Expected behaviour:
Identify products approaching configured
reorder levels and prepare recommendations.

Restriction:
The agent cannot approve or issue purchase
orders unless separately authorised.

## 9.4 Capability Configuration

Capabilities represent the functions
an agent may request through authorised
Doku services.

Examples:

- Read inventory information.
- Analyse sales history.
- Prepare reports.
- Create draft tasks.
- Draft customer communications.
- Prepare purchase recommendations.
- Read approved financial summaries.
- Create draft financial documents.

Capabilities must be explicit and service-based.

An agent should not receive unrestricted
database access.

## 9.5 Capability Risk Categories

The interface should distinguish:

### Read

Retrieve authorised information.

### Analyse

Evaluate information and produce insights.

### Prepare

Create drafts and recommendations.

### Request

Submit requests for human approval.

### Execute

Perform an authorised business operation.

### Administrative

Manage agent configuration or operational
settings, subject to higher authority.

The ability to analyse a transaction must
not imply permission to execute it.

---

# 10. Permissions and Authority

This section is one of the most important
parts of Agent Studio.

## 10.1 Permission Configuration

Permissions should be displayed in a
structured matrix.

Example:

| Capability | Permission |
|---|---|
| Read inventory | Allowed |
| Read sales summaries | Allowed |
| Prepare reorder recommendations | Allowed |
| Create draft purchase orders | Allowed |
| Approve purchase orders | Not allowed |
| Issue purchase orders | Approval required |
| Modify supplier bank details | Not allowed |

The example is illustrative.

## 10.2 Scope Configuration

Permissions may be restricted by:

- Organisation.
- Legal entity.
- Branch.
- Department.
- Financial account.
- Data category.
- Transaction type.
- Amount.
- Time or operational conditions.

An agent authorised for one branch must
not automatically receive access to every
branch.

## 10.3 Authority Limits

Where supported, configure:

- Maximum transaction amount.
- Maximum daily activity.
- Maximum number of actions.
- Approved transaction categories.
- Allowed operating hours.
- Required supervisor.

These are policy limits, not suggestions.

## 10.4 Authority Validation

Every consequential action must be validated
by the authoritative Doku services.

The agent's local configuration is not
sufficient authority to execute an action.

The Authority Service must evaluate the
request against current policies.

## 10.5 Prohibited Agent Actions

Agents must not independently:

- Grant themselves permissions.
- Change their own authority limits.
- Approve their own financial transactions.
- Change business ownership.
- Hire or dismiss employees.
- Change employee salaries.
- Disable audit records.
- Override security controls.
- Access data outside their authorised scope.
- Bypass mandatory human approvals.

---

# 11. Autonomy Configuration

Doku uses a controlled autonomy model.

The user interface must clearly explain
what each level permits.

## 11.1 Autonomy Levels

### Level 0 — Advisory

The agent can:

- Analyse information.
- Answer questions.
- Explain business conditions.
- Provide recommendations.

It cannot independently execute business
operations.

### Level 1 — Assisted Preparation

The agent can:

- Prepare drafts.
- Create proposed tasks.
- Prepare reports.
- Prepare transactions for review.
- Suggest workflow actions.

Human approval is required before
consequential execution.

### Level 2 — Controlled Execution

The agent may execute explicitly authorised,
low-risk actions within configured boundaries.

Examples may include:

- Updating approved non-financial workflow
  statuses.
- Creating permitted internal tasks.
- Sending approved internal notifications.

Higher-risk operations require approval.

### Level 3 — Conditional Autonomy

The agent may perform a wider range of
pre-authorised operations within strict
business rules.

This requires explicit organisational
authorisation, limits, monitoring and
appropriate safeguards.

### Level 4 — Advanced Delegated Autonomy

The agent may coordinate complex workflows
within a formally approved authority boundary.

This level is intended for mature deployments.

It requires stronger testing, supervision,
auditability, recovery and emergency controls.

Level 4 must never mean unrestricted authority.

## 11.2 Autonomy Configuration Interface

----------------------------------------------------------------
| AGENT AUTONOMY                                                |
|--------------------------------------------------------------|
| Selected Level: Level 1 - Assisted Preparation                |
|--------------------------------------------------------------|
| Advisory                 [Enabled]                            |
| Prepare Drafts           [Enabled]                            |
| Create Internal Tasks    [Enabled]                            |
| Execute Low-Risk Actions [Disabled]                           |
| Financial Transactions   [Approval Required]                  |
| External Communications  [Approval Required]                  |
|--------------------------------------------------------------|
| Applicable Limits                                             |
|--------------------------------------------------------------|
| Supervisor                                                     |
| Approval Requirements                                         |
|--------------------------------------------------------------|
| Save Autonomy Configuration                                   |
----------------------------------------------------------------

The displayed permissions must reflect
actual policy configuration.

Changing autonomy must trigger the
appropriate approval process.

## 11.3 Emergency Stop

Authorised users must be able to stop
an agent from starting new executions.

Emergency controls:

- Pause agent.
- Suspend agent.
- Cancel queued tasks where safe.
- Stop active execution where supported.
- Revoke affected credentials.
- Prevent new service requests.

An emergency stop must not silently
reverse already completed transactions.

---

# 12. Workflow Designer

Workflow Designer allows users to define
how agents perform multi-step tasks.

## 12.1 Workflow Design Principles

Workflows should be:

- Understandable.
- Versioned.
- Validated.
- Permission-aware.
- Recoverable.
- Auditable.

A workflow should explicitly identify
decision points and approval boundaries.

## 12.2 Workflow Canvas

The workflow designer should support
a visual node-based interface.

Example:

[Start]
   |
   v
[Read Stock Levels]
   |
   v
[Analyse Reorder Requirements]
   |
   v
[Prepare Recommendation]
   |
   v
[Human Review]
   |
   v
[Approved?]
   |
   +---- No ----> [Close Request]
   |
  Yes
   |
   v
[Create Purchase Order Draft]
   |
   v
[Complete]

This example prepares a purchase order draft.
It does not authorise automatic purchasing.

## 12.3 Workflow Node Types

### Trigger Nodes

- Manual trigger.
- Scheduled trigger.
- Business event.
- Approved notification.
- Workflow dependency.

### Data Nodes

- Retrieve data.
- Filter records.
- Compare values.
- Aggregate results.

### Intelligence Nodes

- Analyse.
- Classify.
- Summarise.
- Generate recommendation.
- Validate output.

### Action Nodes

- Create task.
- Prepare document.
- Create draft record.
- Request approval.
- Execute authorised operation.

### Control Nodes

- Condition.
- Branch.
- Loop with limits.
- Wait.
- Retry.
- Timeout.
- Escalate.

### Human Nodes

- Human review.
- Human approval.
- Request additional information.
- Manual completion.

## 12.4 Workflow Validation

Before saving a workflow, Doku should check:

- Missing connections.
- Unreachable nodes.
- Invalid transitions.
- Missing permissions.
- Missing approval stages.
- Unbounded loops.
- Unsupported actions.
- Missing failure handling.
- Missing timeout handling.
- Invalid service dependencies.

## 12.5 Workflow Versioning

Workflow modifications must create
new versions.

Active executions must retain the workflow
version under which they started, unless
a controlled migration is explicitly performed.

---

# 13. Testing Centre

Testing Centre provides a controlled
environment for evaluating agents before
deployment.

## 13.1 Testing Objectives

Users should be able to verify:

- Agent instructions.
- Capability configuration.
- Permission boundaries.
- Workflow behaviour.
- Output quality.
- Error handling.
- Approval requirements.
- Execution limits.

## 13.2 Testing Modes

### Instruction Test

Check whether the agent correctly
understands its assigned responsibilities.

### Capability Test

Verify that requested capabilities
are available.

### Permission Test

Check whether the agent is correctly
restricted from unauthorised actions.

### Workflow Test

Run a workflow using controlled test data.

### Failure Test

Evaluate behaviour when services,
data or dependencies are unavailable.

### Scenario Test

Evaluate agent behaviour under
defined business scenarios.

## 13.3 Test Environment

Testing must be separated from live
business execution.

Test records must not accidentally
create live financial transactions,
send real customer communications
or modify production inventory.

## 13.4 Test Results

Display:

- Test name.
- Test date.
- Agent version.
- Test environment.
- Expected result.
- Actual result.
- Pass/fail status.
- Warnings.
- Evidence.
- Tester.

## 13.5 Testing Approval

Deployment requirements may include
successful mandatory tests.

The organisation should be able to
configure additional review requirements.

---

# 14. Approval Centre

Approval Centre manages requests that
require human authorisation.

## 14.1 Approval Categories

- Agent creation.
- Agent deployment.
- Agent permission changes.
- Autonomy changes.
- Workflow activation.
- High-risk execution.
- Financial operations.
- External communications.
- Administrative actions.

## 14.2 Approval Queue

----------------------------------------------------------------
| AGENT APPROVAL CENTRE                                         |
|--------------------------------------------------------------|
| Pending | High Priority | Assigned to Me | Completed          |
|--------------------------------------------------------------|
| Request       | Agent       | Requested By | Status            |
|--------------------------------------------------------------|
| Deploy Agent  | Stock Agent | Administrator| Pending           |
| Permission    | Finance AI  | AI Manager   | Pending           |
| Workflow      | Customer AI | Manager      | Pending           |
----------------------------------------------------------------

## 14.3 Approval Detail

The approval detail screen must show:

- Requesting agent.
- Requesting user or service.
- Requested action.
- Business reason.
- Relevant source records.
- Requested permissions.
- Expected impact.
- Risks and warnings.
- Approval history.

## 14.4 Approval Actions

Depending on authority:

- Approve.
- Reject.
- Request Changes.
- Request More Information.
- Escalate.

The interface must not allow an agent
to approve its own request.

## 14.5 Approval Expiry

Approval requests should support
configurable expiry.

Expired requests must not execute
automatically.

---

# 15. Agent Monitoring

Agent Monitoring provides visibility
into live agent operations.

## 15.1 Monitoring Overview

Displays:

- Active agents.
- Running executions.
- Queued executions.
- Waiting approvals.
- Failed executions.
- Suspended agents.
- Service dependency status.

## 15.2 Execution Timeline

Every execution should have a unique
execution reference.

Execution lifecycle:

Received
   |
   v
Interpreting
   |
   v
Planning
   |
   v
Authorising
   |
   v
Queued
   |
   v
Executing
   |
   v
Validating
   |
   +----> Awaiting Approval
   |              |
   |              v
   |          Authorised
   |              |
   +--------------+
   |
   v
Completed

Alternative outcomes:

- Failed.
- Cancelled.
- Suspended.
- Timed Out.
- Awaiting External Dependency.

## 15.3 Execution Details

Display:

- Execution ID.
- Agent ID.
- Agent version.
- Workflow version.
- Trigger.
- Start time.
- Completion time.
- Execution status.
- Services accessed.
- Permission checks.
- Approval records.
- Result.
- Errors.
- Resource usage where available.

## 15.4 Live Activity

Where supported, display execution progress.

Users should be able to distinguish:

- Work completed.
- Work currently running.
- Work waiting for approval.
- Work waiting for an external service.
- Work that has failed.

Doku must not display simulated progress
as actual execution.

## 15.5 Execution Controls

Authorised users may:

- View.
- Pause where supported.
- Resume where safe.
- Cancel where supported.
- Retry under controlled conditions.
- Escalate.
- Investigate.

Retry operations must be idempotent
where the underlying action supports it.

---

# 16. Agent Performance

Agent Performance provides measurable
information about agent effectiveness.

## 16.1 Performance Indicators

- Successful executions.
- Failed executions.
- Completion time.
- Approval waiting time.
- Retry frequency.
- Workflow completion rate.
- Human intervention frequency.
- Resource consumption.
- Task completion quality.

## 16.2 Quality Assessment

Performance must not be measured solely
by the number of tasks completed.

Evaluation should consider:

- Correctness.
- Policy compliance.
- Quality of output.
- Reliability.
- Human review results.
- Error frequency.
- Business usefulness.

## 16.3 Performance Reporting

Reports should support:

- Individual agent.
- Department.
- Agent category.
- Organisation.
- Reporting period.

Performance data must identify
the underlying measurement method.

## 16.4 Human Oversight

An agent's performance score must not
automatically determine employee performance.

Human and AI workforce performance
must remain distinct.

---

# 17. Agent Versions

Agent configuration must be version-controlled.

## 17.1 Version History

Display:

- Version number.
- Creation date.
- Author.
- Change description.
- Approval status.
- Deployment status.

## 17.2 Version Comparison

Users should be able to compare:

- Responsibilities.
- Capabilities.
- Permissions.
- Autonomy.
- Workflow definitions.
- Approval requirements.
- Configuration settings.

## 17.3 Deployment

Deployment should follow:

Draft
  |
  v
Validated
  |
  v
Tested
  |
  v
Reviewed
  |
  v
Approved
  |
  v
Deployed

The deployment process must verify
that the current approved configuration
matches the version being deployed.

## 17.4 Rollback

Users with appropriate authority should
be able to restore an earlier agent version.

Rollback must:

- Preserve audit history.
- Preserve completed business transactions.
- Prevent unintended execution of an
  obsolete configuration.
- Revalidate current permissions.
- Require approval where configured.

---

# 18. Doku Agent Intelligence Assistant

The Agent Intelligence Assistant helps
users create, configure and understand agents.

It should be available throughout Agent Studio.

## 18.1 Assistant Functions

- Explain agent configuration.
- Recommend agent templates.
- Help define responsibilities.
- Suggest capabilities.
- Identify excessive permissions.
- Explain autonomy levels.
- Help design workflows.
- Generate test scenarios.
- Explain failed executions.
- Summarise performance.
- Suggest improvements.

## 18.2 Conversational Configuration

Example:

User:
"Create an inventory assistant that monitors
stock and recommends reordering."

Doku:
"I can prepare an inventory agent that reads
stock levels, analyses sales activity and
creates reorder recommendations."

Doku then presents:

- Proposed identity.
- Responsibilities.
- Capabilities.
- Permissions.
- Autonomy.
- Approval requirements.

The user reviews the proposal before saving.

## 18.3 Assistant Restrictions

The assistant must not:

- Grant authority.
- Approve its own proposed configuration.
- Bypass deployment controls.
- Modify live agent permissions without
  authorisation.
- Hide execution failures.
- Invent testing results.
- Present proposed actions as completed actions.

---

# 19. Agent Security and Trust

Agent Studio must integrate with Doku
Platform Core and Doku Security Architecture.

## 19.1 Agent Identity

Every agent must have:

- Unique identity.
- Organisation ownership.
- Registered version.
- Execution identity.
- Assigned supervisor.
- Permission scope.

## 19.2 Credential Management

Agents must use controlled service
credentials or delegated authorisation.

Credentials must:

- Be securely stored.
- Be scoped.
- Be revocable.
- Support rotation.
- Never be exposed in ordinary logs.

## 19.3 Agent Isolation

Agent execution must use the approved
runtime and isolation mechanisms.

An agent must not receive unrestricted
access to the host operating system,
business database or other agents.

## 19.4 Agent-to-Agent Communication

Agent communication must be authenticated
and authorised.

Agents must not automatically inherit
each other's permissions.

Delegated work must retain traceability
to the originating agent and workflow.

## 19.5 Audit Records

Important events include:

- Agent creation.
- Configuration changes.
- Permission changes.
- Autonomy changes.
- Approval decisions.
- Deployment.
- Suspension.
- Execution.
- Failed execution.
- Credential changes.
- Rollback.
- Deactivation.

Audit records must be protected against
unauthorised alteration.

---

# 20. Integration with the Doku Ecosystem

Agent Studio integrates with:

## 20.1 Doku Platform Core

- Identity Service.
- Organisation Service.
- Authority Service.
- Data Service.
- API Gateway.
- Configuration Service.
- Service Discovery.
- Synchronisation Service.
- Trust Service.
- Deployment Service.

## 20.2 Doku Intelligence Platform

- Model Registry.
- Model Router.
- Model Serving.
- Intelligence Gateway.
- Privacy Gateway.
- Evaluation Centre.
- AI Workflow Engine.

## 20.3 DAIS

DAIS provides authorised execution
coordination.

Agent Studio manages agent definitions
and lifecycle.

## 20.4 Business Centres

- Command Centre.
- Operations Centre.
- Finance Centre.
- Inventory Centre.
- POS Terminal.
- Procurement Centre.
- Customer Centre.
- Printing Centre.
- Administration and Workforce Centre.
- Marketing Centre.
- Business Intelligence Centre.
- Creative Studio.

## 20.5 Human–AI Collaborative Workforce

Agent Studio should provide the foundation
for registering AI agents as identifiable
participants in the wider Doku workforce.

Agents may receive assigned tasks only
within their approved capabilities and
authority.

Human supervisors retain accountability
for delegated work.

---

# 21. Notifications

Agent Studio notifications should include:

- Agent deployment approved.
- Agent deployment rejected.
- Agent execution failed.
- Agent suspended.
- Agent permission changed.
- Agent requires approval.
- Agent completed an assigned workflow.
- Agent reached a configured resource limit.
- Agent dependency unavailable.
- Agent update available.
- Agent requires review.

Notifications must respect user permissions
and organisational visibility.

---

# 22. Agent Studio Settings

Settings should include:

## 22.1 Agent Defaults

- Default autonomy for new agents.
- Default supervisor.
- Default testing requirements.
- Default approval requirements.

Defaults must never override mandatory
security policies.

## 22.2 Execution Policies

- Maximum execution duration.
- Retry limits.
- Queue limits.
- Resource limits.
- Failure handling.
- Scheduling policies.

## 22.3 Approval Policies

- Required approval roles.
- Escalation rules.
- Approval expiry.
- Separation-of-duties rules.

## 22.4 Retention

- Execution history retention.
- Agent version retention.
- Audit retention.
- Test result retention.

Retention settings must follow applicable
legal, privacy and organisational policies.

## 22.5 Notifications

- Agent status alerts.
- Execution alerts.
- Approval notifications.
- Performance alerts.
- Administrative alerts.

---

# 23. Permissions Matrix

The following is a proposed baseline.

| Action | Owner | AI Admin | Manager | Operator |
|---|---|---|---|---|
| View authorised agents | Yes | Yes | Scoped | Scoped |
| Create agent draft | Yes | Yes | Configurable | No |
| Edit agent draft | Yes | Yes | Scoped | No |
| Configure permissions | Yes | Yes | Limited | No |
| Change autonomy | Yes | Yes | Approval | No |
| Run tests | Yes | Yes | Yes | Limited |
| Approve deployment | Yes | Configurable | Configurable | No |
| Deploy agent | Yes | Configurable | Approved only | No |
| Suspend agent | Yes | Yes | Scoped | No |
| View execution history | Yes | Yes | Scoped | Limited |
| Change platform policies | Restricted | Restricted | No | No |

This matrix is illustrative.

Actual permissions must be controlled by
the Doku Authority Service.

Being a Business Owner does not automatically
bypass mandatory platform security policies.

---

# 24. KivyMD Component Architecture

Proposed package structure:

doku_desktop/
    features/
        agent_studio/
            __init__.py

            screens/
                agent_overview_screen.py
                agent_directory_screen.py
                agent_library_screen.py
                agent_creation_screen.py
                agent_builder_screen.py
                workflow_designer_screen.py
                testing_centre_screen.py
                approval_centre_screen.py
                agent_monitoring_screen.py
                agent_performance_screen.py
                agent_versions_screen.py
                agent_settings_screen.py

            components/
                agent_card.py
                agent_status_badge.py
                agent_kpi_card.py
                agent_identity_panel.py
                agent_capability_selector.py
                agent_permission_matrix.py
                agent_autonomy_selector.py
                agent_workflow_canvas.py
                workflow_node.py
                workflow_connection.py
                agent_execution_timeline.py
                agent_activity_panel.py
                agent_approval_card.py
                agent_test_result_card.py
                agent_version_comparison.py

            dialogs/
                create_agent_dialog.py
                permission_review_dialog.py
                autonomy_confirmation_dialog.py
                deployment_confirmation_dialog.py
                suspend_agent_dialog.py
                rollback_confirmation_dialog.py

            services/
                agent_api_service.py
                agent_state_service.py
                agent_validation_service.py
                agent_workflow_service.py

            viewmodels/
                agent_overview_viewmodel.py
                agent_builder_viewmodel.py
                agent_monitoring_viewmodel.py

            models/
                agent.py
                agent_capability.py
                agent_permission.py
                agent_workflow.py
                agent_execution.py
                agent_approval.py

            widgets/
                agent_assistant_widget.py
                agent_activity_widget.py
                agent_performance_widget.py

The desktop UI must communicate with
the Django backend through authorised APIs.

The desktop client must not directly modify
agent records in the database.

---

# 25. Proposed Backend API Endpoints

Base path:

/api/v1/agents/

## 25.1 Agent Management

GET    /agents/
POST   /agents/
GET    /agents/{id}/
PATCH  /agents/{id}/
POST   /agents/{id}/validate/
POST   /agents/{id}/suspend/
POST   /agents/{id}/resume/
POST   /agents/{id}/archive/

## 25.2 Agent Templates

GET    /templates/
GET    /templates/{id}/
POST   /agents/from-template/

## 25.3 Capabilities and Permissions

GET    /agents/{id}/capabilities/
PUT    /agents/{id}/capabilities/
GET    /agents/{id}/permissions/
POST   /agents/{id}/permission-requests/

## 25.4 Autonomy

GET    /agents/{id}/autonomy/
POST   /agents/{id}/autonomy-change-requests/

## 25.5 Workflows

GET    /agents/{id}/workflows/
POST   /agents/{id}/workflows/
GET    /workflows/{id}/
PATCH  /workflows/{id}/
POST   /workflows/{id}/validate/

## 25.6 Testing

POST   /agents/{id}/tests/
GET    /agents/{id}/tests/
GET    /tests/{id}/

## 25.7 Deployment

POST   /agents/{id}/deployment-requests/
GET    /agents/{id}/versions/
GET    /agents/{id}/versions/{version}/
POST   /agents/{id}/rollback-requests/

## 25.8 Execution Monitoring

GET    /executions/
GET    /executions/{id}/
POST   /executions/{id}/cancel/
POST   /executions/{id}/retry/

## 25.9 Approvals

GET    /approvals/
GET    /approvals/{id}/
POST   /approvals/{id}/approve/
POST   /approvals/{id}/reject/

All endpoints are proposed.

They must use authenticated identities,
organisation scoping, permission checks,
validation, idempotency where applicable,
and audit logging.

The backend must revalidate authority
at the time of execution.

---

# 26. Offline and Synchronisation Behaviour

Agent Studio should support local-first
access to appropriate management information.

## 26.1 Offline Access

When offline, authorised users may be able
to view cached:

- Agent definitions.
- Agent documentation.
- Previous execution summaries.
- Agent templates.
- Configuration drafts.

## 26.2 Offline Restrictions

The following operations should require
appropriate online or authoritative service
validation:

- Deployment.
- Permission changes.
- Autonomy changes.
- Credential management.
- Live execution authorisation.
- Approval of consequential actions.

## 26.3 Draft Synchronisation

Offline configuration drafts may be stored
locally and synchronised later.

The system must detect conflicting changes.

It must not silently overwrite an approved
agent configuration.

## 26.4 Execution Integrity

Offline availability must not imply that
an agent may bypass the authorised runtime.

Any locally supported execution must use
the approved local execution architecture
and current enforceable authority policies.

---

# 27. Data Integrity and Audit Requirements

Agent Studio must enforce:

1. Unique agent identities.
2. Versioned agent configurations.
3. Explicit permissions.
4. Explicit autonomy settings.
5. Approved deployment records.
6. Traceable workflow versions.
7. Execution identifiers.
8. Reliable approval history.
9. Protected audit records.
10. Controlled rollback.
11. Credential revocation.
12. Organisation-level isolation.

Execution records must identify the agent
version and workflow version responsible
for the work.

---

# 28. V1 Scope

Agent Studio must be designed with the
long-term DAIS architecture in mind, but
the first release must remain practical.

## 28.1 Proposed V1 Capabilities

- Agent Studio navigation and overview.
- Basic agent directory.
- Agent identity and registration.
- Basic agent templates.
- Create agent drafts.
- Guided agent configuration.
- Basic responsibilities.
- Capability selection from approved options.
- Permission review.
- Level 0 and Level 1 autonomy configuration.
- Basic approval workflow.
- Basic controlled testing.
- Agent version records.
- Agent activation and suspension.
- Basic execution history.
- Agent status monitoring.
- Doku Assistant support for configuration.
- Integration with DIP and authorised Doku APIs.

## 28.2 V1 Execution Boundaries

The first release should focus on agents
that assist employees rather than independently
controlling critical business operations.

Examples:

- Reporting assistant.
- Inventory analysis assistant.
- Customer enquiry drafting assistant.
- Procurement recommendation assistant.
- Administrative task assistant.

Agents should primarily analyse, prepare,
recommend and create drafts.

Execution of consequential operations
requires the relevant human approval.

## 28.3 Deferred Capabilities

- Full visual workflow designer.
- Advanced Level 2–4 autonomy.
- Large-scale multi-agent coordination.
- Public agent marketplace.
- Third-party agent publishing.
- Advanced agent simulation.
- Complex agent-to-agent delegation.
- Autonomous multi-branch coordination.
- Advanced agent performance benchmarking.
- Advanced resource scheduling.
- Enterprise agent governance dashboards.

The architecture should preserve extension
points for these capabilities.

---

# 29. Acceptance Criteria

Agent Studio V1 is acceptable when:

1. Authorised users can open Agent Studio.
2. Users can view agents within their scope.
3. Users can create an agent draft.
4. Users can configure agent responsibilities.
5. Users can select approved capabilities.
6. Users can review requested permissions.
7. Users can configure supported autonomy levels.
8. Users can save an agent without deploying it.
9. Users can run controlled tests.
10. Users can inspect test results.
11. Users can submit deployment requests.
12. Authorised users can approve or reject requests.
13. Agents cannot approve their own deployment.
14. Approved agents can be activated.
15. Authorised users can suspend agents.
16. Agent executions are traceable.
17. Agent versions are preserved.
18. Permission changes are auditable.
19. Agent activity is organisation-scoped.
20. AI cannot bypass the Authority Service.
21. Offline drafts do not silently overwrite live
    configurations.
22. The interface supports the established
    Doku Workspace Manager.
23. The interface adapts to user permissions.
24. Agent failures are visible and investigable.

---

# 30. Proposed Decision Register

The following decisions are proposals for
formal review. They are not automatically
approved architectural decisions.

| ID | Proposed Decision |
|---|---|
| AGS-001 | Agent Studio is the central environment for creating and managing Doku agents. |
| AGS-002 | Every agent must have a distinct registered identity. |
| AGS-003 | Agent configuration must be version-controlled. |
| AGS-004 | Agents must use explicit capability definitions. |
| AGS-005 | Agent permissions must be controlled through the Authority Service. |
| AGS-006 | Agent capability and agent authority must remain separate. |
| AGS-007 | Autonomy must be configurable and restricted by policy. |
| AGS-008 | Agent creation must not automatically activate an agent. |
| AGS-009 | Deployment must follow validation and approval requirements. |
| AGS-010 | Agent execution must be auditable. |
| AGS-011 | Agents must not approve their own consequential actions. |
| AGS-012 | Agent workflows must support human approval stages. |
| AGS-013 | Agent execution must use the authorised runtime. |
| AGS-014 | Agent-to-agent communication must be authenticated and authorised. |
| AGS-015 | Emergency suspension must be available to authorised users. |
| AGS-016 | Agent rollback must not reverse completed business transactions. |
| AGS-017 | Testing must be separated from live business execution. |
| AGS-018 | Agent performance must be evaluated using evidence-based criteria. |
| AGS-019 | Human and AI workforce identities must remain distinct. |
| AGS-020 | Agent Studio must integrate with DIP, DAIS and Doku Platform Core. |

---

# 31. Final Design Direction

Doku Agent Studio should make the creation
and management of intelligent business agents
accessible to ordinary business owners while
providing the governance and technical depth
required by larger organisations.

It should not become an unrestricted AI
automation playground.

It is a controlled environment for building
a reliable AI workforce.

The guiding principle is:

**Create freely. Configure carefully.
Test thoroughly. Approve responsibly.
Deploy securely. Monitor continuously.**

Agent Studio is the management environment
for the Doku AI workforce.

DAIS is the execution and coordination
architecture that allows that workforce
to operate within authorised boundaries.
```

**Next document in the sequence:** `DOKU_V1_DOKU_INTELLIGENCE_AND_AI_ASSISTANT_UI_SPECIFICATION.md`

That specification will define the user-facing intelligence experience across Doku: the global Doku Assistant, conversational interaction, contextual intelligence, model-assisted work, AI task execution visibility, and how users interact with DIP and DAIS without needing to understand their internal architecture.