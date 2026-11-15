# 10 — Doku Component Builder: Detailed Product Design

**Document status:** Design milestone completed; key product decisions explicitly confirmed by the user.  
**Documentation version:** DokuAI Documentation v0.3  
**Related architecture:** `09-component-framework-and-builder.md`

## 1. Purpose

Doku Component Builder lets users create, customise, test, publish, and maintain reusable Doku components. Its purpose is to make tailored business tools accessible to non-programmers while supporting advanced configuration for experienced users.

A component may display information, support interactive work, or initiate authorised business operations. All operations remain subject to Doku permissions, business policy, approvals, verification, and audit.

## 2. Confirmed product decisions

The user explicitly confirmed all three decisions:

1. **Component complexity:** support simple, interactive, and advanced components.
2. **Ongoing AI assistance:** Doku AI remains available after publication to explain, inspect, troubleshoot, and propose modifications to a component.
3. **Component sharing:** users may share components with other Doku businesses in the future, forming the foundation of a Doku Component Marketplace.

These are accepted product directions. The implementation details below are design proposals unless otherwise stated.

## 3. Three creation modes

### 3.1 AI Component Builder — default
The user describes the desired tool in natural language. Doku interprets the request, proposes the interface, identifies required services and data, checks permissions, configures interactions, and presents a preview. Doku must show the proposed design and requested capabilities before applying or publishing changes.

Example request:

> Create a Daily Business Overview showing today's sales, expenses, profit, completed printing jobs, outstanding customer payments, and low-stock products. Add a button to prepare the daily report.

### 3.2 Visual Component Builder
A drag-and-drop editor for users who prefer direct visual design. Proposed elements include text, labels, buttons, images, icons, tables, charts, progress indicators, cards, input fields, dropdowns, notifications, search fields, and navigation controls.

Users configure each element's properties and connect it to an approved data source or action.

### 3.3 Advanced Component Builder
An advanced environment for configuring data connections, event subscriptions, conditional logic, workflow definitions, approved API integrations, and—if later supported—custom scripts inside a restricted execution environment.

All three modes must produce components compatible with the Doku Component Framework.

## 4. Builder workspace

The proposed Builder interface has six primary areas:

1. **AI Design Assistant** — interprets requests and guides the user.
2. **Component Canvas** — visual design and live preview.
3. **Element Library** — reusable interface elements.
4. **Data Connections** — approved Doku services and data sources.
5. **Logic & Actions** — triggers, conditions, and authorised operations.
6. **Testing & Publishing** — validation, sandbox tests, review, and release.

The Builder itself should follow Doku's detachable and multi-monitor workspace principles.

## 5. Component Canvas

The canvas supports drag-and-drop, resizing, repositioning, grouping, alignment, spacing, typography, themes, undo/redo, and preview.

Proposed preview modes:
- Compact
- Standard
- Expanded
- Full window

The same component should adapt to its available space where practical, including when docked, floating, or detached.

## 6. Data Connection Manager

Users select approved data sources and fields from Doku services. For example, a Sales connection might expose permitted fields such as total sales, cash received, credit sales, transaction count, sales by product, and sales by branch.

The Data Connection Manager must:
- Show the source and meaning of each field.
- Respect user, role, branch, and business scope.
- Distinguish live data from cached or synchronised data.
- Handle unavailable sources and offline states.
- Prevent a component from accessing fields or records outside its grants.
- Avoid copying data unnecessarily when a secure service query is sufficient.

A data connection is not permission to perform actions on those records.

## 7. Logic & Actions

Users can configure interactions and workflows. A beginner-friendly visual rule structure is proposed:

**WHEN → IF → THEN**

Example:
- WHEN a sale is completed.
- IF stock falls below the configured reorder level.
- THEN show a low-stock alert and create a purchasing recommendation.

Components may initiate real operations, including report generation, task creation, reconciliation preparation, or purchase-order preparation. The component is not itself the authority to execute them.

Every action must pass through the trusted Doku pipeline:

**Request → Identity and Permission Check → Business Policy → Risk and Approval Check → Execution Service → Verification → Trust Ledger**

Consequential actions require the configured approval or explicitly delegated authority. Duplicate action requests must be handled safely.

## 8. Sandbox testing

Testing is mandatory before publication. Proposed test categories:

| Test | Purpose |
|---|---|
| Interface | Layout, responsiveness, accessibility, usability |
| Data | Connections, field scope, accuracy, unavailable sources |
| Behaviour | Buttons, rules, events, workflow outcomes |
| Permission | User, role, branch, and action boundaries |
| Resilience | Offline state, service failure, invalid inputs, retry behaviour |
| Safety | No unintended production changes or external actions |

The sandbox must be isolated from production. It uses sample data, synthetic events, or specifically approved read-only test data. It must not accidentally issue real purchase orders, change stock, send communications, or alter business records.

A test report should identify passed checks, warnings, failures, and required changes.

