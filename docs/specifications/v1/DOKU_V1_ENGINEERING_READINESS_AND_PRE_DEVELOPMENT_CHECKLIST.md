# DOKU V1 ENGINEERING READINESS AND PRE-DEVELOPMENT CHECKLIST

Version: 1.0
Product: Doku
Company: DokuAI
Document Type: Engineering Readiness and Development Preparation
Status: Proposed V1 Development Baseline

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# 1. PURPOSE

This document establishes the requirements that must be addressed before development of Doku Version 1 begins.

Doku has an extensive product vision and a substantial collection of architectural and engineering specifications.

The next challenge is converting that documentation into a working software product.

Beginning development without preparation could result in:
- Conflicting technical decisions.
- Unnecessary rework.
- Poor project organisation.
- Inconsistent database structures.
- Security weaknesses.
- Unreliable financial calculations.
- Difficult installation and deployment.
- Uncontrolled expansion of the V1 scope.
- Incomplete testing.
- Poor maintainability.

This checklist provides a structured approach to preventing these problems.

It identifies what must be prepared, what must be validated, what can be deferred and what should be built first.

The objective is not to complete the entire Doku ecosystem before writing code.

The objective is to establish enough technical, product and organisational readiness to begin development confidently.

---

# 2. ENGINEERING READINESS PRINCIPLES

## 2.1 Documentation Before Implementation

Major product and architectural decisions should be documented before implementation begins.

Small implementation details can be decided during development, but foundational decisions should not be repeatedly improvised.

## 2.2 Build Incrementally

Doku must be developed in working increments.

Each development phase should produce something that can be tested.

## 2.3 Validate Risky Assumptions Early

A technology choice in a document is not proof that it will work.

The development team must test the highest-risk assumptions through small prototypes.

## 2.4 Protect the V1 Scope

Doku's long-term vision is much larger than its first release.

The initial implementation must remain focused on essential business operations.

## 2.5 Build Foundations Once

Shared foundations such as identity, permissions, business context, data access and audit must be designed carefully.

They will support multiple future modules.

## 2.6 Do Not Build Future Complexity Prematurely

Future capabilities should influence architecture without becoming mandatory V1 implementation tasks.

---

# 3. PROJECT READINESS

## 3.1 Project Identity

The following project identity should be established:

| Item | Definition |
|---|---|
| Company | DokuAI |
| Product | Doku |
| Initial Release | Doku V1 |
| Initial Business Profile | Stationery and Printing |
| Initial Market | Papua New Guinea |
| Application Type | Desktop business operating environment |
| Desktop Framework | KivyMD |
| Backend Framework | Django |
| API Framework | Django REST Framework |
| Initial Architecture | Modular monolith |
| Initial Deployment | Local-first, single-computer |
| Initial Database | SQLite |
| Multi-user Database | PostgreSQL |

## 3.2 Project Repository

Before development, create a dedicated source-code repository.

Recommended repository name:

`doku`

The repository should contain:
- Application source code.
- Backend source code.
- Shared packages.
- Tests.
- Documentation.
- Development scripts.
- Configuration examples.
- Build and deployment instructions.

## 3.3 Source Control

Git must be used from the beginning.

The project should establish:
- Main branch.
- Development branch or equivalent workflow.
- Feature branches.
- Pull request or review process when multiple contributors are involved.
- Commit conventions.
- Release tags.

## 3.4 Repository Protection

The repository must not contain:
- Passwords.
- API keys.
- Private certificates.
- Production credentials.
- Customer data.
- Private business documents.
- Unprotected database backups.

Sensitive configuration must be stored separately.

## 3.5 Project Ownership

DokuAI should establish who is authorised to:
- Approve architecture changes.
- Merge code.
- Release software.
- Manage production credentials.
- Approve security-sensitive changes.
- Manage customer data access.

For an initial solo-development project, these responsibilities may be held by one person, but they should still be documented.

---

# 4. DOCUMENTATION READINESS

## 4.1 Core Documentation Register

The following documentation should be available to the development team.

### Product and Architecture

- DOKUAI_MASTER_PLAN.md
- Doku product vision and requirements.
- Business workflow specifications.
- Platform Core Architecture.
- Platform Integration Architecture.
- Component Architecture.
- Doku Intelligence Platform architecture.
- Doku Agent and DAIS architecture.

### V1 Engineering Specifications

