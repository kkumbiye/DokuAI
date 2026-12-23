# 8. Decision Register and Open Questions

## 8.1 Status definitions

-   **Agreed direction:** explicitly accepted by the user during product
    discussion.
-   **Proposed:** recommended design awaiting explicit confirmation.
-   **Future consideration:** idea to investigate later.
-   **Open:** insufficient detail to decide.

## 8.2 Agreed direction

  -----------------------------------------------------------------------
  Topic                               Direction
  ----------------------------------- -----------------------------------
  Product identity                    Doku is the product ecosystem;
                                      DokuAI is the company

  Universal application               One configurable Doku application
                                      rather than separate industry
                                      editions

  Business Profiles                   Profiles configure relevant modules
                                      and workflows

  Scalability                         Support single-site businesses
                                      through multi-branch organisations

  Hosting                             Local, cloud and hybrid choices

  Prime boundary                      Doku Prime must not receive private
                                      customer business data

  Local intelligence                  Doku provides local intelligence in
                                      individual installations

  AI strategy                         Multiple specialised AI
                                      capabilities rather than one
                                      monolithic model

  Intelligence architecture           DokuAI Intelligence Platform (DIP)

  Autonomous intelligence             Doku Autonomous Intelligence System
                                      (DAIS)

  Agent design                        Doku Agent Studio is a major
                                      product area

  Workspace                           Components should be detachable and
                                      movable across multiple monitors

  Creative Studio                     Integrated creative environment
                                      with AI and manual modes

  Live AI Creation                    Real editable AI operations, review
                                      and undo rather than simulated
                                      playback
  -----------------------------------------------------------------------

## 8.3 Proposed designs awaiting confirmation

  -----------------------------------------------------------------------
  Topic                               Proposal
  ----------------------------------- -----------------------------------
  Human--AI workforce                 One workforce environment with
                                      distinct human and agent identities

  Workforce Manager                   Central manager for human and AI
                                      workforce participants

  Work Allocation Engine              Recommend task assignment based on
                                      capability, authority, workload and
                                      context

  Agent autonomy                      Configure autonomy per action
                                      category

  Agent Sandbox                       Mandatory isolated testing before
                                      agent activation

  Agent authority                     Business controls agent
                                      responsibilities and authority;
                                      DokuAI maintains infrastructure

  Command Centre                      Central operating cockpit

  Doku Component Framework            Independent, reusable components

  Command Centre layouts              Role-specific, configurable and
                                      saveable workspaces

  Component states                    Docked, floating, detached and
                                      minimized

  Notifications                       Central, categorised notification
                                      centre

  Privacy Gateway                     Allowlist-based filtering of
                                      outgoing telemetry

  Trust Ledger                        Audit significant actions,
                                      approvals and transfers
  -----------------------------------------------------------------------

## 8.4 Open product questions

### Command Centre

-   Which components should be visible by default for each role?
-   How should users create, share and restore workspace profiles?
-   Should detached components be allowed to run independently if the
    main window closes?
-   What happens when a monitor is disconnected while components are
    detached?
-   Which notifications qualify as critical?

### Business platform

-   Which business profiles should be included in the first release?
-   Which modules are essential for the first pilot?
-   How should business-specific terminology and workflows be
    configured?
-   Which local payment and accounting integrations are commercially and
    technically viable?

### Workforce and agents

-   Which agent templates should ship first?
-   How should agent operating costs be displayed and limited?
-   Which tasks may be delegated automatically?
-   What review and appeal processes should exist for workforce
    performance information?
-   How should human task acceptance and agent task scheduling interact?

### Network and privacy

-   What exact data synchronises between branches?
-   Which records are available offline?
-   What are the conflict-resolution rules for each record type?
-   Which cloud encryption and key-management model should be adopted?
-   Which AI providers and processing routes will be supported?
-   What retention and deletion schedules apply to logs, task memory and
    business memory?

### Intelligence platform

-   Which models meet capability, licence, cost and hardware
    requirements?
-   Which tasks must run locally?
-   What are the service availability and cost targets?
-   How will model evaluation datasets be built without using
    unauthorised customer data?

### Creative Studio

-   Which document, vector, image and layout engines should be
    integrated?
-   Which file formats must be editable?
-   How should collaborative editing and version history work?
-   What are the exact requirements for live AI editing and action
    reversal?

## 8.5 Implementation questions not yet decided

The discussions have not yet selected or approved: - Final programming
language and UI framework. - Backend framework. - Database technology. -
API contracts. - Event transport and message broker. - Authentication
and identity provider. - Encryption and key-management implementation. -
Deployment topology. - Cloud vendor. - Model vendors and exact model
versions. - Pricing and licensing model. - Release plan and MVP scope.

These choices should be made after product requirements, constraints and
pilot scope are clearer.

## 8.6 Recommended next documentation work

1.  Confirm the proposed designs in this register.
2.  Define the Doku MVP and pilot scope.
3.  Write user journeys for the highest-priority business workflows.
4.  Create detailed component specifications for Command Centre and
    Workspace Studio.
5.  Produce a system context diagram and service-boundary architecture.
6.  Define core data entities and permission model.
7.  Create threat models and privacy requirements.
8.  Develop implementation specifications only after the product and
    architecture baselines are stable.


## v0.2 — Workspace and component milestone decisions

### Explicitly confirmed by the user
- Doku Workspace Studio must support completely custom workspaces combining components from different Doku divisions.
- Users must be able to create their own Doku components.
- User-created components may perform real business operations, not merely display information.

### Architecture adopted to support those decisions
- Doku Component Framework (DCF) for component identity, registry, runtime, interfaces, communication, and lifecycle.
- Doku Workspace Engine for placement, window behaviour, monitors, profiles, and sessions.
- Doku Component Builder with AI, visual, and advanced creation modes.
- Mandatory sandbox testing and controlled publication.
- Personal, business, and future published component ownership categories.
- Component access, data access, and action authority remain separate.
- Operational actions use the trusted Doku permission, policy, approval, execution, verification, and audit pipeline.

### Still open
- Runtime/package implementation and sandbox technology.
- Detailed event schema and compatibility strategy.
- Advanced scripting boundaries.
- Third-party marketplace governance.
- Offline and synchronisation behaviour for custom components.


## v0.3 — Component Builder detailed-design decisions

### Explicitly confirmed by the user
- Component Builder supports all three complexity levels: simple, interactive, and advanced.
- Doku AI remains available after publication to explain, inspect, troubleshoot, and propose component changes.
- Users should eventually be able to share custom components with other Doku businesses, enabling a future Doku Component Marketplace.

### Detailed design recorded
- Three creation modes: AI, Visual, and Advanced.
- Six Builder areas: AI Design Assistant, Component Canvas, Element Library, Data Connections, Logic & Actions, Testing & Publishing.
- Data connections are scoped and separate from action authority.
- Visual WHEN → IF → THEN rules for approachable automation.
- Mandatory isolated sandbox testing and test reports.
- Review and approval before publication, with renewed validation for material permission/action changes.
- AI-assisted post-publication changes are proposed as new versions, tested and reviewed before release.
- Starter templates for common business tools.
- Sharing never transfers source-business data, credentials, or permissions.

### Still open
- Detailed Builder UI and component element catalogue.
- Data binding, refresh, caching, and offline behaviour.
- Workflow/rule representation and event schema.
- Scripting and sandbox implementation.
- Risk-based test and publishing approval requirements.
- Sharing package and marketplace governance.