## 9. Review and publishing

Proposed publishing sequence:

1. Complete component design.
2. Validate data connections and requested capabilities.
3. Run sandbox tests.
4. Review the interface and behaviour.
5. Review permissions and action boundaries.
6. Obtain approval appropriate to the component's risk and ownership.
7. Register and publish the component.
8. Make it available to its authorised audience.

Proposed component settings:

- Name and description
- Ownership category
- Personal or business availability
- Selected users, roles, or branches
- Required data and action permissions
- Version and change history
- Status: Draft, Testing, Published, Suspended

Updates must not silently expand permissions. Material changes to data access or actions require renewed validation and, where appropriate, approval.

## 10. Post-publication AI assistance

**Accepted direction:** Doku AI remains available throughout the component lifecycle, not only during creation.

After publication, users may ask Doku to:
- Explain what a component displays or does.
- Investigate displayed information using permitted records.
- Diagnose a connection or workflow problem.
- Propose layout or usability improvements.
- Add a feature or change a rule.
- Explain a test failure.
- Prepare a new version.

AI-proposed changes should be previewed, tested, and reviewed before release. Published components should not silently change their production behaviour. The user can retain the current version, apply the proposed update, or roll back.

AI explanations must distinguish verified facts from estimates and recommendations. Financial calculations use deterministic business services; AI explains results rather than inventing figures.

## 11. Component complexity tiers

**Accepted direction:** All three complexity levels are supported.

### Tier 1 — Simple components
Information panels, charts, indicators, summaries, and basic filters.

### Tier 2 — Interactive components
Buttons, forms, tables, searches, user inputs, and approved operational actions.

### Tier 3 — Advanced components
Multiple data sources, event subscriptions, conditional logic, multi-step workflows, and automation.

The interface should progressively disclose advanced capabilities so beginners are not overwhelmed. Complexity tiers must not imply different security standards: every tier follows the same permission and safety architecture.

## 12. Component templates

Templates are recommended to help users start quickly. Examples:

- Daily Sales Overview
- Stock Replenishment Panel
- Customer Debt Monitor
- Printing Production Tracker
- Employee Attendance Monitor
- Daily Financial Summary
- Branch Performance Comparison
- Purchase Order Management Panel

Templates are starting points, not fixed products. Users can customise them within their permissions.

## 13. Sharing and marketplace direction

**Accepted direction:** Components should eventually be shareable with other Doku businesses. This creates the foundation for a future Doku Component Marketplace.

Proposed sharing stages:
1. Personal component.
2. Business-shared component.
3. Export or transfer package for another business.
4. Reviewed marketplace publication.

Sharing a component must not share the creator's data, credentials, permissions, or business records. A receiving business must connect its own data sources and grant its own permissions. Components from external publishers require verification, security review, declared capabilities, compatibility checks, version management, clear pricing, and revocation.

Marketplace distribution is a future capability; it is not required for the initial Component Builder release.

## 14. Example: Daily Business Overview

A stationery and printing business owner requests a component showing today's sales, expenses, profit, completed print jobs, outstanding customer payments, and low-stock products. They also want a daily report button and an end-of-day reconciliation preparation action.

The Builder:
1. Identifies Sales, Finance, Printing, Customer Accounts, and Inventory services.
2. Lists the required fields and action capabilities.
3. Checks the user's access and branch scope.
4. Proposes a layout on the canvas.
5. Configures the report and reconciliation preparation actions.
6. Runs interface, data, behaviour, permission, and resilience tests in the sandbox.
7. Shows the user the test report and action boundaries.
8. Requests the required approval to publish.
9. Registers the component in the appropriate library.
10. Allows Doku AI to assist with later inspection and proposed version updates.

## 15. Relationship to the wider Doku architecture

| System | Responsibility |
|---|---|
| Doku Component Framework | Component identity, registry, runtime, interfaces, communication, lifecycle |
| Doku Component Builder | Component authoring and configuration |
| Data Connection Manager | Scoped access to approved services and fields |
| Logic & Actions | User-configured interactions and workflows |
| Permission Engine | Identity, data scope, action authority |
| Workflow Orchestrator | Coordinates multi-step operations |
| Component Sandbox | Isolated testing |
| Trust Ledger | Records significant access, changes, approvals, and actions |
| Workspace Engine | Component placement and window behaviour |
| Component Library | Stores and presents authorised components |

## 16. Remaining design questions

- Detailed visual layout and navigation of the Builder.
- Exact component element catalogue and property system.
- Data binding, refresh, caching, and offline rules.
- Formal workflow/rule representation and event schema.
- Supported script language and sandbox technology, if scripting is included.
- Test coverage requirements by component risk tier.
- Approval policy for publishing business-wide and marketplace components.
- Sharing package format, dependency handling, and compatibility.
- Marketplace moderation, publisher identity, pricing, and dispute processes.