- DOKU_V1_DATABASE_DESIGN_SPECIFICATION.md
- DOKU_V1_API_SPECIFICATION.md
- DOKU_V1_DESKTOP_APPLICATION_ARCHITECTURE.md
- DOKU_V1_PROJECT_STRUCTURE_AND_CODEBASE_ARCHITECTURE.md
- DOKU_V1_SECURITY_IMPLEMENTATION_SPECIFICATION.md
- DOKU_V1_TESTING_AND_QUALITY_ASSURANCE_PLAN.md
- DOKU_V1_DEPLOYMENT_INSTALLATION_AND_RELEASE_SPECIFICATION.md
- DOKU_V1_DEVELOPMENT_ROADMAP_AND_IMPLEMENTATION_PLAN.md
- DOKU_V1_UI_COMPONENT_LIBRARY_AND_DESIGN_SYSTEM_SPECIFICATION.md
- DOKU_V1_UI_SCREEN_SPECIFICATIONS.md
- DOKU_V1_DEVELOPER_SETUP_AND_ENVIRONMENT_CONFIGURATION_GUIDE.md
- DOKU_V1_BUILD_PACKAGING_AND_INSTALLER_IMPLEMENTATION_SPECIFICATION.md
- DOKU_V1_OPERATIONAL_MONITORING_LOGGING_AND_DIAGNOSTICS_SPECIFICATION.md
- DOKU_V1_DATA_IMPORT_EXPORT_AND_MIGRATION_SPECIFICATION.md
- DOKU_V1_USER_ONBOARDING_TRAINING_AND_HELP_SYSTEM_SPECIFICATION.md
- DOKU_V1_CUSTOMER_SUPPORT_AND_SERVICE_OPERATIONS_SPECIFICATION.md
- DOKU_V1_BUSINESS_CONTINUITY_DISASTER_RECOVERY_AND_BACKUP_POLICY.md
- DOKU_V1_RELEASE_MANAGEMENT_VERSIONING_AND_UPDATE_POLICY.md
- DOKU_V1_THIRD_PARTY_LICENSING_INTELLECTUAL_PROPERTY_AND_OPEN_SOURCE_COMPLIANCE_SPECIFICATION.md
- DOKU_V1_PRIVACY_DATA_GOVERNANCE_AND_DATA_LIFECYCLE_IMPLEMENTATION_SPECIFICATION.md
- DOKU_V1_PERFORMANCE_SCALABILITY_AND_CAPACITY_PLANNING_SPECIFICATION.md
- DOKU_V1_EXTERNAL_INTEGRATIONS_AND_PROVIDER_MANAGEMENT_SPECIFICATION.md
- DOKU_V1_LOCALISATION_INTERNATIONALISATION_AND_REGIONAL_CONFIGURATION_SPECIFICATION.md
- DOKU_V1_ACCESSIBILITY_AND_INCLUSIVE_DESIGN_IMPLEMENTATION_SPECIFICATION.md
- DOKU_V1_TECHNICAL_ARCHITECTURE_DECISION_REGISTER.md
- DOKU_V1_ENGINEERING_READINESS_AND_PRE_DEVELOPMENT_CHECKLIST.md

## 4.2 Documentation Control

Each document should have:
- Filename.
- Version.
- Status.
- Last updated date.
- Author or responsible owner.
- Related documents.
- Change history where appropriate.

## 4.3 Documentation Consistency Review

Before implementation, review the documents for contradictions.

Important areas:
- Database and API compatibility.
- Security and permission boundaries.
- Component runtime responsibilities.
- Local and cloud data boundaries.
- Financial transaction integrity.
- V1 scope.
- Deployment architecture.
- Background task execution.

## 4.4 Documentation Gaps

If an implementation requirement is not sufficiently specified, record the gap.

Do not silently invent major product behaviour during coding.

---

# 5. TECHNICAL ENVIRONMENT READINESS

## 5.1 Development Computer

The development computer should have sufficient resources for:
- Python development.
- KivyMD desktop testing.
- Django backend execution.
- Local database operations.
- Automated testing.
- PDF and document generation.
- Git.
- Development tools.

A dedicated GPU is not required for the initial business application development.

## 5.2 Operating System

Windows is the proposed first development and deployment target.

The actual pilot environment must be verified.

Record:
- Operating system.
- Version.
- Processor.
- RAM.
- Storage.
- Display resolution.
- Printer models.
- Scanner models.
- Network configuration.

