# DOKU V1 TECHNICAL ARCHITECTURE DECISION REGISTER

Version: 1.0
Product: Doku
Company: DokuAI
Document Type: Architecture Governance and Engineering Decision Register
Status: Proposed V1 Baseline

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS + small vanilla JS), per ADR-052 and `docs/decisions/ADR-052-web-first-local-browser-client.md`. ADR-004 remains valid for the later Kivy/KivyMD desktop and mobile port target, but is superseded for the V1 primary client.

---

# 1. PURPOSE

This document consolidates the major technical and architectural decisions governing Doku Version 1.

Doku has been designed through multiple architectural and product specifications. As the project moves closer to development, these decisions must be recorded in one central location.

The purpose of this register is to:

- Establish a consistent technical direction.
- Prevent contradictory implementation decisions.
- Explain why major decisions were made.
- Record alternatives considered.
- Identify technical consequences.
- Distinguish confirmed architectural direction from assumptions.
- Identify decisions that still require practical validation.
- Provide a reference for future developers and contributors.
- Control changes to the architecture over time.

This document is not a replacement for the detailed engineering specifications.

It acts as the central index of architectural decisions and their current status.

---

# 2. DECISION MANAGEMENT PRINCIPLES

## 2.1 Architecture Decision Records

Major technical decisions should be recorded as Architecture Decision Records (ADRs).

Each decision should contain:

1. Decision ID.
2. Decision title.
3. Status.
4. Context.
5. Decision.
6. Rationale.
7. Alternatives considered.
8. Consequences.
9. Validation requirements.
10. Related documents.

## 2.2 Decision Status

Every decision must have a clear status.

| Status | Meaning |
|---|---|
| Accepted | Approved architectural direction. |
| Proposed | Recommended direction awaiting formal validation or confirmation. |
| Conditional | Accepted only if stated conditions are satisfied. |
| Under Investigation | Requires research, prototyping or comparison. |
| Deferred | Intentionally postponed. |
| Superseded | Replaced by a later decision. |
| Rejected | Considered and not selected. |

An accepted architectural direction does not automatically mean the implementation has been completed or technically proven.

## 2.3 Decision Authority

DokuAI retains authority over the platform's architecture and technical standards.

During the initial development stage, the founder acts as the principal product and architecture decision-maker.

As the engineering organisation grows, formal technical review and approval responsibilities may be delegated.

## 2.4 Changes to Accepted Decisions

An accepted decision should not be silently changed.

A change must:
- Identify the original decision.
- Explain why it needs revision.
- Identify affected systems.
- Evaluate migration requirements.
- Evaluate security and data-integrity consequences.
- Record the replacement decision.
- Update related specifications.

## 2.5 Avoiding Premature Complexity

Doku should be designed for its long-term vision but implemented according to practical V1 requirements.

Future scalability must not become an excuse to build unnecessary infrastructure before it is needed.

---

# 3. ARCHITECTURAL DIRECTION SUMMARY

The following table records the principal V1 architectural direction.

| Area | Architectural Direction |
|---|---|
| Product | One universal Doku application |
| V1 client interface | Local browser client (Django templates + HTMX + Tailwind CSS) — ADR-052 |
| Desktop/mobile port | KivyMD (paused) |
| Backend | Django |
| API | Django REST Framework |
| Architecture | Modular monolith |
| Initial deployment | Local-first, single-computer |
| Initial database | SQLite for single-computer prototype |
| Multi-user database | PostgreSQL |
| Desktop/backend communication | Versioned REST API using JSON |
| Business logic | Django domain services |
| Desktop responsibility | Presentation and user interaction |
| Component execution | Separate managed runtime |
| Component SDK | Python first |
| AI architecture | DokuAI Intelligence Platform |
| AI execution | Multiple specialised model capabilities |
| Local intelligence | Doku Local Intelligence |
| Central intelligence | Doku Prime |
| Business data ownership | Business-controlled |
| Prime data boundary | No unrestricted private business data |
| Background processing | Persistent task state and controlled workers |
| Event architecture | Database-backed outbox initially |
| Deployment | Local, cloud and hybrid architecture |
| Initial market | PNG stationery and printing business pilot |
| Development strategy | Single-computer prototype before expansion |

---

# 4. PRODUCT AND PLATFORM DECISIONS

## ADR-001 — One Universal Doku Application

Status: Accepted

### Context

Doku is intended to serve businesses across different industries and sizes.

Creating separate applications for every industry would duplicate development and create inconsistent product experiences.

### Decision

Doku will be one universal business operating environment.

Business Profiles will determine which modules, workflows and dashboards are relevant.

### Rationale

- Shared platform foundation.
- Consistent user experience.
- Reduced duplication.
- Easier long-term maintenance.
- Ability to support different industries.
- Ability to expand without creating separate editions.

### Alternatives Considered

- Separate applications for each industry.
- Separate editions sharing a common backend.
- One universal application with configurable Business Profiles.

