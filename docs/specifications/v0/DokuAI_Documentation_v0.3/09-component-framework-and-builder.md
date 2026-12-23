# 09 — Doku Component Framework & Component Builder

**Document status:** Design milestone completed; foundational direction accepted.  
**Version:** DokuAI Documentation v0.2  
**Scope:** Reusable Doku components, component runtime and lifecycle, component communication, workspace integration, and user-created operational tools.

## 1. Purpose

The Doku Component Framework (DCF) provides the common architecture through which independent tools and interface elements can be registered, run, configured, connected, secured, and reused throughout the Doku ecosystem.

A component may appear in Doku Command Centre, Doku Workspace Studio, a role-specific workspace, or another authorised Doku environment without being rebuilt for each location.

**Guiding principle:** One ecosystem. Reusable components. User-defined workspaces and tools.

## 2. What is a Doku Component?

A Doku Component is an independent, reusable interface element that provides a defined capability. Examples include:

- Business Performance
- Inventory Monitor
- Financial Summary
- Employee Overview
- Print Queue
- Customer Orders
- Document Editor
- AI Agent Monitor
- File Explorer
- Doku AI Assistant

Components should have clear boundaries and use approved Doku services rather than directly reaching into unrelated components' internal data or databases.

## 3. Doku Component Framework layers

### 3.1 Component Registry
The registry is the catalogue and source of component metadata. A component record should include:

- Unique component ID and display name
- Description and Doku division
- Publisher/developer and ownership category
- Version and compatibility requirements
- Required services and capabilities
- Required permissions and data scopes
- Supported display modes and size constraints
- Lifecycle and availability status

Example identifier: `doku.inventory.stock_monitor`.

### 3.2 Component Runtime
The runtime manages component loading, initialisation, execution, suspension, unloading, resource use, errors, and communication with approved services. Components should not need to know which physical monitor hosts them; the Workspace Engine handles placement.

### 3.3 Component Interface Standards
Components may have distinct interfaces and controls while following shared Doku standards for navigation, accessibility, interaction, status, and visual consistency. Components should adapt to available space where practical.

### 3.4 Component Communication System
Components exchange approved messages and events through defined interfaces and shared services. They should not use uncontrolled direct access to one another's internals.

Illustrative events include:
- `order.created`
- `sale.completed`
- `inventory.low_stock`
- `purchase_order.created`
- `print_job.completed`
- `customer.registered`
- `employee.task_assigned`
- `agent.task_completed`

An example workflow: a customer order is created; the Print Queue receives the production task; Inventory checks required materials; Finance receives relevant billing information. Each service and component only receives the information its permissions allow.

### 3.5 Workspace Integration
The Doku Workspace Engine manages component placement, docking, floating, detaching, minimising, resizing, monitor assignment, saved layouts, profiles, and session restoration. Workspace Studio is the visual environment for configuring these arrangements.

## 4. Display modes and responsive behaviour

The framework should support four standard display modes:

| Mode | Behaviour |
|---|---|
| Docked | Lives within a workspace layout |
| Floating | Appears as a movable window above other components |
| Detached | Runs in an independent Doku window while remaining part of the Doku environment |
| Minimized | Temporarily hidden but remains available |

Components may provide compact, standard, and expanded presentations, with appropriate minimum/maximum dimensions. The same component should adapt to its available space rather than requiring a separate implementation for every layout.

## 5. Permissions and security

Component placement must never grant access to data or actions. Three checks remain distinct:

1. **Component access:** may this user open the component?
2. **Data access:** which records and fields may it view?
3. **Action permission:** which operations may it perform?

The Permission Engine and business policies remain authoritative. For example, a sales assistant might view stock availability while a stock controller can update records and a manager can approve adjustments within configured limits.

Components use least privilege, scoped service interfaces, and explicit capability grants. A component must not receive unrestricted database, filesystem, network, or system access simply because it needs one function.

## 6. Component customisation and lifecycle

Users may configure permitted component properties such as filters, branch scope, thresholds, sorting, display mode, refresh behaviour, and notifications.

A proposed lifecycle is:

**Registered → Available → Enabled/Installed → Loaded → Active → Suspended/Unloaded → Updated or Retired**

Availability in the catalogue is distinct from activation by a business. Role permissions still apply after activation. Updates require compatibility checks, version tracking, and a rollback path.

## 7. Native and external components

### Native components
Built and maintained by DokuAI and integrated with official Doku services.

### External components
The architecture should allow future third-party components and a Doku Component Marketplace. This is a future capability, not a prerequisite for the initial release. External publishers and components require verification, declared capabilities and permissions, security review, compatibility testing, version management, clear pricing, and revocation mechanisms.

## 8. Doku Component Builder

**Accepted direction:** Users should be able to create their own components, including components that perform authorised business operations rather than merely displaying information.

