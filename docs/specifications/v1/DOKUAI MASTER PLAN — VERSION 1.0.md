# DOKUAI MASTER PLAN

**Document Version:** 1.0
**Product:** Doku
**Company:** DokuAI
**Document Type:** Master Product and Technology Blueprint
**Status:** Foundational Planning Baseline

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# TABLE OF CONTENTS

1. Executive Summary
2. Company and Product Identity
3. Vision, Mission and Strategic Objectives
4. The Problem Doku Solves
5. Doku Product Philosophy
6. Doku Ecosystem Overview
7. Product Architecture
8. Doku Business Operating Environment
9. Core Business Capabilities
10. Doku Creative and Productivity Environment
11. Doku System Management
12. Doku Workspace Environment
13. Doku Intelligence Architecture
14. Doku Autonomous Intelligence System
15. Doku Component Ecosystem
16. Doku Platform Core Services
17. Doku Platform Integration Architecture
18. Security, Privacy and Governance
19. User Experience and Interface Architecture
20. Business Profiles and Organisational Scalability
21. Deployment and Infrastructure Strategy
22. Technology Strategy
23. Data Architecture
24. Integration and External Services
25. Product Development Strategy
26. Version 1 Product Strategy
27. Long-Term Product Roadmap
28. Business and Commercial Strategy
29. Market Entry Strategy
30. DokuAI Operations and Organisation
31. Quality Assurance and Product Governance
32. Major Risks and Mitigation
33. Strategic Principles and Non-Negotiable Decisions
34. Success Measures
35. Implementation Priorities
36. Conclusion

---

# 1. EXECUTIVE SUMMARY

Doku is an intelligent business operating environment developed by DokuAI.

Its purpose is to bring together business management, daily operations, financial administration, creative production, document management, communication, device management and artificial intelligence within one integrated platform.

Doku is not intended to be another conventional business management application.

It is designed to become a universal operating environment through which individuals and organisations can manage their work, coordinate employees, operate business processes, create content, understand business performance and use artificial intelligence to improve productivity.

Doku will serve businesses of different industries and sizes through one configurable application.

Its architecture will support:

- Small businesses.
- Medium-sized businesses.
- Retail businesses.
- Wholesale businesses.
- Printing and stationery businesses.
- Restaurants.
- Supermarkets.
- Hardware and building-material businesses.
- Clothing retailers.
- Service providers.
- Multi-branch organisations.
- Larger enterprises.

Rather than developing separate applications for each industry, Doku will use configurable Business Profiles, modules, workflows, permissions and dashboards.

The platform will be local-first, cloud-capable and hybrid-ready.

A business should be able to operate Doku on one computer, expand to a local network, establish multiple branches and eventually use approved cloud services without replacing its entire operating environment.

DokuAI will develop and maintain the broader Doku ecosystem, including Doku Prime, the DokuAI Intelligence Platform, component infrastructure and future ecosystem services.

The central strategic objective is:

**Build one intelligent, extensible and scalable business operating environment that makes sophisticated business technology accessible to businesses of all sizes.**

---

# 2. COMPANY AND PRODUCT IDENTITY

## 2.1 Company

Company Name: DokuAI

DokuAI is responsible for designing, developing, maintaining and commercially operating the Doku ecosystem.

Its responsibilities include:

- Product research.
- Software development.
- Platform architecture.
- AI infrastructure.
- Component ecosystem governance.
- Security and privacy.
- Product distribution.
- Technical support.
- Commercial partnerships.
- Product expansion.

## 2.2 Product

Product Name: Doku

Doku is the primary business operating environment.

It is the software platform through which businesses and individuals access Doku capabilities.

## 2.3 Supporting Ecosystem

The Doku ecosystem includes:

| Product or System | Purpose |
|---|---|
| Doku | Main business operating environment |
| Doku Prime | Central DokuAI ecosystem and platform intelligence |
| Doku Local Intelligence | Local AI assistance and processing |
| DokuAI Intelligence Platform (DIP) | Shared AI infrastructure and model orchestration |
| Doku Autonomous Intelligence System (DAIS) | Governed AI agent coordination |
| Doku Component Runtime | Component execution and lifecycle management |
| Doku Component SDK | Development framework for Doku components |
| Doku Agent Studio | Creation and management of AI agents |
| Doku Creative Studio | Document and creative production |
| Doku Presence Studio | Business website creation and management |
| Doku Workspace Manager | Management of the Doku working environment |
| Doku Security Centre | Security monitoring and management |
| Doku Network | Controlled communication between Doku installations |

These systems form one ecosystem but retain clearly defined responsibilities.

---

# 3. VISION, MISSION AND STRATEGIC OBJECTIVES

## 3.1 Vision

To create an intelligent operating environment that empowers businesses and individuals to manage, create, communicate and grow through accessible technology.

## 3.2 Mission

To simplify complex business operations by integrating business management, creative productivity, automation and artificial intelligence into one configurable platform.

## 3.3 Strategic Objectives

1. Make professional business management accessible to small businesses.
2. Reduce dependence on manual and disconnected business processes.
3. Integrate business operations within one environment.
4. Make AI useful in practical everyday business activities.
5. Support businesses as they grow.
6. Enable local-first and cloud-assisted operation.
7. Build an extensible component ecosystem.
8. Protect business data and ownership.
9. Provide a foundation for future intelligent business automation.
10. Establish DokuAI as a sustainable software company.

