# Doku Component Intelligence (DCI)

**Project:** DokuAI  
**Platform:** Doku  
**Architecture:** Doku Component Intelligence  
**Version:** 0.4  
**Status:** Design milestone completed

---

## 1. Introduction

Doku Component Intelligence (DCI) is the intelligence framework that
enables individual Doku components to understand their purpose,
interpret their context, analyse authorised information, communicate
with users, collaborate across divisions and initiate appropriate
workflows.

The objective is to transform Doku components from ordinary
application interfaces into intelligent business tools.

For example:

- A Finance component can explain financial performance.
- An Inventory component can identify stock problems.
- A Marketing component can analyse campaigns.
- A Printing Operations component can identify production delays.
- A Business Performance component can investigate declining sales.

Each component has intelligence appropriate to its responsibilities.

DCI is not a separate AI platform. It extends the DokuAI Intelligence
Platform (DIP) and works through the Doku AI Orchestrator.

---

## 2. Core Design Principle

Every Doku component should be capable of understanding its own
purpose and assisting the user intelligently.

However, intelligence must always operate within the component's
defined responsibilities and the user's permissions.

AI capabilities must never automatically grant additional authority.

---

## 3. Five Core Intelligence Capabilities

### 3.1 Contextual Intelligence

Components understand their current working context.

Context may include:

- Component identity and purpose.
- Current dashboard or workspace.
- Selected records.
- Active filters.
- Current reporting period.
- Selected branch.
- Relevant business information.
- User role and authorised access.

Example:

A user opens the Inventory component and asks:

"Why is this product running low?"

The component understands that "this product" refers to the
currently selected product.

Contextual interpretation must be reliable. If the reference is
ambiguous, Doku should ask for clarification.

### 3.2 Analytical Intelligence

Components can analyse authorised information and explain findings.

Examples:

- Identify declining sales.
- Compare monthly expenses.
- Analyse inventory movement.
- Identify frequently purchased products.
- Examine customer purchasing patterns.
- Identify overdue payments.
- Compare branch performance.

Important distinction:

Deterministic services perform exact calculations.

AI interprets, explains and communicates the results.

AI must not invent financial figures or present estimates as verified
records.

### 3.3 Conversational Intelligence

Users can communicate naturally with components.

Examples:

- "Show me this month's sales."
- "Compare this branch with last month."
- "Explain why expenses increased."
- "Prepare an inventory report."
- "Find products that need restocking."

The Component Intelligence Panel provides the conversational
interface.

### 3.4 Proactive Intelligence

Components can monitor authorised events and conditions.

Examples:

- Inventory below reorder level.
- Unusually high expenses.
- Declining sales.
- Overdue customer payments.
- Delayed printing jobs.
- Supplier delivery delays.
- Equipment maintenance requirements.

When relevant conditions occur, Doku may:

1. Identify the condition.
2. Analyse relevant information.
3. Generate an explanation.
4. Recommend an action.
5. Create a task or notification.
6. Request approval where necessary.

Proactive intelligence must support configurable notification
frequency and duplicate-alert prevention.

### 3.5 Collaborative Intelligence

Components can request intelligence or services from other Doku
divisions.

For example:

A Business Performance component identifies declining sales.

It may request assistance from:

- Sales Intelligence.
- Inventory Intelligence.
- Marketing Intelligence.
- Finance Intelligence.

The Orchestrator coordinates these requests.

Components must not bypass the central permission and orchestration
framework.

---

## 4. Component Intelligence Engine (DCIE)

The Doku Component Intelligence Engine provides the logical services
required to support intelligent components.

Its proposed services include:

### 4.1 Component Context Manager

Maintains relevant component context.

### 4.2 Intelligence Router

Determines which intelligence capabilities and models are required.

### 4.3 Data Retrieval Service

Retrieves authorised information from approved business services.

### 4.4 Analysis Coordinator

Coordinates analytical operations and deterministic calculations.

### 4.5 Conversation Service

Manages natural-language interaction with users.

### 4.6 Proactive Intelligence Service

Evaluates configured events and conditions.

### 4.7 Collaboration Coordinator