The objective is to let a user describe a useful tool and have Doku help assemble, configure, test, and publish it without requiring the user to program.

### 8.1 Creation modes
1. **AI Builder:** natural-language description of the desired tool.
2. **Visual Builder:** drag, drop, and configure interface elements.
3. **Advanced Builder:** configure data connections, events, logic, and interactions; custom scripting may be considered later within a controlled execution environment.

No-code creation is the primary experience. All creation modes must produce components compatible with the DCF.

### 8.2 Example
A stationery and printing business owner asks:

> Create a panel showing today's sales, completed printing jobs, outstanding customer payments, and products below reorder level. Include a button to generate the daily report and a button to prepare end-of-day reconciliation.

The Builder should:
1. Interpret the requested purpose and behaviour.
2. Identify the necessary Doku services and data sources.
3. Check the user's permissions and business scope.
4. Design the interface.
5. Configure authorised data connections.
6. Define interactions and operational actions.
7. Generate a preview.
8. Test with sample or sandbox data.
9. Show the permissions and action boundaries.
10. Require appropriate approval before publication.
11. Register and save the resulting component.

### 8.3 Builder services
Proposed internal services:

- Component Design Engine
- AI Component Assistant
- Data Connection Manager
- Logic & Interaction Engine
- Permission Validator
- Component Sandbox
- Component Publisher
- Component Version Manager

### 8.4 Operational components
Custom components may perform real business operations when explicitly authorised. Examples include generating reports, preparing reconciliations, preparing purchase orders, creating tasks, or initiating an approved workflow.

The component may present an action, but it does not gain authority merely by containing a button. Every operation must pass through the same trusted action pipeline as other Doku operations:

**Request → Identity and Permission Check → Business Policy → Risk/Approval Check → Execution Service → Verification → Trust Ledger**

Consequential actions require the configured human approval or delegated authority. Financial calculations should use deterministic services; AI may explain results but must not invent figures.

### 8.5 Sandbox and publication
Testing is mandatory before a user-created component is activated. The sandbox should test interface behaviour, data access, permissions, action boundaries, error handling, and simulated events. It must be isolated from production so that tests cannot accidentally issue real purchase orders, change stock, or send external communications.

Publication requires an authorised review/approval appropriate to the component's ownership and risk. Components need versioning, change history, and rollback.

## 9. Component ownership

Three ownership categories are proposed:

- **Personal components:** created for an individual user's authorised workspaces; not automatically shared.
- **Business components:** approved for use by a business, selected branches, or roles under business policy.
- **Published components:** approved for wider distribution through a future marketplace.

Sharing a component does not automatically share its underlying data access or grant its users the creator's permissions. Each user and installation must be authorised independently.

## 10. Example: custom Stock & Purchasing Intelligence Panel

A user combines permitted capabilities from Inventory, Sales Analytics, and Procurement into one component. It displays stock risks and sales movement, then offers to prepare a purchase order. It cannot independently approve or send the order unless the business has explicitly granted that action authority under its policies.

## 11. Relationship to other Doku systems

| System | Responsibility |
|---|---|
| Component Registry | Catalogue, identity, metadata, versions |
| Component Runtime | Loading, execution, lifecycle |
| Component Communication System | Approved events and service interfaces |
| Permission Engine | Identity, scope, authority and policy |
| Workspace Engine | Windowing, placement, layouts and sessions |
| Workspace Studio | Visual workspace design |
| Component Builder | User-created component design and packaging |
| Sandbox | Isolated testing |
| Trust Ledger | Audit of significant access, changes and actions |
| Doku Command Centre | Business operations environment |

These systems must remain distinct. Workspace Studio arranges components; it does not duplicate the business logic of Finance, Inventory, or other services.

## 12. Foundational decisions recorded

The user explicitly confirmed:
- Doku Workspace Studio supports completely custom workspaces combining components from any Doku division.
- Users should be able to create their own components.
- User-created components should be able to perform actual business operations, not just display information.

The following are the recommended implementation principles for those accepted directions:
- Unique component identity and central registration.
- Reusable components with defined interfaces.
- Approved event/service communication.
- Docked, floating, detached, and minimised modes.
- Responsive compact, standard, and expanded presentations.
- Independent component, data, and action permissions.
- AI, visual, and advanced creation modes.
- Mandatory sandbox testing and controlled publication.
- Personal, business, and future published ownership categories.
- Versioning, auditability, and rollback.
- All operational actions pass through Doku's trusted permission and approval pipeline.

## 13. Open design questions

- Exact component packaging and runtime technology.
- Whether third-party components run in a process, container, WebView, or another sandbox model.
- Supported scripting language and capability restrictions, if scripting is introduced.
- Detailed event schema and compatibility/versioning rules.
- Marketplace governance, commercial terms, and publisher verification.
- Offline behaviour and synchronisation of custom components.
- Accessibility and mobile/touch adaptations.