## 3.4 Long-Term Ambition

Doku should evolve from a business application into an intelligent business operating ecosystem.

The platform should eventually coordinate business operations, human employees, AI agents, connected devices, external services and organisational workflows.

This ambition must be pursued incrementally.

---

# 4. THE PROBLEM DOKU SOLVES

## 4.1 Fragmented Business Management

Many businesses manage different activities through separate tools.

For example:

- Sales in one application.
- Inventory in spreadsheets.
- Expenses in exercise books.
- Customer information in notebooks.
- Printing jobs through paper records.
- Marketing through social media.
- Employee tasks through verbal instructions.

These disconnected systems create duplicated work and inconsistent records.

Doku addresses this through integrated business services.

## 4.2 Limited Access to Business Intelligence

Business owners may struggle to understand:

- Actual profitability.
- Daily cash position.
- Customer debts.
- Stock movement.
- Operating costs.
- Employee workload.
- Business performance.

Doku should make business information easier to understand through dashboards, reports and contextual explanations.

## 4.3 Limited Digital Infrastructure

Some businesses have limited internet connectivity, technical support or access to specialised software.

Doku must support practical local deployment and essential offline operations.

## 4.4 Limited Access to Creative Technology

Businesses frequently need:

- Posters.
- Flyers.
- Business cards.
- Reports.
- Letters.
- Quotations.
- Presentations.
- Advertising materials.
- Customer documents.

Doku Creative Studio should make these capabilities accessible without requiring several disconnected professional applications.

## 4.5 Limited Automation

Many repetitive tasks still depend on manual effort.

Doku should progressively automate appropriate tasks while preserving human authority and accountability.

---

# 5. DOKU PRODUCT PHILOSOPHY

Doku is built around the following principles.

## 5.1 One Universal Application

Doku is one configurable application, not a collection of unrelated industry editions.

## 5.2 Modular Capabilities

Businesses activate the modules they need.

Modules should be extensible and reusable.

## 5.3 Business-Centred Design

The platform should reflect how businesses actually operate rather than forcing every business into an inflexible workflow.

## 5.4 Progressive Complexity

A small business should not be overwhelmed by enterprise-level functionality.

Advanced capabilities become available when required.

## 5.5 Local-First Operation

Essential operations must not depend on permanent internet connectivity.

## 5.6 Human-Controlled Intelligence

AI should assist, explain, recommend and coordinate.

Consequential actions remain subject to business authority and approval.

## 5.7 Data Ownership

Businesses retain ownership and control of their private information.

## 5.8 Extensibility

The architecture must accommodate future capabilities without requiring a complete redesign.

---

# 6. DOKU ECOSYSTEM OVERVIEW

The Doku ecosystem has several major divisions.

## 6.1 Doku Business Environment

Responsible for daily business operations and management.

## 6.2 Doku Creative Environment

Responsible for document creation, graphic design and creative production.

## 6.3 Doku System Environment

Responsible for files, devices, peripherals and local system management.

## 6.4 Doku Intelligence Environment

Responsible for AI assistance, intelligence services, automation and agents.

## 6.5 Doku Platform Environment

Responsible for identity, organisation, permissions, data, configuration, integration and deployment.

## 6.6 Doku Network Environment

Responsible for secure communication between Doku installations and authorised services.

These divisions operate through shared platform foundations.

---

# 7. PRODUCT ARCHITECTURE

Doku follows a layered architecture.

## 7.1 Client Layer

Provides user interfaces.

Initial client:
- KivyMD desktop application.

Future clients:
- Web application.
- Mobile companion.

## 7.2 Application Layer

Contains business and platform functionality.

Examples:
- POS.
- Inventory.
- Finance.
- Orders.
- Customer Management.
- Procurement.
- Administration.
- Creative Studio.

## 7.3 Platform Services Layer

Provides shared foundational services.

Examples:
- Identity.
- Organisation.
- Authority.
- Data.
- Configuration.
- Trust.
- Deployment.
- Synchronisation.

## 7.4 Integration Layer

Provides:

- APIs.
- Events.
- Workflows.
- Component communication.
- External integrations.
- Distributed execution.

## 7.5 Intelligence Layer

Provides:

- Doku Local Intelligence.
- DIP.
- DAIS.
- Model orchestration.
- AI tools.
- Agent execution.

## 7.6 Infrastructure Layer

Provides:

- Local services.
- Databases.
- File storage.
- Cloud infrastructure.
- Background workers.
- Monitoring.
- Backup.
- Recovery.

---

# 8. DOKU BUSINESS OPERATING ENVIRONMENT

The business environment is the central part of Doku.

It provides the functionality required to establish, operate, manage and grow a business.

## 8.1 Business Lifecycle

Doku supports the following lifecycle:

1. Business Discovery and Planning.
2. Business Establishment and Registration.
3. Business Activation and Configuration.
4. Organisation and Workforce Establishment.
5. Products, Services and Resources Setup.
6. Daily Business Operations.
7. Customer Acquisition and Marketing.
8. Sales Fulfilment and Service Delivery.
9. Financial and Administrative Management.
10. Business Intelligence and Improvement.
11. Business Growth and Expansion.
12. Multi-Branch and Enterprise Management.

## 8.2 Business Command Centre

The Command Centre provides business-wide visibility.

It includes:

- Business identity and context.
- Performance.
- Operational overview.
- Workforce overview.
- Pending approvals.
- Doku Intelligence Briefing.
- Notifications and system health.