Coordinates requests between different Doku divisions.

### 4.8 Recommendation Service

Generates recommendations based on verified information.

### 4.9 Response Validator

Checks evidence, accuracy, calculations, freshness and uncertainty.

### 4.10 Action Coordinator

Coordinates approved actions and workflows through the Doku
Orchestrator.

These are logical architectural services. They do not necessarily
need to operate as separate applications or processes.

---

## 5. Component Intelligence Profile

Every intelligent component should have a Component Intelligence
Profile.

The profile defines how intelligence operates within that component.

It includes:

- Component identity.
- Component version.
- Division.
- Purpose and responsibilities.
- Permitted data sources.
- Permitted business and branch scope.
- Available intelligence capabilities.
- Permitted event subscriptions.
- Available actions.
- Restrictions.
- Component-specific instructions.
- Communication personality.
- Proactive monitoring settings.
- Offline intelligence capabilities.
- Data freshness indicators.

IMPORTANT:

The Component Intelligence Profile describes what the component
is designed to do.

It does not independently grant permissions.

The Permission Engine remains the authority for access and actions.

---

## 6. Component Intelligence Panel

The Component Intelligence Panel is a reusable conversational
interface that can be attached to any Doku component.

It provides:

- Natural-language questions.
- Contextual explanations.
- Data comparisons.
- Analysis.
- Report generation.
- Recommendations.
- Workflow initiation.
- Follow-up questions.
- Proactive notifications.

### Workspace behaviour

The panel follows the Doku Component Framework.

It can be:

- Docked.
- Floating.
- Detached.
- Minimized.
- Moved between monitors.

Users should be able to work with the intelligence panel without
leaving their current component.

---

## 7. Cross-Division Intelligence

A component can request authorised intelligence from another Doku
division even when that division's user interface is not currently
open.

Example:

A user working in the Finance component asks:

"Why did our inventory expenses increase?"

Doku may request information from Inventory and Procurement services.

The Inventory interface does not need to be open.

### Cross-Division Request Process

1. Identify the user, business, component and purpose.
2. Submit the request to the Doku AI Orchestrator.
3. Verify user and component permissions.
4. Verify business and branch access.
5. Retrieve only the necessary authorised information.
6. Coordinate relevant intelligence capabilities.
7. Validate results and supporting evidence.
8. Return the findings to the requesting component.
9. Record significant access and actions in the Doku Trust Ledger.

Workspace visibility is not an authorisation boundary.

A component being able to request information does not mean it can
access information without permission.

---

## 8. Intelligence Capability Levels

DCI introduces four intelligence capability levels.

### Level 0 — Passive

The component provides its normal functionality without active
AI assistance.

### Level 1 — Assisted

The component answers questions, explains information and helps
users complete tasks.

### Level 2 — Analytical

The component performs deeper analysis, comparisons and
recommendations.

### Level 3 — Proactive

The component monitors configured conditions, identifies
opportunities and problems, and initiates authorised workflows.

IMPORTANT:

These levels describe intelligence capabilities.

They do not define action permissions or autonomy.

A Level 3 component cannot independently approve a purchase order
unless the business has explicitly delegated that authority under
the applicable policies.

---

## 9. Component Personality

Users can configure the communication style of individual
components.

Examples:

**Finance Monitor**
- Professional.
- Precise.
- Analytical.
- Explanatory.

**Marketing Assistant**
- Creative.
- Conversational.
- Suggestive.

**Inventory Monitor**
- Concise.
- Operational.
- Direct.

**Business Health Monitor**
- Analytical.
- Detailed.
- Explanatory.

Personality affects presentation and communication only.

It must never change:

- Permissions.
- Authority.
- Approval requirements.
- Calculation methods.
- Evidence standards.
- Privacy rules.
- Security restrictions.
- Accuracy requirements.

---

## 10. AI Availability and User Control

### Confirmed Design Decision

AI capabilities should be available by default for newly created
Doku components.

Users must be able to disable AI capabilities.

This does not mean:

- AI must constantly execute in the background.
- Every intelligence function must be activated automatically.
- Every component must use the same AI capabilities.