## 5.3 Python

Select a Python version supported by the chosen versions of:
- Kivy.
- KivyMD.
- Django.
- Django REST Framework.
- Database drivers.
- Build tools.

Do not assume that the newest available Python release is automatically compatible with every dependency.

## 5.4 Development Tools

Prepare:
- Python.
- Git.
- Code editor or IDE.
- Terminal.
- Virtual environment tooling.
- Dependency management.
- Test runner.
- Formatting and linting tools.
- Database inspection tools.
- API testing tools.

## 5.5 Dependency Management

All dependencies must be recorded.

The project should maintain:
- Direct dependency declarations.
- Tested dependency versions.
- Lockfiles.
- Development dependency groups.
- Dependency update procedures.

Uncontrolled installation of arbitrary package versions should be avoided.

## 5.6 Environment Separation

Establish separate environments for:
- Development.
- Testing.
- Pilot.
- Production when introduced.

Production secrets must never be copied into ordinary development environments.

---

# 6. HIGH-RISK TECHNICAL VALIDATION

The following areas should be validated before major implementation work.

## 6.1 KivyMD Desktop Prototype

Build a small prototype that proves:

- Application startup.
- Window resizing.
- Navigation.
- Forms.
- Tables or data lists.
- Dialogues.
- Theme switching.
- Basic keyboard navigation.
- Local API communication.

## 6.2 Django Backend Prototype

Verify:

- Django project startup.
- REST API.
- SQLite connection.
- Database migrations.
- Authentication.
- Permission checks.
- Basic domain service.
- API tests.

## 6.3 Desktop-to-Backend Communication

Verify that:
- Desktop requests reach the local backend.
- Responses are correctly processed.
- Authentication works.
- Errors are handled.
- Backend unavailability is detected.
- The desktop can recover after backend restart.

## 6.4 Packaging Prototype

Verify that the application and backend can be packaged into a practical installation.

Test:
- Startup.
- Shutdown.
- Database location.
- Static resources.
- Configuration files.
- Logging.
- Uninstallation behaviour.

## 6.5 Printing Prototype

Test at least one representative printer.

Verify:
- Printer discovery.
- Print job submission.
- Page size.
- Orientation.
- Copies.
- Colour settings where supported.
- Error reporting.

## 6.6 PDF Generation Prototype

Verify:
- Document creation.
- Font embedding where appropriate.
- Page layout.
- Unicode text.
- Images.
- Page numbering.
- Printing output.

## 6.7 Database Migration Prototype

Test the proposed SQLite data model and a controlled migration path toward PostgreSQL.

Verify:
- Data preservation.
- UUID compatibility.
- Decimal values.
- Relationships.
- Constraints.
- Transaction consistency.

## 6.8 Background Task Prototype

Verify a persistent task that:
- Is created.
- Begins execution.
- Records progress.
- Survives application restart.
- Can retry after failure.
- Records final status.

## 6.9 Security Prototype

Verify:
- Authentication.
- Password handling.
- Server-side permission checks.
- Local backend binding.
- Secret storage.
- Audit recording.
- Protected file access.

## 6.10 Validation Gate

High-risk prototypes must produce recorded results.

A technology should not be considered production-ready simply because a minimal example runs.

---

# 7. PRODUCT SCOPE READINESS

## 7.1 V1 Scope Freeze

The V1 scope must be formally established before full implementation.

The initial release should focus on:

1. Application foundation.
2. Identity and users.
3. Organisation and permissions.
4. Products and services.
5. Inventory.
6. Customers.
7. POS.
8. Basic finance.
9. Printing jobs.
10. Procurement.
11. Reports.
12. Backup and recovery.
13. Basic Creative Studio.
14. Limited AI assistance.

## 7.2 V1 Exclusions

The following must not become unexpected V1 dependencies:

- Full enterprise multi-branch management.
- Full autonomous AI.
- Advanced fleet tracking.
- CCTV integration.
- Live video communication.
- Full marketplace.
- Full distributed component runtime.
- Advanced multi-country accounting.
- Advanced multi-currency consolidation.
- Large-scale GPU infrastructure.

## 7.3 Change Control

A new feature proposed during development must be assessed for:
- Business value.
- Development cost.
- Security impact.
- Data model impact.
- Testing requirements.
- Release impact.

Features that are not essential to the current release should enter the post-V1 backlog.

---

# 8. DATA AND DATABASE READINESS