Its three primary perspectives are:

- Overview.
- Performance.
- Attention.

## 8.3 Business Operations Centre

The Operations Centre coordinates daily work.

It manages:

- Orders.
- Customer service.
- Production.
- Inventory.
- Procurement.
- Workforce.
- Logistics.
- Equipment.
- Operational tasks.

The Command Centre provides management visibility.

The Operations Centre supports execution.

---

# 9. CORE BUSINESS CAPABILITIES

The following capabilities form Doku's business functionality.

## 9.1 Point of Sale

Responsibilities:

- Product lookup.
- Barcode support.
- Sales.
- Discounts.
- Payment recording.
- Receipts.
- Returns.
- Refunds.
- Cash register.
- Shift management.
- End-of-day reconciliation.

POS transactions integrate with inventory, finance and customer records.

## 9.2 Inventory Management

Responsibilities:

- Product catalogue.
- Stock levels.
- Stock receiving.
- Stock movement.
- Stocktaking.
- Adjustments.
- Reordering.
- Suppliers.
- Stock valuation.
- Warehouse management.
- Inventory intelligence.

## 9.3 Finance and Accounting

Responsibilities:

- General ledger.
- Chart of accounts.
- Double-entry accounting.
- Sales.
- Expenses.
- Cashbook.
- Accounts receivable.
- Accounts payable.
- Cash flow.
- Reconciliation.
- Financial statements.
- Budgets.
- Forecasts.

Financial calculations must be deterministic.

AI explains financial information but does not invent figures.

## 9.4 Customer Relationship Management

Responsibilities:

- Customer profiles.
- Customer history.
- Orders.
- Credit accounts.
- Outstanding balances.
- Customer communication.
- Feedback.
- Loyalty.
- Customer segmentation.

## 9.5 Procurement and Supplier Management

Responsibilities:

- Supplier records.
- Purchase requests.
- Quotations.
- Purchase orders.
- Goods received.
- Supplier invoices.
- Payment tracking.
- Supplier performance.

## 9.6 Order Management

One unified order foundation supports:

- Retail orders.
- Wholesale orders.
- Printing jobs.
- Online orders.
- Service orders.
- Restaurant orders.
- Future appointment-based services.

## 9.7 Business Administration

Responsibilities:

- Tasks.
- Checklists.
- Employee responsibilities.
- Notices.
- Calendar.
- Reminders.
- Attendance foundations.
- Business records.
- Administrative workflows.

## 9.8 Marketing Intelligence

Responsibilities:

- Business branding.
- Online presence.
- Website creation.
- Marketing content.
- Campaign planning.
- Advertising integrations.
- Customer engagement.
- Marketing analytics.

Doku Presence Studio provides guided website creation and management.

Businesses retain ownership and portability of their websites, domains and content.

## 9.9 Business Intelligence

Responsibilities:

- Performance analysis.
- KPI management.
- Trend analysis.
- Business health.
- Forecasting.
- Risk intelligence.
- Opportunity identification.
- Report generation.
- Scenario analysis.

All insights must disclose relevant evidence, assumptions and uncertainty.

## 9.10 Fleet and Logistics

Optional capability family:

- Fleet management.
- Vehicle records.
- Vehicle tracking.
- Delivery management.
- Route planning.
- Driver assignments.
- Maintenance.
- Logistics intelligence.

## 9.11 Security and Communication

Future capabilities include:

- Doku Communication Centre.
- Live video meetings.
- Security Centre.
- CCTV/NVR integration.
- Security alerts.
- Incident management.
- Security personnel coordination.

These capabilities require strict privacy, access and retention controls.

## 9.12 Additional Business Capabilities

Doku's longer-term capability catalogue includes:

- Legal and Compliance Management.
- E-commerce.
- Customer Support.
- Project and Contract Management.
- Risk and Business Continuity.
- Data Import and Migration.
- Data Export and Portability.
- Backup and Disaster Recovery.
- Training and Learning Centre.
- Multi-Currency and Localisation.
- Document and Records Management.
- Resource Management.
- Business Knowledge Centre.
- Business Growth Advisor.

These capabilities are part of the long-term architecture, not all Version 1 deliverables.

---

# 10. DOKU CREATIVE AND PRODUCTIVITY ENVIRONMENT

## 10.1 Creative Studio

Doku Creative Studio provides a unified creative environment.

Its capabilities include:

- Document creation.
- Document editing.
- Graphic design.
- Image creation.
- Image editing.
- Vector design.
- Presentation creation.
- PDF production.
- Publishing.
- Creative templates.
- Business branding.

## 10.2 AI Creation Mode

AI leads the creative process.

The user can observe, guide, pause, stop, resume, accept or reject changes.

## 10.3 Manual Creative Mode

The user leads the creative process.

AI assists with selected tasks.

## 10.4 Live AI Creation

AI performs genuine editable operations within the workspace.

A visual animation that merely pretends to show AI working is not acceptable.

## 10.5 AI Action Timeline

Records creative actions and supports review, undo and redo where possible.

## 10.6 Unified Creative Workspace

Creative engines operate behind one consistent Doku interface.

Users should not feel they are constantly switching between unrelated applications.

## 10.7 Detachable Components

Creative components may be moved, resized, detached and displayed across multiple monitors where supported.

---

# 11. DOKU SYSTEM MANAGEMENT

## 11.1 System Guardian