The available functions must match the component's purpose.

For example, a POS component may require limited AI assistance,
while a Business Intelligence component may require extensive
analytical capabilities.

Users retain control over AI availability and configuration.

---

## 11. Offline and Local Intelligence

DCI must support Doku's local-first and hybrid architecture.

When cloud AI services are unavailable, components may continue
using:

- Locally available business records.
- Deterministic calculations.
- Local business rules.
- Previously generated alerts.
- Local recommendations where supported.
- Queued events awaiting synchronisation.

Cloud-dependent analysis may be unavailable or delayed.

Doku must communicate:

- Whether information is current.
- Whether records are synchronised.
- Whether analysis is incomplete.
- Whether cloud intelligence is unavailable.

Doku must never present outdated or incomplete information as
current and verified.

Essential business operations must not depend on cloud AI.

---

## 12. Privacy and Security

DCI operates under the Doku Privacy and Trust Architecture.

Requirements include:

1. Components access only authorised information.
2. AI requests inherit applicable user permissions.
3. Business and branch boundaries must be enforced.
4. Cross-division requests pass through the Orchestrator.
5. External AI processing follows the Privacy Gateway.
6. Private business data must not be exposed to Doku Prime.
7. Significant access and actions are recorded in the Trust Ledger.
8. Personality settings cannot override security policies.
9. AI capabilities do not automatically expand permissions.
10. Proactive actions remain subject to autonomy and approval rules.

### Information integrity

Doku must distinguish between:

- Verified facts.
- Calculated results.
- Estimates.
- Assumptions.
- Recommendations.

Users should be able to understand the basis of important
recommendations.

---

## 13. Relationship with Other Doku Architecture

DCI integrates with the following systems:

| Architecture | Responsibility |
|---|---|
| DokuAI Intelligence Platform | Provides specialised AI capabilities |
| Doku AI Orchestrator | Coordinates intelligence and workflows |
| Doku Component Framework | Defines reusable components |
| Doku Workspace Manager | Manages component placement and workspace behaviour |
| Permission Engine | Enforces access and action authority |
| Doku Autonomous Intelligence System | Supports proactive business intelligence |
| Doku Task Centre | Displays and manages generated tasks |
| Doku Notification Centre | Delivers alerts and notifications |
| Doku Trust Ledger | Records significant actions and access |
| Doku Privacy Gateway | Controls permitted information transfers |

DCI extends these systems rather than replacing them.

---

## 14. Guiding Principles

Doku Component Intelligence must follow these principles:

1. Every component understands its purpose.
2. Intelligence is contextual.
3. Intelligence is relevant to the component's responsibilities.
4. Users control AI availability.
5. Components can collaborate across divisions.
6. Permissions are centrally enforced.
7. AI recommendations are evidence-based.
8. Exact calculations use trusted services.
9. Offline capabilities remain available where possible.
10. Privacy is preserved.
11. Users can configure component personalities.
12. Intelligence never automatically grants authority.

---

## 15. Confirmed Decisions

The following decisions were explicitly accepted:

### Decision 1
AI capabilities are available by default for newly created components,
but users can disable them.

### Decision 2
Components can request authorised intelligence from other Doku
divisions even when those divisions are not open in the workspace.

### Decision 3
Users can configure individual component communication
personalities without changing permissions or authority.

---

## 16. Future Design Work

Potential future areas include:

- Component Intelligence configuration interface.
- Component-specific AI settings.
- Intelligence performance monitoring.
- Component intelligence testing.
- Custom intelligence instructions.
- Component intelligence templates.
- Intelligence usage and cost controls.
- Advanced proactive monitoring configuration.

These remain future design areas, not confirmed implementation
commitments.

---

## 17. Conclusion

Doku Component Intelligence establishes the foundation for making
Doku components intelligent, contextual and collaborative.

It allows users to interact naturally with individual business
components while enabling those components to work together
through the central Doku intelligence architecture.

The objective is not simply to add chatbots to application screens.

The objective is to create an intelligent business environment
where every component understands its responsibilities and can
help users make better decisions.