## 8.1 Database Design Review

Before building business modules, verify:
- Entity relationships.
- Primary identifiers.
- Foreign keys.
- Business ownership.
- Financial records.
- Inventory movement records.
- Audit records.
- Timestamps.
- Archive behaviour.
- Migration strategy.

## 8.2 Financial Integrity

The database must support:
- Immutable transaction history.
- Decimal monetary values.
- Balanced journal entries where accounting is implemented.
- Reversals and adjustments.
- Historical transaction snapshots.
- Reconciliation.

## 8.3 Inventory Integrity

Inventory must be supported by explicit stock movements.

The system must not rely only on editing a product's current quantity.

## 8.4 Business Data Isolation

Every business-owned record must be associated with an appropriate business context.

Backend services must validate access to that context.

## 8.5 Data Migration

Prepare initial migration scripts and test procedures.

Database schema changes must use controlled Django migrations.

## 8.6 Test Data

Create synthetic test data.

Do not use real customer or employee information in ordinary development tests.

---

# 9. API READINESS

## 9.1 API Standards

Establish:
- URL conventions.
- API versioning.
- Authentication.
- Permission handling.
- Request validation.
- Response formats.
- Error formats.
- Pagination.
- Filtering.
- Sorting.
- Idempotency.

## 9.2 API Documentation

The API must have maintained documentation.

OpenAPI should be used where practical.

## 9.3 API Testing

Create tests for:
- Successful operations.
- Invalid input.
- Missing authentication.
- Insufficient permission.
- Wrong business context.
- Duplicate requests.
- Database failures.
- Invalid workflow transitions.

## 9.4 API Compatibility

Desktop clients must not depend on undocumented backend behaviour.

Changes to API contracts must be controlled.

---

# 10. SECURITY AND PRIVACY READINESS

## 10.1 Identity

Implement:
- User accounts.
- Secure password storage.
- Authentication.
- Session handling.
- Logout.
- Account status.
- Password recovery strategy.

## 10.2 Authority

Implement:
- Roles.
- Permissions.
- Business context.
- Approval requirements.
- Server-side enforcement.

## 10.3 Local Security

Verify:
- Backend network binding.
- Local database protection.
- File permissions.
- Configuration protection.
- Secret handling.
- Application shutdown.

## 10.4 Audit

Record important business actions.

Examples:
- Login events.
- User changes.
- Product changes.
- Stock adjustments.
- Sales.
- Refunds.
- Financial adjustments.
- Permission changes.
- Backup and restore operations.

## 10.5 Privacy

Establish:
- Data classification.
- Purpose limitation.
- Access controls.
- Retention.
- Export.
- Deletion.
- Backup handling.
- AI data transfer restrictions.

## 10.6 Doku Prime Boundary

The Prime privacy boundary must be enforced from the beginning.

Prime must not receive unrestricted private customer business data.

Any future central telemetry must be explicitly approved, minimised and controlled.

## 10.7 Security Readiness Gate

No production release should occur without:
- Security testing.
- Permission testing.
- Backup verification.
- Dependency review.
- Secret management.
- Incident recovery procedures.

---

# 11. USER EXPERIENCE READINESS

## 11.1 Design System

Prepare:
- Colour tokens.
- Typography.
- Spacing.
- Icons.
- Buttons.
- Forms.
- Tables.
- Dialogues.
- Notifications.
- Layout components.

## 11.2 Application Shell

Implement the basic shell:

- Navigation Panel.
- Command Bar.
- Main Workspace.
- Activity Centre.
- Doku Assistant entry point.

## 11.3 Navigation

Define the relationship between:
- Workspaces.
- Business functions.
- Modules.
- Components.
- Individual screens.

## 11.4 Screen Specifications

Use the screen specification as the reference for V1 implementation.

Each screen should have:
- Purpose.
- Required information.
- Actions.
- Permissions.
- Validation.
- Error states.
- Empty states.
- Loading states.
- Acceptance criteria.

## 11.5 Accessibility

Verify:
- Keyboard navigation.
- Focus.
- Readability.
- Text scaling.
- Contrast.
- Accessible labels.
- Error messages.

## 11.6 Usability Testing

Test the application with representative business workflows.

The objective is to determine whether users can complete tasks without unnecessary complexity.

---

# 12. BUSINESS WORKFLOW READINESS

Before implementing each business module, define its complete workflow.

## 12.1 POS

Required flow:

Product selection
→ Cart
→ Discount validation
→ Payment
→ Sale completion
→ Receipt
→ Inventory update
→ Financial recording

Returns and refunds must follow separately controlled workflows.

## 12.2 Inventory

Required flow:

Product setup
→ Stock receiving
→ Stock movement
→ Sales deduction
→ Adjustment
→ Stocktaking
→ Reconciliation

## 12.3 Printing Jobs

Required flow:

Customer request
→ Job registration
→ Quotation
→ Customer approval
→ Production
→ Quality check
→ Completion
→ Payment
→ Collection

## 12.4 Procurement

Required flow:

Supplier
→ Purchase request
→ Purchase order
→ Goods received
→ Stock update
→ Supplier invoice
→ Payment recording

## 12.5 Finance

Required flow:

Business transaction
→ Financial record
→ Classification
→ Reconciliation
→ Reporting

Financial calculations and posting rules must be defined before implementing advanced financial reports.

## 12.6 Workflow Readiness Gate

Each workflow must have:
- Defined states.
- Valid transitions.
- Permission requirements.
- Failure handling.
- Audit requirements.
- Tests.

---

# 13. HARDWARE AND EXTERNAL INTEGRATION READINESS

## 13.1 Hardware Inventory

Identify representative:
- Printers.
- Scanners.
- Barcode scanners.
- Cash drawers where applicable.
- External storage devices.

## 13.2 Integration Architecture

Use provider and device adapters.

Business logic should not depend directly on one hardware manufacturer or external provider.

## 13.3 Payment Providers

Research locally available payment options before selecting providers.

Do not assume that an integration available internationally is available to PNG merchants.

## 13.4 AI Providers

Evaluate:
- Capability.
- Pricing.
- Privacy.
- Availability.
- Latency.
- Commercial licensing.
- Data retention.
- Regional access.

## 13.5 Integration Failure

Every external integration must have a failure strategy.

Essential local business operations should continue when optional external services are unavailable.

---

# 14. TESTING READINESS

## 14.1 Test Framework

Prepare:
- Unit tests.
- Integration tests.
- API tests.
- UI tests.
- Workflow tests.
- Security tests.
- Performance tests.
- Recovery tests.

## 14.2 Critical Test Areas

Prioritise:
- Authentication.
- Permissions.
- Business isolation.
- Financial calculations.
- Inventory movements.
- POS completion.
- Printing workflow.
- Database migrations.
- Backup and restore.
- Offline behaviour.

## 14.3 Test Automation

Automate repeatable tests.

Run relevant test suites after changes to shared services and critical workflows.

## 14.4 Regression Testing

Maintain regression tests for previously discovered defects.

## 14.5 Acceptance Criteria

A feature is not complete merely because its screen exists.

It must:
- Perform the intended operation.
- Validate data.
- Enforce permissions.
- Handle failures.
- Preserve records.
- Pass tests.
- Meet its acceptance criteria.

---

# 15. DEPLOYMENT AND RELEASE READINESS

## 15.1 Installation

Prepare:
- Application packaging.
- Backend startup.
- Database creation.
- First-run configuration.
- Owner account creation.
- Initial business setup.

## 15.2 Data Protection

Application binaries and business data must be stored separately.

Updates and uninstall operations must not silently delete business data.

## 15.3 Backup

Implement:
- Backup creation.
- Backup verification.
- Restore.
- Recovery instructions.
- Backup status monitoring.

## 15.4 Release Management

Establish:
- Version numbers.
- Release notes.
- Build records.
- Dependency versions.
- Package integrity checks.
- Update procedures.
- Rollback strategy.

## 15.5 Pilot Installation

The first pilot must be installed in a controlled environment.

Verify:
- Installation.
- Startup.
- Normal business operations.
- Shutdown.
- Backup.
- Restore.
- Diagnostics.

---

# 16. DEVELOPMENT ROADMAP READINESS

The following sequence should guide implementation.

## Phase 1 — Development Foundation

- Create repository.
- Configure Python environment.
- Configure Git.
- Establish dependency management.
- Create project structure.
- Establish coding standards.
- Configure testing.
- Establish documentation conventions.

Completion evidence:
A clean development environment can run the initial application and backend.

## Phase 2 — Platform Core

- Identity.
- Organisation.
- Authority.
- Data access.
- Configuration.
- API foundations.
- Audit.
- Basic trust boundaries.