System Guardian is responsible for intelligent local system management.

## 11.2 File Management

Capabilities include:

- File search.
- File classification.
- Folder organisation.
- Duplicate detection.
- Storage analysis.
- File previews.
- Rename recommendations.
- Safe cleanup recommendations.

Destructive actions require approval.

## 11.3 Device Management

Manage:

- Printers.
- Scanners.
- External storage.
- Connected peripherals.
- Supported system devices.

## 11.4 External Drive Security

External devices are treated as untrusted.

Doku should inspect files before opening or executing them.

Autorun must be disabled where supported.

## 11.5 Security Integration

Doku should integrate established security engines rather than claiming to build a complete antivirus system from scratch.

---

# 12. DOKU WORKSPACE ENVIRONMENT

## 12.1 Workspace Manager

Doku Workspace Manager controls the user's working environment.

## 12.2 Component Display

Supported states:

- Docked.
- Floating.
- Detached.
- Minimized.

## 12.3 Layouts

Supported layouts:

- Single.
- Split.
- Grid.
- Tabbed.
- Freeform.

## 12.4 Workspace Profiles

Examples:

- Business Management.
- Document Production.
- Graphic Design.
- POS.
- Finance.
- Inventory.
- Administration.

## 12.5 Personalisation

Users may save personal, departmental and organisation-wide workspace profiles.

Sharing a workspace must not grant additional data permissions.

---

# 13. DOKU INTELLIGENCE ARCHITECTURE

## 13.1 Doku Local Intelligence

Doku Local Intelligence provides assistance within individual business installations.

It should handle appropriate local tasks and support operation when internet connectivity is unavailable.

## 13.2 Doku Prime

Doku Prime is the central DokuAI ecosystem and platform intelligence environment.

It manages approved ecosystem-level responsibilities.

Doku Prime must not receive unrestricted access to private customer business data.

## 13.3 DokuAI Intelligence Platform

DIP provides shared AI infrastructure.

Its responsibilities include:

- Model Registry.
- Model Router.
- Model Serving Engine.
- AI Workflow Engine.
- GPU Resource Management.
- Evaluation Centre.
- Monitoring.
- Usage Management.
- Intelligence Gateway.
- Privacy Gateway.

## 13.4 Specialised AI Capabilities

DIP supports functional AI categories:

- Language AI.
- Vision AI.
- Creative AI.
- Speech AI.
- Voice AI.
- Document AI.
- Business AI.
- Coding AI.

These are capability categories, not necessarily separate models.

## 13.5 Multiple Model Strategy

Doku will use multiple specialised models and providers where appropriate.

Models must be evaluated for:

- Quality.
- Cost.
- Licence.
- Security.
- Privacy.
- Hardware requirements.
- Performance.
- Reliability.

The architecture must permit model replacement.

## 13.6 AI Infrastructure Development

Stage 1:
- Persistent application infrastructure.
- Model registry foundations.
- Controlled external model access.
- Rented GPU capacity for experiments.

Stage 2:
- Separated inference infrastructure.
- GPU scheduling.
- Model isolation.
- Cost benchmarking.

Stage 3:
- Production-scale model serving.
- Multiple inference nodes.
- Load balancing.
- Redundancy.

---

# 14. DOKU AUTONOMOUS INTELLIGENCE SYSTEM

## 14.1 Purpose

DAIS coordinates specialised AI agents to assist with business operations.

## 14.2 Agent Categories

Potential agents include:

- Business Manager Agent.
- Finance Agent.
- Inventory Agent.
- Sales Agent.
- Procurement Agent.
- Customer Service Agent.
- Employee Coordination Agent.
- Marketing Agent.
- Creative Agent.
- Device Management Agent.
- Security Agent.
- Administration Agent.

## 14.3 Human-Controlled Autonomy

Autonomy levels range from 0 to 4.

The level is configurable by action category.

Higher autonomy does not remove business accountability.

## 14.4 Agent Governance

Every agent must have:

- Identity.
- Defined responsibilities.
- Permissions.
- Limits.
- Context.
- Activity history.
- Approval requirements.

Agents cannot grant themselves additional permissions.

## 14.5 Consequential Actions

Financial commitments, sensitive data access, publication, permission changes and other consequential actions require appropriate authority.

AI agents cannot approve their own restricted actions.

## 14.6 Agent Studio

Doku Agent Studio provides:

- Agent Builder.
- Agent Library.
- Agent Control Centre.
- Testing.
- Approval.
- Activation.
- Monitoring.
- Version management.

---

# 15. DOKU COMPONENT ECOSYSTEM

## 15.1 Component Architecture

Doku uses a formal Doku Component Standard.

Components are modular functional units that extend the platform.

## 15.2 Component Execution Types

1. Native trusted components.
2. Isolated extension components.
3. External service components.

## 15.3 Doku Component SDK

The SDK provides official development interfaces.

Python is the first official SDK language.

Additional languages may be supported later.

## 15.4 Component Marketplace

The future marketplace allows approved developers to publish components.

DokuAI governs:

- Security review.
- Package integrity.
- Marketplace approval.
- Version compatibility.
- Component suspension.
- Appeals and review.

Developers retain ownership of their original intellectual property.

Businesses retain access to their own records if a component is suspended or its licence expires.

## 15.5 Component Security

Third-party components must be isolated.

A Python virtual environment alone is not a security sandbox.

The runtime must enforce appropriate operating-system-level restrictions.