Selected: One universal application with configurable Business Profiles.

### Consequences

The platform must support modular features, configurable workflows and role-aware interfaces.

---

## ADR-002 — Business Profiles Rather Than Industry-Locked Editions

Status: Accepted

### Context

Businesses may operate across multiple activities.

A stationery business may also provide printing, photocopying, scanning and online services.

### Decision

Business Profiles will provide recommended configurations rather than rigid product restrictions.

### Consequences

Modules can be activated or deactivated according to business needs.

---

## ADR-003 — Local-First V1 Deployment

Status: Accepted

### Context

The initial target market includes small businesses that may have unreliable internet connectivity or limited infrastructure.

### Decision

V1 will prioritise a single-computer local deployment.

Essential business operations should function without a permanent internet connection.

### Consequences

- Local database.
- Local backend.
- Local business records.
- Offline-capable workflows.
- Controlled backup and recovery.
- External AI and integrations remain optional.

---

# 5. APPLICATION AND BACKEND TECHNOLOGY DECISIONS

## ADR-004 - KivyMD for the V1 Desktop Interface

Status: Superseded in part by ADR-052 (KivyMD remains the later desktop and mobile port target)

### Context

Doku requires a Python-based desktop interface with custom workspaces and an extensible component architecture.

### Decision

KivyMD was selected as the V1 primary desktop UI framework. ADR-052 supersedes that V1 role: the primary V1 client is a local browser client, and KivyMD is the later desktop and mobile port target.

### Rationale

- Python compatibility.
- Customisable interface.
- Potential for cross-platform development.
- Integration with Python-based application services.
- Suitability for a custom application environment.

### Alternatives Considered

- PySide/PyQt.
- Tkinter.
- Electron.
- Native platform-specific interfaces.
- Web-based desktop shell.

### Consequences

The team must validate:
- Framework maturity.
- Desktop accessibility.
- Printing and peripheral integration.
- Window management.
- Multi-monitor behaviour.
- Packaging.
- Operating-system compatibility.

KivyMD selection does not remove the need for platform-specific engineering.

---

## ADR-005 — Django for the Backend

Status: Accepted

### Context

Doku requires a central business logic layer that can support desktop, web and future mobile interfaces.

### Decision

Django will provide the primary backend framework.

### Rationale

- Mature Python ecosystem.
- ORM.
- Authentication foundations.
- Administrative capabilities.
- Structured application organisation.
- API integration.
- Suitable foundations for a modular monolith.

### Consequences

Business logic must remain in backend domain services rather than being duplicated inside the desktop interface.

---

## ADR-006 — Django REST Framework for APIs

Status: Accepted

### Context

The desktop application and future clients need a consistent communication interface.

### Decision

Django REST Framework will be used for the initial REST API implementation.

### API Principles

- Versioned endpoints.
- JSON request and response formats.
- Explicit authentication.
- Server-side permission enforcement.
- Business-context validation.
- Consistent error responses.
- API documentation.
- Automated API tests.

### Consequences

The API becomes the formal boundary between Doku clients and backend business services.

---

## ADR-007 — Modular Monolith Before Microservices

Status: Accepted

### Context

Doku has many potential platform services and business domains.

Implementing them immediately as independent microservices would introduce operational complexity.

### Decision

V1 will use a modular monolith.

### Rationale

- Smaller deployment burden.
- Simpler debugging.
- Easier development for a small team.
- Shared transaction boundaries.
- Faster early development.
- Clear internal domain boundaries remain possible.

### Alternatives Considered

- Microservices from the beginning.
- Serverless architecture.
- Distributed services.
- Modular monolith.

Selected: Modular monolith.

### Consequences

Modules must maintain clear boundaries even when they share one Django deployment.

The architecture must avoid uncontrolled cross-module database access.

Microservices may be introduced later when independently scaling or deploying a service provides measurable value.

---

## ADR-008 — Django Owns Authoritative Business Logic

Status: Accepted

### Context

Desktop and future web clients must not implement separate versions of financial, inventory or permission logic.

### Decision

The Django backend is authoritative for business rules and business data changes.

### Consequences

- The desktop interface submits requests.
- The backend validates requests.
- The backend enforces permissions.
- The backend performs financial calculations.
- The backend records business transactions.
- The backend produces authoritative results.

The desktop may perform presentation calculations but cannot become the authority for financial or inventory integrity.

---

## ADR-009 — Versioned REST API as the Initial Integration Contract

Status: Accepted

### Context

Doku must support future clients and external integrations.

### Decision

The initial API will use versioned REST endpoints with JSON.

The proposed base path is:

`/api/v1/`

### Alternatives Considered

- GraphQL.
- gRPC.
- Message-based interfaces.
- REST.

Selected: REST for V1.

### Consequences

OpenAPI documentation, schema validation and API compatibility testing are required.

gRPC or other communication technologies may be introduced later when justified.