Completion evidence:
A user can authenticate and access an appropriately scoped business context.

## Phase 3 — Desktop Foundation

- KivyMD application shell.
- Navigation.
- Workspace foundation.
- API client.
- Error handling.
- Theme system.
- Basic accessibility.

Completion evidence:
The desktop communicates reliably with the local backend.

## Phase 4 — Business Setup

- Business onboarding.
- Business Profile.
- Users.
- Roles.
- Basic settings.
- Regional configuration.

Completion evidence:
A business can be configured and accessed securely.

## Phase 5 — Products and Inventory

- Product catalogue.
- Categories.
- Services.
- Stock receiving.
- Stock movements.
- Adjustments.
- Stocktaking.

Completion evidence:
Inventory records remain accurate across tested workflows.

## Phase 6 — Customers

- Customer records.
- Customer history.
- Customer accounts.
- Outstanding balances.
- Customer payments.

Completion evidence:
Customer information can be managed and linked to transactions.

## Phase 7 — POS

- Product lookup.
- Cart.
- Discounts.
- Payments.
- Receipts.
- Sales history.
- Returns.
- Refund approvals.

Completion evidence:
A complete sale can be recorded and reconciled correctly.

## Phase 8 — Finance

- Cashbook.
- Expenses.
- Basic accounting.
- Receivables.
- Payables.
- Financial reports.

Completion evidence:
Financial transactions can be traced and reconciled.

## Phase 9 — Printing and Orders

- Printing jobs.
- Quotations.
- Job queue.
- Production.
- Completion.
- Payment.
- Collection.

Completion evidence:
A printing job can move through its complete lifecycle.

## Phase 10 — Procurement

- Suppliers.
- Purchase requests.
- Purchase orders.
- Goods received.
- Supplier records.
- Payment recording.

Completion evidence:
Purchasing and receiving work reliably.

## Phase 11 — Reporting

- Daily sales.
- Inventory.
- Cash summaries.
- Printing jobs.
- Expenses.
- Customer balances.

Completion evidence:
Reports reconcile with underlying records.

## Phase 12 — Creative Studio Foundation

- Document creation.
- Templates.
- Basic editing.
- PDF export.
- Printing integration.

Completion evidence:
Users can create and export practical business documents.

## Phase 13 — AI Foundation

- Assistant interface.
- Provider integration.
- Privacy controls.
- AI task orchestration.
- Human approval.
- Basic document assistance.

Completion evidence:
AI can assist without bypassing business authority or privacy controls.

## Phase 14 — Integration and Hardening

- Security.
- Performance.
- Hardware.
- Backup.
- Recovery.
- Packaging.
- Diagnostics.
- Regression testing.

Completion evidence:
The application passes release gates.

## Phase 15 — Pilot

- Install.
- Configure.
- Train.
- Operate.
- Monitor.
- Collect feedback.
- Fix defects.
- Evaluate readiness.

Completion evidence:
The pilot demonstrates reliable operation under real business conditions.

---

# 17. ENGINEERING READINESS CHECKLIST

The following checklist should be used to assess readiness.

## 17.1 Project Foundation

- [ ] Product identity established.
- [ ] V1 scope documented.
- [ ] Source repository created.
- [ ] Git configured.
- [ ] Development environment documented.
- [ ] Dependency management established.
- [ ] Coding standards established.
- [ ] Documentation register maintained.

## 17.2 Architecture

- [ ] Modular monolith confirmed.
- [ ] Desktop/backend boundaries defined.
- [ ] API boundaries defined.
- [ ] Database strategy documented.
- [ ] Platform service responsibilities defined.
- [ ] Component architecture documented.
- [ ] Prime privacy boundary documented.
- [ ] Technical decision register available.

## 17.3 Technical Validation

- [ ] KivyMD prototype tested.
- [ ] Django prototype tested.
- [ ] Desktop/API communication tested.
- [ ] Packaging feasibility tested.
- [ ] Database migration feasibility tested.
- [ ] Printing feasibility tested.
- [ ] PDF generation tested.
- [ ] Background task recovery tested.
- [ ] Security foundations tested.

## 17.4 Product

- [ ] V1 requirements prioritised.
- [ ] Business Profile defined.
- [ ] Essential workflows documented.
- [ ] Screen specifications available.
- [ ] Acceptance criteria established.
- [ ] Post-V1 backlog separated.

## 17.5 Data