---

# 16. DOKU PLATFORM CORE SERVICES

Doku depends on ten foundational platform services.

| ID | Service | Responsibility |
|---|---|---|
| PC-01 | Identity Service | Users and system identities |
| PC-02 | Organisation Service | Organisational structure |
| PC-03 | Authority Service | Permissions and approvals |
| PC-04 | Data Service | Data access and ownership boundaries |
| PC-05 | API Gateway | Application interfaces |
| PC-06 | Configuration Service | Settings and policies |
| PC-07 | Service Discovery | Service registration and discovery |
| PC-08 | Synchronisation Service | Data and state synchronisation |
| PC-09 | Trust Service | Trust and audit |
| PC-10 | Deployment Service | Deployment and lifecycle management |

These services form the foundation of the Doku ecosystem.

---

# 17. DOKU PLATFORM INTEGRATION ARCHITECTURE

The platform uses formal service contracts.

## 17.1 Integration Mechanisms

- REST APIs.
- Events.
- Workflows.
- Component communication.
- Synchronisation.
- External service adapters.

## 17.2 Event Architecture

Events communicate important state changes.

The initial architecture uses a database-backed transactional outbox.

## 17.3 Workflow Architecture

Long-running business processes use durable workflow state.

## 17.4 Failure Handling

Support:

- Idempotency.
- Retry.
- Checkpointing.
- Recovery.
- Compensating actions.
- Conflict resolution.

## 17.5 Distributed Execution

Doku distributes tasks rather than attempting to move live process memory between computers.

---

# 18. SECURITY, PRIVACY AND GOVERNANCE

Security is a foundational part of Doku.

## 18.1 Security Principles

- Security by Design.
- Privacy by Design.
- Least Privilege.
- Zero Trust.
- Business Data Ownership.
- Isolation.
- Transparency.
- Human Accountability.
- Secure Recovery.
- Data Portability.
- Continuous Protection.
- Defence in Depth.

## 18.2 Business Data Isolation

Shared infrastructure must preserve business-level isolation.

## 18.3 Prime Privacy Boundary

Doku Prime must not receive unrestricted private business data.

## 18.4 Privacy Gateway

Approved transfers to AI providers and external services pass through privacy controls.

## 18.5 Encryption

Use established cryptographic systems and managed key lifecycles.

## 18.6 Audit

Significant actions must be traceable.

## 18.7 Doku Trust Ledger

Provides a tamper-resistant audit architecture with local records and controlled synchronisation.

## 18.8 Backup and Recovery

Backups must be encrypted, verified and restorable.

Recovery Point Objectives and Recovery Time Objectives must be defined for each deployment tier.

## 18.9 Employee Privacy

Doku must not provide covert employee monitoring or hidden surveillance.

CCTV and tracking capabilities must be transparent, authorised and auditable.

## 18.10 Regulatory Compliance

Applicable laws must be verified for each target country.

PNG-specific accounting, taxation, data protection and business requirements require local research and professional review.

---

# 19. USER EXPERIENCE AND INTERFACE ARCHITECTURE

## 19.1 Doku Global Interface Framework

DGIF establishes consistent interface rules.

## 19.2 Global Application Shell

Five principal regions:

1. Navigation Panel.
2. Command Bar.
3. Main Workspace.
4. Notification and Activity Centre.
5. Doku Assistant.

## 19.3 Command Centre

Provides business-wide visibility and management.

## 19.4 Operations Centre

Coordinates daily business work.

## 19.5 Specialised Workspaces

Include:

- Creative Studio.
- Finance Centre.
- Inventory Centre.
- Business Intelligence Centre.
- Agent Studio.
- Security Centre.
- Marketing Centre.
- Procurement Centre.
- Customer Centre.
- Fleet and Logistics Centre.
- Administration Centre.

## 19.6 Accessibility

Doku should support:

- Scalable layouts.
- Readable typography.
- Keyboard navigation.
- Clear status indicators.
- Localisation.
- Configurable presentation.

---

# 20. BUSINESS PROFILES AND ORGANISATIONAL SCALABILITY

## 20.1 Business Profiles

Doku supports configurable profiles such as:

- Stationery and Printing.
- Trade Store.
- Supermarket.
- Wholesale.
- Hardware.
- Restaurant.
- Clothing Retailer.
- General Retail.

## 20.2 Profile Behaviour

A profile recommends:

- Modules.
- Workflows.
- Dashboards.
- Business settings.
- Common roles.

Profiles are configurable presets, not rigid restrictions.

## 20.3 Organisation Manager

Doku Organisation Manager supports:

- Parent organisations.
- Legal entities.
- Regions.
- Branches.
- Departments.
- Warehouses.
- Teams.

## 20.4 Dynamic Roles

Businesses may create custom roles.

A role can define:

- Dashboard.
- Responsibilities.
- Modules.
- Permissions.
- Approval limits.
- Reporting obligations.

## 20.5 Growth Mode

Doku Growth Mode guides businesses as they add:

- Branches.
- Employees.
- Managers.
- Departments.
- Warehouses.
- New business functions.

Centralised, decentralised and hybrid management models must be supported.

---

# 21. DEPLOYMENT AND INFRASTRUCTURE STRATEGY

Doku supports five deployment profiles.

## 21.1 Single Computer

- Local desktop application.
- Local Django backend.
- Local database.
- Local workers.
- Local file storage.

## 21.2 Business Local Network

