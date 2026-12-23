# 7. Doku Command Centre and Workspace Design

## 7.1 Purpose

Doku Command Centre is the proposed central operating cockpit of the
Doku ecosystem.

It is more than a dashboard. It is an interactive workspace through
which authorised users observe, manage and control business operations.

A user should be able to inspect business performance, coordinate human
and AI work, review approvals, investigate issues and initiate
authorised actions without constantly navigating between disconnected
modules.

## 7.2 Visual direction

The first visual concept established a modern dark desktop interface
with: - Doku branding and left navigation. - Top-level business
indicator cards. - Central analytics and workforce panels. - Pending
approvals. - Persistent Doku AI Assistant. - A floating task window. -
Blue, cyan and other restrained accent colours. - Clear typography and
high information density.

The visual is a design direction, not a final pixel-perfect
specification. Light theme and accessibility refinements remain to be
designed.

## 7.3 Main workspace regions

  -----------------------------------------------------------------------
  Region                              Purpose
  ----------------------------------- -----------------------------------
  Navigation Panel                    Access Doku divisions and modules

  Command Bar                         Search, natural-language commands,
                                      notifications and profile

  Business Overview                   Key business indicators

  Main Workspace                      Interactive business components

  Doku AI Assistant                   Conversational and command
                                      interface
  -----------------------------------------------------------------------

These regions should be configurable within sensible usability
constraints.

## 7.4 Navigation

Potential navigation: - Command Centre. - Organisation. - Workforce. -
Tasks & Projects. - Inventory. - Sales & Customers. - Finance. -
Procurement. - Business Services. - Creative Studio. - Marketing. -
Analytics. - Communication. - AI Agents. - System Guardian. -
Settings. - Help.

The visible navigation adapts to role and permissions. Hiding a
navigation item does not replace backend permission enforcement.

## 7.5 Business overview components

### Business Performance

Shows revenue, expenses, profit, sales growth and comparisons over a
selected period. Expanded views may show daily, weekly and monthly
trends, branch performance and product/service performance.

### Workforce Overview

Shows human workforce and AI agents, availability where configured,
current work and tasks needing attention.

### Tasks Overview

Shows active, pending, overdue and blocked tasks, and tasks awaiting
approval.

### Financial Position

Shows cash and bank balances where connected, receivables, payables,
revenue and expenses. It must clearly distinguish cash position from
accounting profit and outstanding debts.

### Inventory Status

Shows stock health, low-stock and out-of-stock products, expiry warnings
where relevant, stock valuation and pending purchase orders.

Components should support filters, periods, drill-down and
role-appropriate detail.

## 7.6 Business Performance Workspace

Potential views: - Overall Performance. - Branch Performance. - Product
and Service Performance.

Selecting a branch or chart item should open a detailed view without
unnecessarily replacing the user's main workspace. Details may open as a
floating component, docked panel or full workspace.

## 7.7 Workforce Overview

Three views: 1. Human Workforce. 2. AI Workforce. 3. Collaborative
Activities.

Collaborative Activities shows tasks involving people and agents,
participants, status and progress. Selecting a project opens its
workflow and history.

## 7.8 Pending Approvals

A central approval queue consolidates requests from different modules.

Potential requests: - Purchase orders. - Refunds. - Marketing
campaigns. - Stock adjustments. - Employee leave.

Each request should show who initiated it, what is requested, rationale,
supporting information, possible consequences and applicable approval
limits.

Actions may include approve, reject, request more information, delegate
review or open details, depending on permissions.

An agent must not approve its own request.

## 7.9 Doku AI Assistant

The Assistant is a persistent operating interface accessible throughout
Doku.

### Interaction modes

**Conversational:** answer questions and explain business information.

**Command execution:** prepare or perform authorised actions, such as
moving a component or creating a workspace.

**Proactive intelligence:** bring important alerts, recommendations and
completed work to the user's attention.

The Assistant should understand the current component context only to
the extent permitted by the user's access rights.

## 7.10 Notifications

A central Notification Centre may categorise: - Business. - Financial. -
Inventory. - Workforce. - AI Agents. - Security. - System.

Users may mark as read, pin, filter, configure preferences, assign
follow-up and open the relevant component.

Critical alerts must be distinguished from low-priority reminders.
Notification behaviour should respect the user's work context and
preferences.