---

# 6. DATABASE AND DATA ARCHITECTURE DECISIONS

## ADR-010 — SQLite for the Single-Computer Prototype

Status: Accepted, limited to single-node use

### Context

The initial development stage must remain practical and affordable.

### Decision

SQLite will be used for the initial single-computer prototype.

### Conditions

- One local application installation.
- One local database file.
- No network-shared SQLite database.
- Controlled backup.
- Database migration testing.
- Appropriate file access protection.

### Consequences

SQLite is an initial deployment choice, not the long-term multi-user database strategy.

---

## ADR-011 — PostgreSQL for Multi-User Deployments

Status: Accepted

### Context

Future LAN, server and multi-user deployments require a more capable shared database.

### Decision

PostgreSQL will be the primary multi-user database candidate.

### Consequences

The data model and Django ORM implementation must be designed to support migration from SQLite to PostgreSQL.

Migration testing must occur before multi-user deployment.

---

## ADR-012 — Domain-Oriented Data Ownership

Status: Accepted

### Context

Doku contains multiple business domains.

Uncontrolled database access creates coupling and weakens data integrity.

### Decision

Data models should be organised around business domains.

Examples:
- Identity.
- Organisation.
- Customers.
- Products.
- Inventory.
- Sales.
- Procurement.
- Finance.
- Printing.
- Administration.
- Audit.

### Consequences

Each domain should expose approved service interfaces for operations owned by that domain.

---

## ADR-013 — UUID-Based Primary Identifiers

Status: Accepted

### Context

Doku must support future synchronisation, multiple installations and distributed business environments.

### Decision

UUIDs will be the standard identifier for major business entities.

### Consequences

- Identifiers can be generated across installations.
- Synchronisation is easier to design.
- Public API identifiers are less dependent on database sequence values.

UUIDs do not replace access controls or business isolation.

---

## ADR-014 — Financial Values Use Decimal Arithmetic

Status: Accepted

### Context

Binary floating-point arithmetic is unsuitable as the authoritative representation for monetary values.

### Decision

Financial calculations must use decimal-safe representations and explicit currency precision.

### Consequences

- No floating-point money storage.
- Explicit rounding rules.
- Historical transaction snapshots.
- Balanced accounting entries.
- Reconciliation tests.

---

## ADR-015 — Financial Records Require Controlled Correction

Status: Accepted

### Context

Financial history must remain trustworthy.

### Decision

Completed financial records should not be silently overwritten.

Corrections must use controlled adjustment, reversal or correction workflows.

### Consequences

Audit history and financial reconciliation are mandatory.

---

# 7. DESKTOP APPLICATION AND WORKSPACE DECISIONS

## ADR-016 — Desktop and Backend Are Separate Application Layers

Status: Accepted

### Decision

Doku Desktop and the Django backend will be separate application layers.

The desktop communicates with the backend through documented APIs.

### Consequences

The desktop must not directly access the authoritative database.

---

## ADR-017 — Local Django Backend for Single-Computer V1

Status: Accepted

### Context

The local-first application requires backend validation without depending on a remote server.

### Decision

The initial desktop installation will run a local Django backend.

The desktop will communicate with it through a restricted local interface.

### Security Requirements

- Bind to loopback for single-computer operation.
- Do not expose the development server publicly.
- Apply authentication and permission checks.
- Manage backend startup and shutdown.
- Protect local data and configuration.

---

## ADR-018 — Workspace Manager as a Shared Platform Capability

Status: Accepted

### Context

Doku is intended to be a configurable operating environment rather than a collection of fixed screens.

### Decision

A shared Workspace Manager will manage layouts and component presentation.

### Supported Concepts

- Docked components.
- Floating components.
- Detached components.
- Resizable components.
- Saved workspace profiles.
- Workspace restoration.
- Multiple monitors.
- Context-aware workspaces.

### Consequences

V1 will begin with a practical window and workspace foundation.

Advanced detachable-window and multi-monitor behaviour will be delivered incrementally.

---

## ADR-019 — Shared UI Component Library

Status: Accepted

### Context

Inconsistent controls increase development and maintenance costs.

### Decision

Doku will maintain a shared UI component library and design system.

### Consequences

- Reusable components.
- Consistent visual behaviour.
- Shared accessibility requirements.
- Centralised styling.
- Standardised component interfaces.

---

# 8. COMPONENT FRAMEWORK DECISIONS

## ADR-020 — Doku Component Standard

Status: Accepted

### Decision

Doku components will follow a defined Component Standard.

The standard will describe:
- Component identity.
- Manifest.
- Lifecycle.
- Permissions.
- Configuration.
- UI integration.
- Data access.
- Events.
- Workflows.
- Intelligence integration.
- Runtime requirements.

### Consequences

Components must use approved platform interfaces rather than directly accessing internal application structures.

---

## ADR-021 — Python as the First Official Component SDK

Status: Accepted