- [ ] Database design reviewed.
- [ ] Business ownership boundaries defined.
- [ ] Financial integrity requirements defined.
- [ ] Inventory movement requirements defined.
- [ ] Audit requirements defined.
- [ ] Migration approach documented.
- [ ] Synthetic test data prepared.

## 17.6 Security and Privacy

- [ ] Authentication design established.
- [ ] Permission model established.
- [ ] Business isolation designed.
- [ ] Local backend security defined.
- [ ] Secret handling defined.
- [ ] Audit design established.
- [ ] Backup protection defined.
- [ ] AI data boundaries documented.

## 17.7 User Experience

- [ ] Design system documented.
- [ ] Application shell defined.
- [ ] Navigation defined.
- [ ] Accessibility requirements documented.
- [ ] Error and recovery states defined.
- [ ] Usability testing approach established.

## 17.8 Testing

- [ ] Test framework configured.
- [ ] Unit testing approach established.
- [ ] API testing approach established.
- [ ] Workflow testing approach established.
- [ ] Financial integrity tests defined.
- [ ] Security tests defined.
- [ ] Backup and restore tests defined.
- [ ] Release gates documented.

## 17.9 Deployment

- [ ] Installation approach documented.
- [ ] Data storage locations defined.
- [ ] Backup process defined.
- [ ] Restore process defined.
- [ ] Update process documented.
- [ ] Release versioning established.
- [ ] Pilot installation plan prepared.

---

# 18. DEVELOPMENT ENTRY GATES

Not every checklist item must be completed before writing the first line of code.

Readiness should be assessed using gates.

## Gate 1 — Foundation Ready

Required before substantial development:

- Repository exists.
- Development environment works.
- V1 scope is defined.
- Project structure is agreed.
- Core technical decisions are recorded.
- Basic testing is available.

## Gate 2 — Architecture Validated

Required before implementing major business modules:

- Desktop/backend communication works.
- Database migrations work.
- Authentication design is validated.
- Business context and permission boundaries are established.
- Financial and inventory data foundations are reviewed.

## Gate 3 — Business Workflow Ready

Required before pilot preparation:

- Essential workflows are implemented.
- Critical financial tests pass.
- Inventory records reconcile.
- Printing workflows work.
- Backup and restore are tested.
- Security controls are verified.

## Gate 4 — Pilot Ready

Required before real business use:

- Installation works.
- Business setup works.
- User training is available.
- Diagnostics are available.
- Critical defects are resolved.
- Data protection is verified.
- Recovery procedures are tested.
- Pilot acceptance criteria are met.

---

# 19. DEFINITION OF V1 ENGINEERING READINESS

Doku is ready to begin substantial V1 development when:

1. The product scope is sufficiently stable.
2. The architecture is documented.
3. The development environment is operational.
4. The repository structure is established.
5. High-risk technology assumptions have been tested.
6. The database and API boundaries are understood.
7. Security and privacy foundations are defined.
8. Core workflows are specified.
9. Testing is integrated into development.
10. The team understands what is deferred.

Doku is ready for a controlled pilot only after the later business, security, testing, deployment and recovery gates have also been satisfied.

---

# 20. FINAL ENGINEERING PRINCIPLES

The following principles should guide the development process.

1. Do not start by building every feature.
2. Establish the platform foundation first.
3. Build a working application early.
4. Keep the V1 scope controlled.
5. Validate technical assumptions through prototypes.
6. Keep business logic in the backend.
7. Protect financial and inventory integrity.
8. Make permissions authoritative.
9. Build backup and recovery into the product.
10. Test workflows, not only individual screens.
11. Treat accessibility and privacy as engineering requirements.
12. Avoid unnecessary infrastructure.
13. Preserve future architectural flexibility.
14. Document important decisions.
15. Deliver usable increments.
16. Never confuse a working prototype with a production-ready product.

---

# 21. CONCLUSION

Doku has reached the point where its major product, architecture and engineering foundations have been documented.

The next stage is not to build the entire vision immediately.

It is to establish the development environment, validate the technical foundations and begin implementing the first practical version of Doku.

The first release must demonstrate that Doku can reliably manage the essential operations of a real stationery and printing business.

Once that foundation is proven, the platform can expand into additional business profiles, Creative Studio capabilities, advanced intelligence, integrations and enterprise functionality.

The guiding principle is:

Build a small but trustworthy foundation, prove it in real business operations, and expand Doku through disciplined engineering.