- Local business server.
- PostgreSQL.
- Multiple desktop clients.
- Background workers.
- Shared storage.

## 21.3 Multi-Branch

- Branch Doku Nodes.
- Central business services.
- Synchronisation.
- Central reporting.
- Governed authority.

## 21.4 Cloud

Business services hosted in controlled cloud infrastructure.

Business data remains isolated.

## 21.5 Hybrid

Local branch services work alongside approved cloud services.

## 21.6 Infrastructure Strategy

Infrastructure must be introduced incrementally.

The initial product does not require large-scale cloud infrastructure or owned GPU hardware.

---

# 22. TECHNOLOGY STRATEGY

## 22.1 Primary Language

Python.

## 22.2 Desktop Interface

KivyMD.

## 22.3 Backend

Django.

## 22.4 API

Django REST Framework.

## 22.5 Database

SQLite for suitable single-computer prototype deployments.

PostgreSQL for production multi-user and central deployments.

SQLite must not be shared as a network database file.

## 22.6 Component Execution

Separate processes and appropriate operating-system isolation.

## 22.7 API Contracts

Versioned REST/JSON interfaces with OpenAPI documentation as the initial standard.

## 22.8 Development Strategy

Start with a modular monolith.

Extract independent services only when actual requirements justify the additional complexity.

## 22.9 Technology Validation

All selected libraries, frameworks and versions must be checked for:

- Maintenance.
- Compatibility.
- Security.
- Licence.
- Performance.
- Packaging.
- Long-term support.

---

# 23. DATA ARCHITECTURE

## 23.1 Data Ownership

Each business domain owns its records.

## 23.2 Business Records

Examples:

- Customers.
- Products.
- Sales.
- Orders.
- Employees.
- Suppliers.
- Stock.
- Financial transactions.
- Documents.

## 23.3 File Storage

Large files are stored separately from ordinary relational records.

Metadata records maintain ownership, permissions, checksums and references.

## 23.4 Data Integrity

Important records require validation and traceable changes.

## 23.5 Financial Integrity

Financial transactions must use proper accounting rules and deterministic calculations.

## 23.6 Data Portability

Businesses must be able to export and migrate their information.

## 23.7 Synchronisation

Local and central data must synchronise through governed services.

Conflicting records must not be silently overwritten.

---

# 24. INTEGRATION AND EXTERNAL SERVICES

Doku will integrate with external providers where necessary.

Potential integration categories include:

- Payment providers.
- Maps and geolocation.
- Email.
- SMS.
- Hosting.
- Domain registration.
- Cloud storage.
- AI model providers.
- Accounting and reporting systems.
- Printer and scanner drivers.
- CCTV/NVR systems.
- Courier and logistics services.

Integrations must use controlled interfaces.

Doku should avoid becoming permanently dependent on one provider where alternatives are practical.

External provider availability and pricing must be considered during product planning.

---

# 25. PRODUCT DEVELOPMENT STRATEGY

## 25.1 Build Incrementally

Doku must not attempt to implement the entire ecosystem in one development cycle.

## 25.2 Establish Foundations First

Priority foundations:

1. Application shell.
2. Backend.
3. Identity.
4. Authority.
5. Data.
6. Business configuration.
7. Core workflows.
8. Audit.
9. Backup.

## 25.3 Build Useful Business Workflows

Priority workflows:

- Register a customer.
- Register a product.
- Receive stock.
- Complete a sale.
- Record an expense.
- Register a printing job.
- Prepare a quotation.
- Complete an order.
- Reconcile daily cash.
- Generate a business report.

## 25.4 Test With Real Businesses

The product must be tested against real operating conditions.

## 25.5 Expand Through Evidence

New features should be prioritised according to:

- Customer demand.
- Business value.
- Technical feasibility.
- Security.
- Cost.
- Maintenance requirements.

---

# 26. VERSION 1 PRODUCT STRATEGY

## 26.1 First Market

Stationery and Printing businesses.

Initial pilot context: Papua New Guinea.

## 26.2 V1 Objective

Build a useful local-first business operating application.

## 26.3 V1 Core Modules

- Business Setup.
- Identity and Roles.
- Customers.
- Products and Services.
- Inventory.
- POS.
- Orders.
- Printing Job Management.
- Procurement Foundations.
- Finance.
- Administration.
- Reporting.
- Basic Creative Studio.
- Limited Doku Assistant.

## 26.4 V1 Deployment

Start with one computer.

Progress to local network deployment after the initial workflows are stable.

## 26.5 V1 Accounting

Implement double-entry accounting foundations.

Provide a simple user experience while preserving proper accounting structure.

Complex statutory automation is deferred.

## 26.6 V1 AI

AI is an assisting capability, not a dependency for essential business operations.

## 26.7 V1 Non-Goals

Do not attempt to deliver all of the following in the first release:

- Full enterprise architecture.
- Advanced DAIS autonomy.
- Public component marketplace.
- Full CCTV system.
- Live video platform.
- Advanced fleet tracking.
- Complete e-commerce.
- Professional video editing.
- Advanced multi-branch consolidation.

## 26.8 V1 Success

A pilot business must be able to operate meaningful daily workflows using Doku.

---

# 27. LONG-TERM PRODUCT ROADMAP

The roadmap is capability-based rather than tied to arbitrary calendar dates.

## Stage 1 — Foundation

Establish:

- Application architecture.
- Backend.
- Database.
- Identity.
- Authority.
- Core business services.
- Basic security.
- Backup.

## Stage 2 — First Business Product

Deliver:

- POS.
- Inventory.
- Customers.
- Orders.
- Printing jobs.
- Finance foundations.
- Reports.

## Stage 3 — Business Productivity

Expand:

- Creative Studio.
- Document management.
- Administration.
- Business marketing.
- Doku Assistant.

## Stage 4 — Platform Expansion

Expand:

- Component Runtime.
- Component SDK.
- Advanced workspace management.
- Local network deployment.
- Synchronisation.

## Stage 5 — Intelligence Expansion

Expand:

- DIP.
- Model management.
- Advanced document intelligence.
- Business Intelligence.
- Agent Studio.
- Controlled DAIS capabilities.

## Stage 6 — Ecosystem Expansion

Expand:

- Component marketplace.
- Doku Network.
- Doku Prime.
- Multi-branch management.
- Cloud and hybrid deployment.

## Stage 7 — Advanced Capabilities

Explore:

- Advanced enterprise management.
- Fleet and Logistics.
- Live video.
- Security intelligence.
- E-commerce.
- Advanced automation.
- Advanced creative engines.

Each stage requires feasibility, security and business-value assessment.

---

# 28. BUSINESS AND COMMERCIAL STRATEGY

## 28.1 Commercial Objective

DokuAI must build a sustainable business around the development and operation of Doku.

## 28.2 Potential Revenue Sources

1. Doku software licences.
2. Subscription plans.
3. Business hosting.
4. Managed deployment.
5. Premium modules.
6. Component marketplace commissions.
7. AI usage plans.
8. Enterprise services.
9. Technical support.
10. Training and implementation.

These are potential revenue models, not final pricing decisions.

## 28.3 Business Segmentation

Potential customer groups:

- Micro businesses.
- Small businesses.
- Medium-sized businesses.
- Large organisations.

Plans should reflect actual business requirements and operating costs.

## 28.4 Commercial Principles

- Clear pricing.
- Transparent limitations.
- Data portability.
- No artificial lock-in.
- Optional premium capabilities.
- Predictable operating costs.
- Sustainable support.

## 28.5 Marketplace Economics

Future marketplace revenue may include:

- Component sales.
- Subscription components.
- Developer revenue sharing.
- Enterprise component licensing.

Commercial terms must be documented before launch.

---

# 29. MARKET ENTRY STRATEGY

## 29.1 Initial Market

Begin with a narrow, understandable business category.

Stationery and printing is the first target because it provides a practical environment for testing:

- POS.
- Inventory.
- Customer records.
- Printing services.
- Orders.
- Quotations.
- Receipts.
- Finance.
- Creative production.

## 29.2 Pilot Approach

Work with a real business.

Observe its actual workflows before finalising implementation details.

## 29.3 Market Validation

Validate:

- Hardware.
- Operating systems.
- Internet reliability.
- Payment methods.
- Printing equipment.
- Employee roles.
- Accounting practices.
- Customer expectations.
- Willingness to pay.

## 29.4 Expansion

After successful validation, expand to other business profiles.

Potential next markets:

- Trade stores.
- General retailers.
- Hardware businesses.
- Clothing retailers.
- Wholesale suppliers.
- Restaurants.

---

# 30. DOKUAI OPERATIONS AND ORGANISATION

DokuAI must progressively establish the capabilities needed to develop and operate its product ecosystem.

## 30.1 Product Development

Responsible for:

- Architecture.
- Engineering.
- Testing.
- Release management.
- Maintenance.

## 30.2 Product Management

Responsible for:

- Requirements.
- Roadmaps.
- Customer feedback.
- Feature prioritisation.
- Product quality.

## 30.3 AI and Research

Responsible for:

- Model evaluation.
- AI infrastructure.
- Model integration.
- Agent systems.
- Intelligence governance.

## 30.4 Security and Operations

Responsible for:

- Infrastructure.
- Security.
- Monitoring.
- Backup.
- Incident response.
- Reliability.

## 30.5 Customer Support

Responsible for:

- Onboarding.
- Training.
- Technical support.
- Documentation.
- Issue management.

These responsibilities may initially be performed by a small team or individual, but they must remain distinct functions.

---

# 31. QUALITY ASSURANCE AND PRODUCT GOVERNANCE

## 31.1 Quality Requirements

Doku must be:

- Reliable.
- Secure.
- Understandable.
- Maintainable.
- Extensible.
- Recoverable.
- Testable.

## 31.2 Testing

Testing must include:

- Unit testing.
- Integration testing.
- API testing.
- Permission testing.
- Workflow testing.
- Security testing.
- Performance testing.
- Recovery testing.
- User acceptance testing.

## 31.3 Release Governance

Every production release must include:

- Version information.
- Release notes.
- Migration instructions.
- Known issues.
- Backup requirements.
- Recovery instructions.

## 31.4 Architecture Governance

Major architectural changes must be documented.

The decision register must distinguish:

- Confirmed decisions.
- Accepted recommendations.
- Proposed designs.
- Unresolved matters.
- Implemented capabilities.

## 31.5 Documentation Governance

Documentation is a core development deliverable.

Architecture, product requirements, technical decisions and implementation changes must remain aligned.

---

# 32. MAJOR RISKS AND MITIGATION