### Context

The initial application and backend ecosystem is Python-based.

### Decision

Python will be the first official Doku Component SDK.

Other languages may be supported later.

### Consequences

The SDK must be versioned and documented independently from the main application.

---

## ADR-022 — Managed Component Runtime

Status: Accepted

### Context

Third-party components must not receive unrestricted access to the main application.

### Decision

Doku will use a managed component runtime with different execution models.

Proposed models:

1. Trusted native component.
2. Isolated extension.
3. External service.

### Consequences

Third-party execution requires:
- Component identity.
- Declared permissions.
- Package verification.
- Isolation.
- Resource controls.
- Lifecycle management.
- Audit records.

A Python virtual environment alone is not an adequate security sandbox.

---

## ADR-023 — Distributed Execution Moves Tasks, Not Live Processes

Status: Accepted

### Context

Future Doku installations may distribute work between local and central infrastructure.

### Decision

Doku will distribute tasks and durable state rather than attempting to move running process memory between machines.

### Consequences

The runtime requires:
- Durable task state.
- Checkpoints.
- Leases.
- Fencing tokens.
- Retry policies.
- Idempotency.
- Failure recovery.

---

# 9. PLATFORM CORE AND INTEGRATION DECISIONS

## ADR-024 — Doku Platform Core Architecture

Status: Accepted

### Decision

The Doku Platform Core Architecture (DPCA) will define ten foundational platform services:

1. Identity Service.
2. Organisation Service.
3. Authority Service.
4. Data Service.
5. API Gateway.
6. Configuration Service.
7. Service Discovery.
8. Synchronisation Service.
9. Trust Service.
10. Deployment Service.

### Consequences

V1 may implement these as internal modules within the modular monolith.

The architectural service boundaries must remain clear.

---

## ADR-025 — Doku Platform Integration Architecture

Status: Accepted

### Decision

Doku will use formal service contracts and controlled integration mechanisms.

These include:
- REST APIs.
- Internal service interfaces.
- Domain events.
- Persistent workflows.
- Outbox pattern.
- Idempotent processing.
- Synchronisation contracts.

### Consequences

Cross-domain workflows must be traceable and recoverable.

---

## ADR-026 — Database-Backed Outbox Before a Dedicated Message Broker

Status: Accepted

### Context

Doku requires reliable event delivery but should avoid unnecessary infrastructure during V1.

### Decision

The initial implementation will use a database-backed outbox mechanism.

A dedicated broker may be introduced when operational requirements justify it.

### Consequences

The implementation must support:
- Durable event records.
- Delivery status.
- Retry handling.
- Idempotent consumers.
- Monitoring.
- Recovery.

A broker must not become a substitute for durable business transaction records.

---

## ADR-027 — Persistent Background Task State

Status: Accepted

### Decision

Long-running operations must use persistent task records.

Examples:
- Report generation.
- Import and export.
- Backup.
- AI processing.
- File analysis.
- Synchronisation.

### Consequences

Tasks must be recoverable after application restart.

In-memory queues alone are insufficient for important business operations.

---

# 10. SECURITY, PRIVACY AND TRUST DECISIONS

## ADR-028 — Server-Side Authority Enforcement

Status: Accepted

### Decision

All consequential business actions must be authorised by trusted backend services.

### Consequences

UI restrictions alone are never sufficient.

---

## ADR-029 — Business Data Isolation

Status: Accepted

### Decision

Each business's data must be isolated through explicit business context and server-side access controls.

### Consequences

Every relevant API operation must validate the active business context.

Tests must attempt unauthorised cross-business access.

---

## ADR-030 — Doku Prime Must Not Receive Private Business Data

Status: Accepted — Foundational Privacy Boundary

### Context

Doku Prime provides central intelligence and ecosystem management.

Businesses must retain control of private operational and customer information.

### Decision

Doku Prime must never receive unrestricted private customer business data.

It may receive approved technical and operational telemetry subject to privacy controls.

### Prohibited Unrestricted Transfers

Examples include:
- Customer databases.
- Transaction records.
- Financial records.
- Employee personal information.
- Private documents.
- Business backups.
- Unapproved business content.

### Consequences

Doku requires:
- Privacy Gateway.
- Data classification.
- Explicit transfer policies.
- Business isolation.
- Audit.
- Approved telemetry definitions.

This boundary applies to AI and non-AI services.

---

## ADR-031 — Privacy Gateway Controls Outbound Data

Status: Accepted

### Decision

Outbound data transfers to AI providers and external services must pass through approved privacy and permission controls.

### Consequences

The gateway must enforce:
- Data classification.
- Purpose.
- Authorisation.
- Consent where applicable.
- Data minimisation.
- Provider permissions.
- Audit records.

---

## ADR-032 — Established Cryptographic Technologies

Status: Accepted

### Decision

Doku will use established cryptographic libraries and protocols.

DokuAI will not invent its own cryptographic algorithms.