## 7.11 Doku Component Framework (DCF)

The proposed Doku Component Framework makes major interface elements
independent and reusable.

Potential components: - Business Performance. - Workforce Overview. -
Inventory Monitor. - Financial Summary. - Pending Approvals. - AI
Assistant. - Task Manager. - Branch Performance. - Customer Activity. -
Printing Queue.

Each component should define: 1. Identity. 2. Functionality. 3. Data
requirements. 4. Permissions. 5. Configuration. 6. Display settings. 7.
Interaction behaviour. 8. Connections to other components.

The same component may appear in different modules or role-specific
workspaces while enforcing the same underlying permissions.

## 7.12 Component display states

  -----------------------------------------------------------------------
  State                               Behaviour
  ----------------------------------- -----------------------------------
  Docked                              Lives inside the main workspace

  Floating                            Movable window within the
                                      application environment

  Detached                            Independent application window that
                                      can be moved to another monitor

  Minimized                           Reduced to a compact accessible
                                      state
  -----------------------------------------------------------------------

The exact technical windowing model remains to be designed.

## 7.13 Multi-monitor operation

Example: - Monitor 1: Command Centre, Business Performance, Financial
Position, Workforce Overview and AI Assistant. - Monitor 2: Inventory
Monitor, Pending Approvals, Task Centre and Branch Performance.

Users can move components by drag-and-drop, resize them and save
layouts.

Doku should detect available displays and adapt to different resolutions
and scaling settings.

## 7.14 Workspace profiles

Potential profiles: - Business Owner Workspace. - Finance Workspace. -
Inventory Workspace. - Marketing Workspace. - Printing Operations
Workspace. - Morning Workspace. - Operations Workspace. - Creative
Workspace.

Users can add, remove, resize, rearrange and configure components; save
multiple profiles; and restore a previous layout.

Doku may recommend a layout based on role, tasks and monitor setup, but
users remain in control. No component should unexpectedly disappear or
change permissions.

## 7.15 Command Centre architecture

The Command Centre should compose existing Doku services rather than
duplicate business logic.

Conceptual structure:

``` text
                 DOKU COMMAND CENTRE
                         |
          +--------------+--------------+
          |              |              |
      Navigation     Command Bar    AI Assistant
          |              |              |
          +--------------+--------------+
                         |
               COMMAND CENTRE CORE
                         |
        +----------------+----------------+
        |                |                |
   Component        Workspace         Notification
   Framework         Manager             Centre
        |                |                |
        +----------------+----------------+
                         |
                BUSINESS COMPONENTS
                         |
      +----------+----------+----------+
      |          |          |          |
   Business   Workforce   Finance   Inventory
   Analytics  Overview    Overview   Monitor
                         |
                  DOKU SERVICES
                         |
       +-----------------+-----------------+
       |                 |                 |
   Permissions       AI Orchestrator    Data Services
       |                 |                 |
       +-----------------+-----------------+
                         |
                 DOKU BUSINESS DATA
```

## 7.16 Command Centre principles

1.  **Contextual Intelligence:** Doku understands the user's current
    task and component context within their permissions.
2.  **Unified Operations:** related components can work together to
    complete business tasks.
3.  **User-Controlled Workspace:** Doku can recommend and arrange
    layouts, while the user retains control.
4.  **Reusable Components:** components can be reused across modules
    without duplicating business logic.
5.  **Permission Consistency:** every component enforces the same
    underlying access controls as the relevant business services.


## Workspace Studio and the Doku Component Framework — v0.2 update

Workspace Studio is a universal workspace designer. It supports completely custom workspaces combining components from any Doku division, subject to user permissions and device capabilities.

The **Doku Component Framework (DCF)** provides reusable components; the **Doku Workspace Engine** positions and manages them; and **Doku Workspace Studio** gives users the visual and conversational tools to design layouts.

A component can be docked, floating, detached, or minimised. Layouts can span multiple monitors and be saved as reusable profiles. Moving a component never changes its data or action permissions.

The Doku Component Builder is a related capability: users can create new reusable components and save them to personal or business libraries. Components that perform operations must use approved Doku services and pass through the Permission Engine, business policy, approval checks, verification, and Trust Ledger. See `09-component-framework-and-builder.md` for the full architecture.