| Risk | Potential Impact | Mitigation |
|---|---|---|
| Excessive initial scope | Delayed release | Protect V1 boundaries |
| Limited development resources | Slow progress | Modular phased development |
| KivyMD limitations | UI constraints | Prototype early |
| Component security | System compromise | Process isolation and strict permissions |
| Offline synchronisation | Conflicting records | Explicit conflict resolution |
| AI infrastructure costs | Unsustainable operating costs | Usage limits and cost monitoring |
| Private data exposure | Loss of trust | Privacy Gateway and isolation |
| Printer compatibility | Operational disruption | Real-device testing |
| Accounting complexity | Incorrect financial records | Proper accounting foundations and validation |
| External provider dependence | Service disruption | Replaceable integrations |
| Weak backup practices | Data loss | Tested recovery procedures |
| Multi-branch complexity | Operational inconsistency | Incremental deployment |
| Poor market fit | Low adoption | Real-business pilot |
| Inadequate support | Customer dissatisfaction | Training and support processes |

---

# 33. STRATEGIC PRINCIPLES AND NON-NEGOTIABLE DECISIONS

The following principles define the Doku strategic baseline.

1. Doku remains one universal configurable application.
2. Business Profiles determine recommended functionality.
3. Modules remain extensible.
4. Doku supports local, cloud and hybrid deployment.
5. Essential business operations must not depend on AI.
6. Doku Prime must not receive unrestricted private business data.
7. Business owners retain control of business authority.
8. AI cannot grant itself permissions.
9. Financial calculations must be deterministic.
10. Business records must be auditable.
11. Businesses retain ownership and portability of their data.
12. Third-party components must be isolated.
13. Doku uses formal component and service contracts.
14. The initial backend follows a modular monolith strategy.
15. Distributed execution is introduced incrementally.
16. Security and privacy are foundational requirements.
17. Documentation accompanies major architectural milestones.
18. Version 1 must remain achievable.
19. Real-business validation is required before broad commercial release.
20. Future capabilities must build on established foundations rather than create unnecessary parallel systems.

---

# 34. SUCCESS MEASURES

Doku's success should be evaluated through measurable outcomes.

## 34.1 Product Measures

- Core workflow completion rate.
- Application reliability.
- Data integrity.
- Recovery success.
- User task completion time.
- Usability feedback.

## 34.2 Business Measures

- Active businesses.
- Paying customers.
- Customer retention.
- Customer support burden.
- Deployment success.
- Operating cost per customer.

## 34.3 Technical Measures

- API reliability.
- Database performance.
- Synchronisation reliability.
- Backup restoration success.
- Security issue resolution.
- Release stability.

## 34.4 AI Measures

- Task success.
- Accuracy.
- Cost per task.
- Response time.
- User acceptance.
- Error rate.
- Privacy compliance.

## 34.5 Long-Term Measures

- Number of supported business profiles.
- Number of active modules.
- Component ecosystem growth.
- AI-assisted workflow adoption.
- Multi-branch deployments.
- Sustainable recurring revenue.

Targets must be established using real pilot data rather than invented assumptions.

---

# 35. IMPLEMENTATION PRIORITIES

The following priorities guide the transition from architecture to engineering.

## Priority 1 — Establish the Development Environment

- Repository.
- Python environment.
- Django project.
- KivyMD application.
- Database.
- Testing framework.

## Priority 2 — Establish the Platform Foundation

- Identity.
- Organisation.
- Authority.
- Data.
- Configuration.
- API.
- Audit.

## Priority 3 — Establish the Business Foundation

- Business onboarding.
- Business Profile.
- Customers.
- Products.
- Services.
- Suppliers.

## Priority 4 — Build Essential Operations

- Inventory.
- POS.
- Orders.
- Printing jobs.
- Procurement.

## Priority 5 — Build Financial Foundations

- Chart of accounts.
- Double-entry ledger.
- Cashbook.
- Receivables.
- Payables.
- Financial reporting.

## Priority 6 — Build the User Environment

- Command Centre.
- Operations Centre.
- Role-aware dashboards.
- Basic workspace management.

## Priority 7 — Build Productivity Capabilities

- Document templates.
- PDF generation.
- Basic Creative Studio.
- File management.

## Priority 8 — Introduce AI Assistance

- Doku Assistant.
- Document assistance.
- Business explanations.
- Controlled external model integration.

## Priority 9 — Test and Pilot

- Real business workflows.
- Device compatibility.
- Security.
- Backup.
- Recovery.
- User acceptance.

## Priority 10 — Prepare First Release

- Packaging.
- Documentation.
- Installation.
- Updates.
- Support.

---

# 36. CONCLUSION

Doku is intended to become more than a business management application.

It is an ambitious software ecosystem designed to bring together business operations, creative productivity, system management, artificial intelligence and automation.

The architecture establishes a foundation that can support small businesses while allowing the platform to grow into more sophisticated organisational environments.

However, the success of Doku will not depend on how many features are designed or how ambitious its architecture becomes.

It will depend on whether the product solves real problems, works reliably, protects business information and provides genuine value to the people who use it.

The first objective is therefore clear:

**Build a reliable, useful and commercially viable Version 1 of Doku.**

Prove its value in a real business environment.

Learn from actual users.

Improve the product.

Then expand the ecosystem through deliberate, well-documented development.

DokuAI's long-term ambition should remain ambitious, but its execution must remain disciplined.

---

**DOKUAI — MASTER PLAN VERSION 1.0**

*One intelligent environment. Many business possibilities.*