### Consequences

Key management, rotation, revocation and secure storage must be designed and tested.

---

## ADR-033 — Audit Records Are Separate from Technical Logs

Status: Accepted

### Decision

Business audit records and technical application logs are separate record categories.

### Consequences

Business actions must remain traceable without treating ordinary diagnostic logs as a substitute for audit history.

---

## ADR-034 — No Covert Employee Monitoring

Status: Accepted

### Decision

Doku must not implement covert employee monitoring.

Monitoring and tracking features must be transparent, authorised and appropriately scoped.

### Consequences

This principle applies to:
- Fleet tracking.
- Video systems.
- Employee activity.
- Device management.
- Security monitoring.

---

# 11. AI AND INTELLIGENCE ARCHITECTURE DECISIONS

## ADR-035 — DokuAI Intelligence Platform

Status: Accepted

### Decision

DokuAI will use the formal architecture name:

DokuAI Intelligence Platform (DIP).

DIP provides shared intelligence infrastructure for Doku installations and services.

### Consequences

AI model services must remain separate from ordinary business transaction logic.

---

## ADR-036 — Multiple Specialised AI Capabilities

Status: Accepted

### Context

Doku must support different kinds of intelligence tasks.

### Decision

Doku will use specialised AI capabilities rather than depending on one monolithic model for every task.

Capability categories include:
- Language.
- Vision.
- Creative.
- Speech.
- Voice.
- Document.
- Business.
- Coding.

These are capability categories and do not necessarily require eight separate models.

### Consequences

A model registry and routing system will select suitable models according to task, cost, quality and privacy requirements.

---

## ADR-037 — Doku Prime and Doku Local Intelligence

Status: Accepted

### Decision

Doku will distinguish between:

**Doku Prime**
- Central intelligence and ecosystem coordination.
- Approved operational telemetry.
- Model and provider coordination.
- Ecosystem management.

**Doku Local Intelligence**
- Local business assistance.
- Local context processing.
- Offline-capable intelligence where supported.
- Local business workflow assistance.

### Consequences

Local and central intelligence must communicate through controlled interfaces.

---

## ADR-038 — Deterministic Business Calculations

Status: Accepted

### Decision

AI must not become the authoritative calculator for financial or inventory records.

Trusted business services perform calculations.

AI may:
- Explain results.
- Identify patterns.
- Suggest actions.
- Assist with analysis.
- Prepare draft transactions.

AI must not invent authoritative figures.

---

## ADR-039 — Human Authority Over Consequential AI Actions

Status: Accepted

### Decision

AI agents must operate within explicit authority boundaries.

Consequential actions require the appropriate approval.

Examples:
- Payments.
- Refunds.
- Financial adjustments.
- Employee changes.
- Permission changes.
- External publication.
- Major procurement commitments.

### Consequences

Doku requires an Approval Manager, Permission Engine and auditable AI identity.

---

## ADR-040 — Shared Intelligence Infrastructure with Business Isolation

Status: Accepted

### Decision

DokuAI may operate shared intelligence infrastructure, provided business data and processing contexts remain appropriately isolated.

### Consequences

Shared infrastructure must not imply shared customer business context.

---

## ADR-041 — DAIS as a Future Autonomous Intelligence Architecture

Status: Accepted as Future Architecture

### Decision

The Doku Autonomous Intelligence System (DAIS) is a future architecture for controlled agent-based operations.

### Consequences

V1 will establish compatible foundations but will not attempt full autonomous business operation.

---

# 12. DEPLOYMENT AND INFRASTRUCTURE DECISIONS

## ADR-042 — Hybrid Deployment Architecture

Status: Accepted

### Decision

Doku must support three deployment models:

1. Local.
2. Cloud.
3. Hybrid.

### Consequences

The application must separate business logic from deployment-specific infrastructure.

---

## ADR-043 — Single-Computer Development Before Network Expansion

Status: Accepted

### Decision

Development will begin with a single-computer working prototype.

Networked multi-user deployment follows after essential local workflows are stable.

### Consequences

The first implementation prioritises:
- Installation.
- Local backend.
- Database.
- Core business workflows.
- Backup and recovery.
- Basic hardware integration.

---

## ADR-044 — Infrastructure Is Acquired Incrementally

Status: Accepted

### Decision

DokuAI will not acquire expensive infrastructure before technical and commercial requirements justify it.

Early AI experiments may use rented infrastructure and controlled provider services.

### Consequences

- Persistent data must be separated from temporary compute resources.
- GPU workloads should be measured.
- Costs must be monitored.
- Infrastructure expansion must be evidence-based.

---

## ADR-045 — Windows as the Initial Desktop Target

Status: Proposed — Requires Pilot Validation

### Context

The initial pilot is expected to serve a small business environment.

### Decision

Windows is the proposed first desktop target.

### Validation Required

- Actual pilot hardware.
- Operating-system versions.
- Printer and scanner compatibility.
- Packaging.
- KivyMD behaviour.
- Installation permissions.

### Consequences

The architecture should retain cross-platform seams rather than hard-code Windows assumptions into core business logic.

---

# 13. LOCALISATION AND ACCESSIBILITY DECISIONS

## ADR-046 — Universal Internationalisation Architecture

Status: Accepted

### Decision

Doku will use one internationalisation architecture with configurable regional settings.

### Consequences

Country-specific behaviour must be separated from global business logic.

---

## ADR-047 — PNG as the Initial Regional Configuration

Status: Accepted as Initial Target

### Decision

The first regional configuration will target Papua New Guinea.

### Consequences

English will be the initial interface language, with Tok Pisin identified as an important localisation priority.

Regional financial and legal settings must be verified before production claims are made.

---

## ADR-048 — Accessibility by Design

Status: Accepted

### Decision

Accessibility is a core design and engineering requirement.

### Consequences

Shared components must consider:
- Keyboard operation.
- Focus.
- Contrast.
- Text scaling.
- Screen reader compatibility.
- Accessible notifications.
- Error recovery.
- Reduced motion.

---

# 14. V1 PRODUCT SCOPE DECISIONS

## ADR-049 — Stationery and Printing as the Initial Pilot Profile

Status: Accepted

### Context

Doku's universal vision requires a practical first business environment for implementation and testing.

### Decision

The initial pilot will target a stationery and printing business.

### Consequences

V1 prioritises:
- Product catalogue.
- Inventory.
- POS.
- Customers.
- Suppliers.
- Procurement.
- Printing jobs.
- Quotations.
- Receipts.
- Basic accounting.
- Cashbook.
- Reports.
- Backup and recovery.

The platform must remain capable of supporting other profiles later.

---

## ADR-050 — Essential Business Operations Before Advanced AI

Status: Accepted

### Decision

Reliable business operations take priority over advanced AI capabilities.

### Consequences

The initial release must establish trustworthy:
- Sales.
- Inventory.
- Customer records.
- Printing workflows.
- Financial records.
- Permissions.
- Backup and recovery.

AI capabilities will be added incrementally.

---

## ADR-051 — Advanced Enterprise Features Are Deferred

Status: Accepted

### Decision

The following are not mandatory V1 release capabilities:

- Full multi-branch consolidation.
- Advanced fleet management.
- Full CCTV and video security.
- Live video communication.
- Full third-party marketplace.
- Advanced distributed runtime.
- Full DAIS autonomy.
- Advanced multi-country accounting.
- Enterprise-scale orchestration.

### Consequences

Architecture seams should be preserved, but implementation should be deferred.

---

## ADR-052 - Web-First Local Browser Client

Status: Accepted (22 December 2026)

### Context

Doku V1 was originally desktop-first with KivyMD as the primary client. During login-screen design the founder judged that Kivy was the wrong first implementation approach: browser iteration is faster, browser accessibility is stronger, and the local Django backend already exists.

### Decision

The V1 primary client is a local browser client served by the local Django backend on the same machine, built with Django templates, HTMX, Tailwind CSS and small vanilla JavaScript. The existing `/api/v1/` DRF API remains for the later desktop/mobile Kivy port. Kivy/KivyMD stays the planned desktop and mobile port target; `apps/desktop` is paused.

### Rationale

- Faster visual and interaction iteration.
- Native browser accessibility compared with KivyMD's documented limitation.
- One Python/Django process remains the local authority; no Node/SPA runtime is required.
- Same-origin sessions and CSRF avoid cross-origin complexity.
- The existing API and business services are reused without duplicating rules.

### Alternatives Considered

- Keep KivyMD as the V1 primary client (rejected as the starting point).
- React/Vite SPA against DRF (rejected for V1 due to build and complexity).
- Hosted web application (rejected; conflicts with local-first V1).

### Consequences

- `apps/web/` becomes the primary presentation layer; login (Harbour direction) is the first screen.
- Active documentation and repository structure are updated; historical v0.x docs remain archived.
- The Kivy port is a later implementation against `/api/v1/`, not an automatic translation.

### Related Documents

- `docs/decisions/ADR-052-web-first-local-browser-client.md`
- `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`
- `docs/architecture/FOLDER_STRUCTURE_BLUEPRINT.md`

---

# 15. DECISIONS REQUIRING TECHNICAL VALIDATION

The following matters have an architectural direction but require practical research, prototyping or testing.

| ID | Area | Validation Required | Priority |
|---|---|---|---|
| VAL-001 | KivyMD | Desktop stability and long-term framework suitability | High |
| VAL-002 | Packaging | Reliable desktop and backend packaging | High |
| VAL-003 | Printing | Printer discovery, drivers and spooler integration | High |
| VAL-004 | Scanning | Scanner hardware and software integration | Medium |
| VAL-005 | Accessibility | Screen reader compatibility | High |
| VAL-006 | Multi-monitor | Detached component behaviour | Medium |
| VAL-007 | SQLite to PostgreSQL | Migration and compatibility | High |
| VAL-008 | Offline sync | Conflict handling and recovery | High |
| VAL-009 | Component sandbox | Practical OS-level isolation | High |
| VAL-010 | Background tasks | Durable execution and restart recovery | High |
| VAL-011 | AI providers | Cost, quality, privacy and availability | High |
| VAL-012 | Local AI | Hardware requirements and model performance | Medium |
| VAL-013 | PNG payments | Available providers and merchant requirements | High |
| VAL-014 | PNG tax | Current legal and tax verification | High |
| VAL-015 | Windows deployment | Pilot hardware and OS compatibility | High |
| VAL-016 | Backup | Reliable backup and restore process | High |
| VAL-017 | Security | Threat modelling and penetration testing | High |
| VAL-018 | Multi-user LAN | Authentication, concurrency and database deployment | Medium |
| VAL-019 | Document rendering | PDF generation and font compatibility | Medium |
| VAL-020 | Cross-platform support | Linux and macOS feasibility | Medium |

These validation items must be converted into engineering tasks and evidence before the affected capabilities are treated as production-ready.

---

# 16. REJECTED OR DEFERRED ARCHITECTURAL APPROACHES

The following approaches should not be adopted for V1 without a new decision record.

| Approach | Decision | Reason |
|---|---|---|
| Separate application for every industry | Rejected | Duplicates platform capabilities |
| Microservices from day one | Rejected for V1 | Excessive operational complexity |
| Network-shared SQLite | Rejected | Unsuitable shared database architecture |
| Desktop-only business logic | Rejected | Weakens consistency and authority |
| Direct desktop database access | Rejected | Bypasses backend boundaries |
| AI as financial authority | Rejected | Financial integrity risk |
| Unrestricted third-party Python execution | Rejected | Security risk |
| Python virtualenv as a security sandbox | Rejected | Does not provide sufficient isolation |
| Prime access to unrestricted private business data | Rejected | Violates privacy boundary |
| Custom cryptographic algorithms | Rejected | Unnecessary security risk |
| Full autonomous AI in V1 | Deferred | Requires mature governance and testing |
| Full enterprise infrastructure before pilot | Deferred | Unjustified cost and complexity |
| Automatic legal compliance claims | Rejected | Requires jurisdiction-specific verification |

---

# 17. ARCHITECTURAL DEPENDENCIES

The following dependency relationships should guide implementation.

## 17.1 Platform Foundation

Identity, Organisation, Authority and Data services underpin the business modules.

## 17.2 Business Operations

Products, Inventory, Customers, Sales and Finance depend on the platform foundation.

## 17.3 Printing Operations

Printing jobs depend on:
- Customers.
- Orders.
- Products and services.
- Pricing.
- Payments.
- File handling.
- Device integration.

## 17.4 AI Integration

AI depends on:
- Identity.
- Authority.
- Privacy Gateway.
- Data classification.
- Workflow orchestration.
- Audit.
- Model routing.

## 17.5 Component Runtime

Components depend on:
- Identity.
- Permissions.
- Component manifests.
- SDK.
- Runtime management.
- API contracts.
- Trust and package verification.

## 17.6 Deployment

Deployment depends on:
- Build and packaging.
- Database migrations.
- Configuration.
- Backup.
- Update management.
- Recovery.
- Diagnostics.

---

# 18. ARCHITECTURE CHANGE CONTROL

## 18.1 When a New Decision Is Required

A new ADR should be created when a change affects:

- Core technology.
- Database architecture.
- API contracts.
- Security boundaries.
- Privacy boundaries.
- Component execution.
- Deployment architecture.
- Financial integrity.
- Data ownership.
- AI authority.
- Cross-platform compatibility.

Small implementation details do not require a formal ADR unless they create wider architectural consequences.

## 18.2 Change Proposal

A proposed architectural change should include:

1. Problem statement.
2. Existing decision.
3. Proposed change.
4. Reason for change.
5. Alternatives.
6. Security implications.
7. Privacy implications.
8. Performance implications.
9. Cost implications.
10. Migration requirements.
11. Testing requirements.

## 18.3 Decision Review

Before accepting a significant change, DokuAI should assess:

- Does it solve a real problem?
- Does it increase unnecessary complexity?
- Does it introduce vendor lock-in?
- Does it affect business data?
- Does it weaken security?
- Does it affect offline operation?
- Does it create migration costs?
- Does it conflict with the universal Doku vision?

## 18.4 Superseded Decisions

Superseded decisions must remain in the register for historical traceability.

They should not be deleted simply because the architecture has changed.

---

# 19. MASTER DECISION REGISTER

The following table provides a consolidated index.

| ID | Decision | Status |
|---|---|---|
| ADR-001 | One Universal Doku Application | Accepted |
| ADR-002 | Configurable Business Profiles | Accepted |
| ADR-003 | Local-First V1 Deployment | Accepted |
| ADR-004 | KivyMD Desktop Interface (later desktop/mobile port) | Superseded in part by ADR-052 for the V1 primary client; validation required for the port |
| ADR-005 | Django Backend | Accepted |
| ADR-006 | Django REST Framework | Accepted |
| ADR-007 | Modular Monolith | Accepted |
| ADR-008 | Django Owns Business Logic | Accepted |
| ADR-009 | Versioned REST API | Accepted |
| ADR-010 | SQLite Single-Computer Prototype | Accepted |
| ADR-011 | PostgreSQL Multi-User Deployment | Accepted |
| ADR-012 | Domain-Oriented Data Ownership | Accepted |
| ADR-013 | UUID Primary Identifiers | Accepted |
| ADR-014 | Decimal Financial Arithmetic | Accepted |
| ADR-015 | Controlled Financial Corrections | Accepted |
| ADR-016 | Separate Desktop and Backend Layers | Accepted |
| ADR-017 | Local Django Backend | Accepted |
| ADR-018 | Shared Workspace Manager | Accepted |
| ADR-019 | Shared UI Component Library | Accepted |
| ADR-020 | Doku Component Standard | Accepted |
| ADR-021 | Python First Component SDK | Accepted |
| ADR-022 | Managed Component Runtime | Accepted |
| ADR-023 | Distribute Tasks, Not Live Processes | Accepted |
| ADR-024 | Doku Platform Core Architecture | Accepted |
| ADR-025 | Doku Platform Integration Architecture | Accepted |
| ADR-026 | Database-Backed Outbox Initially | Accepted |
| ADR-027 | Persistent Background Task State | Accepted |
| ADR-028 | Server-Side Authority Enforcement | Accepted |
| ADR-029 | Business Data Isolation | Accepted |
| ADR-030 | Prime Privacy Boundary | Accepted |
| ADR-031 | Privacy Gateway | Accepted |
| ADR-032 | Established Cryptography | Accepted |
| ADR-033 | Separate Audit and Technical Logs | Accepted |
| ADR-034 | No Covert Employee Monitoring | Accepted |
| ADR-035 | DokuAI Intelligence Platform | Accepted |
| ADR-036 | Specialised AI Capabilities | Accepted |
| ADR-037 | Prime and Local Intelligence | Accepted |
| ADR-038 | Deterministic Business Calculations | Accepted |
| ADR-039 | Human Authority Over Consequential AI Actions | Accepted |
| ADR-040 | Shared Intelligence with Business Isolation | Accepted |
| ADR-041 | DAIS Future Architecture | Accepted |
| ADR-042 | Hybrid Deployment Architecture | Accepted |
| ADR-043 | Single-Computer Development First | Accepted |
| ADR-044 | Incremental Infrastructure Acquisition | Accepted |
| ADR-045 | Windows Initial Desktop Target | Proposed |
| ADR-046 | Universal Internationalisation | Accepted |
| ADR-047 | PNG Initial Regional Configuration | Accepted |
| ADR-048 | Accessibility by Design | Accepted |
| ADR-049 | Stationery and Printing Pilot | Accepted |
| ADR-050 | Essential Operations Before Advanced AI | Accepted |
| ADR-051 | Advanced Enterprise Features Deferred | Accepted |
| ADR-052 | Web-First Local Browser Client | Accepted (22 Dec 2026) |

---

# 20. FINAL ARCHITECTURAL GOVERNANCE PRINCIPLES

The following principles govern future Doku engineering decisions.

1. Build one universal platform.
2. Preserve clear module boundaries.
3. Implement only what the current release requires.
4. Keep business logic in trusted backend services.
5. Protect business data ownership.
6. Preserve the Doku Prime privacy boundary.
7. Use deterministic calculations for financial and inventory records.
8. Make important workflows recoverable.
9. Design components around managed interfaces.
10. Keep third-party execution isolated.
11. Require explicit authority for consequential AI actions.
12. Support local-first operation.
13. Avoid premature infrastructure complexity.
14. Make regional behaviour configurable.
15. Treat accessibility as a core requirement.
16. Record significant architectural changes.
17. Validate assumptions through working prototypes and tests.
18. Keep future expansion possible without implementing every future capability in V1.

---

# 21. CONCLUSION

This register establishes the current technical direction for Doku V1.

It consolidates the architectural choices made across the platform, desktop application, backend, database, component framework, AI infrastructure, security, deployment, localisation and accessibility specifications.

The purpose is to provide engineering consistency.

A developer should be able to consult this document and understand not only which technologies Doku intends to use, but also why those choices were made and which assumptions still require testing.

The architecture must remain ambitious enough to support the long-term Doku vision while practical enough to build, test, deploy and maintain with the resources available during the initial development stage.

The guiding principle is:

Design for the future, validate in the present, and implement in the right order.