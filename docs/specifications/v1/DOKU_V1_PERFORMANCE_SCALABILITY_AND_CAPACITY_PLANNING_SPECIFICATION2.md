# DOKU V1 PERFORMANCE, SCALABILITY AND CAPACITY PLANNING SPECIFICATION

Version: 1.0  
Product: Doku  
Company: DokuAI  
Status: Proposed V1 Engineering Baseline

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# 1. PURPOSE

This document defines the performance, scalability and capacity requirements for Doku V1.

Doku is intended to grow from a single-computer business application into a universal business operating environment supporting multiple users, branches, organisations, integrations, components and AI services.

Its architecture must therefore support future growth without requiring an unnecessary redesign of the foundational platform.

However, the first release must remain practical to build, test, deploy and maintain.

The objective is to establish a balanced engineering approach:

- Deliver a responsive single-computer application.
- Protect business operations from unnecessary background processing.
- Support reliable local-first workflows.
- Establish measurable performance standards.
- Prevent uncontrolled resource consumption.
- Prepare the architecture for multi-user and multi-branch deployment.
- Allow AI capabilities to scale independently.
- Avoid premature microservices and infrastructure complexity.

This document defines performance requirements, measurement methods, capacity planning, scalability principles, testing and V1 acceptance criteria.

# 2. PERFORMANCE PRINCIPLES

## 2.1 Responsiveness

Users should be able to perform ordinary business tasks without unnecessary waiting.

Important operations include:
- Opening the application.
- Navigating between workspaces.
- Searching products.
- Registering sales.
- Recording payments.
- Updating stock.
- Creating printing jobs.
- Generating receipts.
- Viewing business reports.

## 2.2 Predictability

Performance should remain reasonably consistent under normal operating conditions.

Doku must avoid unpredictable delays caused by:
- Uncontrolled background tasks.
- Excessive database queries.
- Large file operations on the UI thread.
- AI requests blocking ordinary workflows.
- Unbounded queues.
- Repeated network requests.
- Memory leaks.

## 2.3 Local-First Operation

Core V1 business workflows must remain usable without internet connectivity.

The local application must not depend on cloud availability for ordinary sales, inventory and printing operations.

## 2.4 Resource Awareness

Doku must consider the hardware available to its target customers.

The initial market includes small businesses that may use ordinary office computers rather than high-performance workstations.

The application must therefore avoid unnecessary CPU, memory, disk and network consumption.

## 2.5 Independent Scaling

Different workloads have different resource requirements.

For example:
- POS requires low-latency local database operations.
- Report generation may require more CPU and memory.
- OCR may require specialised processing.
- AI inference may require substantial GPU resources.
- File indexing may create disk activity.
- Video processing may require significant bandwidth and compute.

These workloads must not compete without limits or priorities.

## 2.6 Measurable Performance

Performance must be measured through repeatable tests.

DokuAI must not describe the application as fast, scalable or enterprise-ready without supporting measurements.

# 3. V1 PERFORMANCE TARGET ENVIRONMENT

## 3.1 Initial Hardware Assumptions

The following hardware profiles are planning assumptions, not minimum guaranteed specifications.

| Profile | CPU | RAM | Storage |
|---|---|---:|---|
| Minimum candidate | Modern 2-core processor | 4 GB | SSD preferred |
| Recommended | Modern 4-core processor | 8 GB | SSD |
| Comfortable | Modern 6-core processor | 16 GB | SSD |
| Development workstation | 6+ cores | 16–32 GB | SSD |

Actual supported hardware must be established through testing.

The minimum profile may require reduced functionality, especially when using AI, OCR or large reports.

## 3.2 Operating System

Windows is the proposed first V1 desktop target.

The architecture should preserve compatibility with future Linux and macOS deployments.

Operating-system compatibility must be validated through:
- Installation tests.
- Database tests.
- Printing and scanning tests.
- File-system tests.
- Performance tests.
- Recovery tests.

## 3.3 Storage

SSD storage is preferred.

Doku should avoid unnecessary repeated writes, especially for:
- Logs.
- Temporary files.
- Search indexes.
- Background task state.
- Database operations.

Storage requirements must account for business records, attachments, backups, logs and future growth.

# 4. V1 PERFORMANCE TARGETS

The following are proposed engineering targets. They must be validated on the declared reference hardware before being treated as release commitments.

## 4.1 Desktop Responsiveness

| Operation | Proposed Target |
|---|---:|
| Open an ordinary screen | Under 1 second |
| Switch between common workspaces | Under 1 second |
| Open a standard dialog | Under 500 ms |
| Respond to ordinary input | Under 100 ms |
| Search a normal-sized product catalogue | Under 500 ms |
| Display a standard customer record | Under 500 ms |
| Display a recent transaction list | Under 1 second |

These targets apply to ordinary local operations with representative test data.

## 4.2 Transaction Processing

| Operation | Proposed Target |
|---|---:|
| Validate a basic sale | Under 500 ms |
| Save a basic local sale | Under 1 second |
| Update stock after a sale | Within the same transaction or reliable workflow |
| Generate a basic receipt | Under 2 seconds |
| Record an ordinary expense | Under 1 second |
| Create a basic printing job | Under 1 second |

Financial and inventory integrity must never be sacrificed to meet a speed target.

A transaction that takes slightly longer but preserves correctness is preferable to a fast transaction that corrupts records.

## 4.3 Reporting

| Operation | Proposed Target |
|---|---:|
| Daily sales summary | Under 2 seconds |
| Basic stock report | Under 3 seconds |
| Standard customer account report | Under 3 seconds |
| Larger report | Progress indicator and background processing |

Report performance depends on record count, filtering and hardware.

Large reports must not freeze the desktop interface.

## 4.4 Startup

The application should aim to become operational within 10 seconds on recommended hardware.

Startup measurements must distinguish:
- Desktop process launch.
- Backend startup.
- Database readiness.
- Authentication.
- Workspace restoration.

The application must provide meaningful feedback if startup takes longer.

## 4.5 Performance Under Load

The application must remain responsive while ordinary background tasks run.

Examples:
- Backup preparation.
- File indexing.
- Report generation.
- OCR processing.
- Diagnostic collection.
- AI requests.

Background workloads must use appropriate resource limits and priorities.

# 5. PERFORMANCE ARCHITECTURE

## 5.1 Application Layers

The V1 performance architecture consists of:

1. KivyMD desktop interface.
2. Local API client.
3. Local Django backend.
4. Domain services.
5. Database layer.
6. Background task execution.
7. Local hardware and file-system adapters.
8. Optional external AI services.

Each layer must have measurable performance characteristics.

## 5.2 Desktop UI

The KivyMD interface must not perform heavy operations on the main UI thread.

Operations that may require background execution include:
- Large database searches.
- File indexing.
- Report generation.
- OCR.
- Image processing.
- Backup creation.
- Large exports.
- Network requests.

The UI should provide:
- Progress indicators.
- Cancellation where safe.
- Clear error states.
- Non-blocking navigation.
- Task status notifications.

## 5.3 Backend

The Django backend is authoritative for business operations.

It must:
- Validate incoming requests.
- Enforce permissions.
- Execute domain services.
- Manage database transactions.
- Return predictable responses.
- Avoid unnecessary database queries.
- Avoid long-running work inside ordinary request handlers.

The backend should remain a modular monolith for V1.

## 5.4 Database

SQLite is suitable for the initial single-computer prototype.

PostgreSQL is the proposed database for later multi-user deployments.

Important requirements:
- Proper indexes.
- Efficient query design.
- Short transaction duration.
- Controlled connection management.
- Database migration discipline.
- Backup and recovery testing.
- Query profiling.

SQLite must not be used as a shared network database for multiple computers.

## 5.5 Background Tasks

Long-running work should be handled outside ordinary request-response processing.

Examples:
- Backups.
- OCR.
- Exports.
- Large reports.
- File indexing.
- Scheduled maintenance.
- AI workflows.

The task system must support:
- Persistent task state.
- Status tracking.
- Retry policies.
- Failure handling.
- Idempotency.
- Cancellation where safe.
- Resource limits.
- Auditability.

For V1, a database-backed task queue is a practical starting point.

A separate message broker may be introduced when justified by measured requirements.

# 6. DATABASE PERFORMANCE

## 6.1 Query Efficiency

Doku developers must avoid:
- Loading entire tables unnecessarily.
- Repeating the same database query.
- Uncontrolled nested queries.
- Fetching large attachment contents for ordinary list views.
- Unbounded report queries.
- Expensive calculations inside UI rendering.

Use appropriate ORM query optimisation and inspect generated SQL when performance problems arise.

## 6.2 Indexing

Indexes should be considered for commonly searched fields, including:
- Business identifier.
- Product name.
- Product code.
- Barcode.
- Customer name.
- Customer phone number.
- Transaction date.
- Transaction status.
- Printing job status.
- Supplier name.
- Stock location.
- Record creation date.

Indexes must be based on actual query patterns.

Excessive indexes increase storage and write costs.

## 6.3 Pagination

Large lists must use pagination or controlled incremental loading.

Examples:
- Sales history.
- Customer lists.
- Inventory catalogue.
- Audit records.
- Printing jobs.
- Supplier records.

The desktop must not load thousands of records into memory when only a small visible page is required.

## 6.4 Financial Calculations

Financial calculations must be deterministic and accurate.

The system must:
- Use appropriate decimal arithmetic.
- Avoid floating-point money calculations.
- Maintain balanced accounting entries.
- Use database transactions for related financial operations.
- Avoid recalculating large financial histories unnecessarily.

AI must not be used as the authoritative financial calculator.

## 6.5 Reporting Strategy

For V1, ordinary reports should use well-designed queries against the operational database.

If performance later becomes insufficient, Doku may introduce:
- Precomputed summaries.
- Materialised views.
- Reporting tables.
- Background aggregation.
- Dedicated analytics storage.

These mechanisms should not be introduced before their need is demonstrated.

# 7. FILE AND DOCUMENT PERFORMANCE

## 7.1 File Handling

Doku must avoid loading entire large files into memory when streaming or chunked processing is possible.

## 7.2 File Indexing

File indexing must:
- Run in the background.
- Support cancellation.
- Avoid repeatedly scanning unchanged files.
- Respect excluded folders.
- Respect file permissions.
- Avoid indexing private locations without authorisation.

## 7.3 Document Generation

Document and PDF generation should run outside the UI thread when processing is substantial.

## 7.4 Image Processing

Image operations should:
- Use appropriate resolution.
- Avoid unnecessary copies.
- Limit memory usage.
- Support cancellation.
- Preserve source files unless the user approves replacement.

## 7.5 Temporary Files

Temporary files must have:
- Defined storage locations.
- Retention limits.
- Cleanup procedures.
- Appropriate privacy protection.

# 8. PRINTING AND SCANNING PERFORMANCE

Printing is a core V1 workflow.

Doku must account for:
- Printer availability.
- Driver response.
- Document size.
- Page count.
- Number of copies.
- Colour settings.
- Paper size.
- Spooler delays.
- Printer errors.

The application must not assume that a print job is complete merely because it was submitted to the operating system.

Where supported, Doku should distinguish:
- Job submitted.
- Job accepted by spooler.
- Job processing.
- Job completed.
- Job failed.
- Completion unknown.

Scanner workflows must run outside the UI thread.

Large scans and OCR jobs require progress reporting and resource controls.

# 9. AI AND INTELLIGENCE PERFORMANCE

## 9.1 AI Workload Separation

AI processing must not block ordinary business operations.

A slow AI response must not prevent:
- Cash sales.
- Inventory lookup.
- Receipt generation.
- Customer record access.
- Printing job registration.

## 9.2 Local AI

Local AI capabilities must be selected according to available hardware.

The system should evaluate:
- Model memory requirements.
- CPU requirements.
- GPU requirements.
- Response latency.
- Storage requirements.
- Model loading time.
- Concurrent workload impact.

A model that performs well on a development workstation may be unsuitable for an ordinary customer computer.

## 9.3 Cloud AI

Cloud AI may be used for demanding tasks where permitted.

The system must consider:
- Network latency.
- Provider availability.
- Request limits.
- Cost.
- Rate limits.
- Data transfer restrictions.
- Retry behaviour.
- Timeout policies.

Cloud AI failure must not corrupt local business records.

## 9.4 Model Routing

DIP should route tasks to suitable models according to:
- Task type.
- Capability.
- Quality requirements.
- Cost.
- Latency.
- Availability.
- Privacy restrictions.
- Hardware availability.

The most powerful model should not automatically be selected for every task.

## 9.5 AI Concurrency

AI requests must have configurable concurrency limits.

Doku must avoid uncontrolled simultaneous requests that exhaust memory, CPU, GPU or provider quotas.

## 9.6 AI Task Priorities

Suggested priorities:

1. Interactive user request.
2. Active business workflow assistance.
3. Scheduled business analysis.
4. Background indexing and enrichment.
5. Optional experimentation.

Business-critical deterministic operations remain outside AI scheduling.

# 10. RESOURCE MANAGEMENT

## 10.1 CPU

Doku should monitor CPU usage where appropriate.

Background tasks must avoid sustained uncontrolled CPU consumption.

## 10.2 Memory

The application must:
- Release unused resources.
- Avoid unbounded caches.
- Paginate large datasets.
- Limit simultaneous file processing.
- Control model loading.
- Monitor memory growth during extended operation.

## 10.3 Storage

Doku should provide storage information covering:
- Database size.
- Attachment storage.
- Backup storage.
- Logs.
- Temporary files.
- AI models.
- Cache directories.

The system should warn users when storage becomes insufficient.

## 10.4 Network

Network usage must be controlled.

The system should:
- Avoid unnecessary polling.
- Use appropriate timeouts.
- Retry safely.
- Batch suitable operations.
- Avoid sending large files unnecessarily.
- Respect offline conditions.

## 10.5 Resource Priorities

Suggested workload classes:

| Class | Workload | Priority |
|---|---|---|
| Critical | Sales and financial transactions | Highest |
| Interactive | Navigation and searches | High |
| Operational | Printing and order workflows | High |
| Background | Reports and exports | Normal |
| Maintenance | Backups and indexing | Controlled |
| Optional intelligence | Non-essential AI analysis | Low |

Priority must not bypass security, authority or data integrity requirements.

# 11. SCALABILITY ARCHITECTURE

## 11.1 Scalability Strategy

Doku must scale incrementally.

The initial architecture should not attempt to implement every future enterprise capability.

The preferred approach is:

- Modular monolith.
- Clear domain boundaries.
- Stable API contracts.
- Background task separation.
- Database ownership rules.
- Replaceable infrastructure adapters.
- Measured optimisation.

## 11.2 Single-Computer Deployment

Initial V1 target:
- One computer.
- One local backend.
- One local database.
- One business installation.
- Local peripherals.
- Optional internet connectivity.

The application should support normal business operations without cloud dependencies.

## 11.3 Multi-User Local Network

Future deployment may introduce:
- A central local server.
- Multiple desktop clients.
- PostgreSQL.
- Authenticated network communication.
- Centralised business data.
- Controlled background workers.

The architecture must not assume that the single-computer SQLite design can simply be shared over a network.

## 11.4 Multi-Branch

Future multi-branch operation may require:
- Branch-specific data access.
- Central organisation management.
- Branch-level inventory.
- Inter-branch transfers.
- Consolidated reporting.
- Synchronisation.
- Conflict resolution.
- Branch-specific permissions.

This is a later scalability stage, not a V1 release requirement.

## 11.5 Cloud and Hybrid

Future cloud infrastructure may separate:
- API services.
- Database services.
- Background workers.
- File storage.
- AI inference.
- Monitoring.
- Integration services.

These services may be separated when scale, isolation or operational requirements justify the complexity.

## 11.6 Microservices

Doku must not adopt microservices merely because it is intended to become a large platform.

A modular monolith remains the V1 architecture.

Service extraction should be considered only when there is a demonstrated need, such as:
- Independent scaling.
- Independent deployment.
- Strong security isolation.
- Separate team ownership.
- Distinct availability requirements.

# 12. CAPACITY PLANNING

## 12.1 Capacity Dimensions

DokuAI must monitor and plan for:

- Number of businesses.
- Number of users.
- Number of branches.
- Transaction volume.
- Product catalogue size.
- Customer record count.
- Attachment storage.
- Database size.
- Background task volume.
- AI request volume.
- Concurrent AI processing.
- Network throughput.
- Backup size and duration.

## 12.2 Capacity Profiles

The following profiles are planning categories, not guaranteed limits.

### Profile A — Small Business

- One location.
- One to three regular users.
- Small product catalogue.
- Ordinary daily transaction volume.
- Local database.
- Basic reporting.

### Profile B — Growing Business

- One location.
- Several employees.
- Larger catalogue.
- Higher transaction volume.
- More frequent reporting.
- More attachments and printing jobs.

### Profile C — Multi-User Business

- Local server.
- Multiple simultaneous desktop clients.
- PostgreSQL.
- Background workers.
- Centralised backup.
- Shared business records.

### Profile D — Multi-Branch Organisation

- Multiple branches.
- Central organisation management.
- Branch-level access.
- Synchronisation.
- Consolidated reporting.
- Higher availability requirements.

### Profile E — Enterprise

- Large user population.
- Multiple organisations or divisions.
- Advanced integration.
- Distributed services.
- Dedicated infrastructure.
- Advanced monitoring and recovery.

V1 focuses on Profile A.

Profile B may be explored during pilot validation.

Profiles C–E require later engineering and capacity validation.

## 12.3 Capacity Forecasting

DokuAI should collect operational measurements to estimate future infrastructure needs.

Forecasting should consider:
- Average growth.
- Peak activity.
- Seasonal demand.
- Storage growth.
- AI workload growth.
- Backup growth.
- Concurrent usage.

Capacity decisions must be based on measured workloads rather than speculative user counts.

# 13. MONITORING AND PERFORMANCE DIAGNOSTICS

## 13.1 Performance Metrics

Doku should measure relevant indicators.

Desktop:
- Startup duration.
- Screen transition duration.
- UI responsiveness.
- Memory usage.
- Crash frequency.

Backend:
- Request latency.
- Error rate.
- Database query duration.
- Background task duration.
- Queue depth.

Database:
- Database size.
- Query performance.
- Transaction duration.
- Backup duration.
- Storage availability.

AI:
- Request duration.
- Model loading time.
- Provider response time.
- Queue wait time.
- Token or usage cost where applicable.
- Failure rate.

Hardware:
- Printer response.
- Scanner processing.
- File operation duration.

## 13.2 Privacy

Performance telemetry must respect the Privacy and Data Governance Specification.

Prime may receive approved operational telemetry only.

Performance monitoring must not expose customer transactions, private documents or employee activity unnecessarily.

## 13.3 Diagnostics

The Diagnostics Centre should identify:
- Slow operations.
- High resource consumption.
- Database problems.
- Failed background tasks.
- Storage warnings.
- AI provider delays.
- Peripheral failures.

Doku must distinguish measured facts from possible explanations.

# 14. PERFORMANCE TESTING

## 14.1 Test Categories

The testing programme must include:

- Startup testing.
- UI responsiveness testing.
- API latency testing.
- Database query testing.
- Transaction throughput testing.
- Reporting tests.
- File processing tests.
- Printing and scanning tests.
- Background task tests.
- AI latency tests.
- Memory leak testing.
- Long-duration stability testing.
- Resource exhaustion testing.

## 14.2 Representative Test Data

Performance testing must use realistic data volumes.

Test datasets should include:
- Products.
- Customers.
- Suppliers.
- Sales.
- Stock movements.
- Printing jobs.
- Expenses.
- Attachments.
- Audit events.

Small demonstration databases are not sufficient to establish scalability.

## 14.3 Stress Testing

Stress tests should identify system behaviour when:
- Memory becomes constrained.
- Storage becomes nearly full.
- Database operations slow down.
- Background queues grow.
- AI providers become unavailable.
- Network connectivity is interrupted.
- Printers become unavailable.

## 14.4 Soak Testing

Doku should undergo extended operation tests to identify:
- Memory leaks.
- Resource accumulation.
- Database degradation.
- Background task buildup.
- UI instability.
- Repeated failure patterns.

## 14.5 Performance Regression

Performance tests should be repeated after major changes.

A release should not introduce unacceptable performance regressions without an approved explanation and mitigation plan.

# 15. FAILURE AND DEGRADED PERFORMANCE

## 15.1 Graceful Degradation

When optional services become slow or unavailable, core business functions should continue wherever possible.

Examples:
- AI unavailable: ordinary sales continue.
- Internet unavailable: local workflows continue.
- Printer unavailable: jobs remain recorded and queued.
- OCR unavailable: manual document processing remains possible.
- Report generation delayed: transactions continue.
- Prime unavailable: local Doku remains operational.

## 15.2 Timeouts

External requests must use explicit timeout policies.

No external request should be allowed to block the application indefinitely.

## 15.3 Retries

Retries must be controlled.

Financial operations must use idempotency and transaction safeguards to avoid duplicate payments or sales.

## 15.4 Resource Exhaustion

When resources become constrained, Doku should:
- Pause or reduce low-priority tasks.
- Warn the user.
- Preserve active transactions.
- Avoid corrupting business data.
- Provide recovery guidance.

# 16. V1 IMPLEMENTATION SCOPE

## 16.1 Mandatory

- Responsive desktop interface.
- Efficient local API.
- Optimised basic database queries.
- Pagination for large lists.
- Background processing for long-running work.
- Transaction integrity.
- Controlled memory use.
- Resource-aware AI integration.
- Timeouts for external services.
- Basic performance metrics.
- Storage monitoring.
- Graceful failure handling.
- Performance regression testing.

## 16.2 Recommended

- Diagnostics Centre performance view.
- Query profiling tools.
- Background task dashboard.
- Configurable task concurrency.
- Report progress indicators.
- Resource warnings.
- Extended stability tests.

## 16.3 Deferred

- Distributed compute scheduling.
- Enterprise autoscaling.
- Multi-region infrastructure.
- Advanced workload prediction.
- Distributed analytics.
- Large-scale GPU orchestration.
- Kubernetes-based deployment.
- Advanced model-serving clusters.

These capabilities must not be introduced merely for architectural appearance.

# 17. IMPLEMENTATION ROADMAP

## Phase 1 — Desktop and Database Baseline

- Establish reference hardware.
- Measure startup.
- Measure common screen operations.
- Profile database queries.
- Establish UI responsiveness.
- Optimise basic workflows.

## Phase 2 — Business Workflow Performance

- Measure POS operations.
- Measure inventory operations.
- Measure customer searches.
- Measure printing workflows.
- Optimise reports.
- Validate transaction performance.

## Phase 3 — Background Processing

- Establish persistent task records.
- Implement task status.
- Add retry and failure handling.
- Add concurrency limits.
- Move heavy work away from the UI thread.

## Phase 4 — AI Performance

- Measure model loading.
- Measure local inference.
- Measure external provider latency.
- Implement timeouts.
- Implement model routing.
- Add resource controls.

## Phase 5 — Pilot Capacity Validation

- Test representative business data.
- Conduct extended operation tests.
- Validate backup duration.
- Measure storage growth.
- Identify bottlenecks.
- Establish realistic supported hardware.

# 18. PERFORMANCE GOVERNANCE

DokuAI must maintain:

1. Performance Test Register.
2. Reference Hardware Register.
3. Performance Benchmark Results.
4. Capacity Planning Records.
5. Database Query Performance Findings.
6. Background Task Performance Records.
7. AI Model Performance Register.
8. Performance Incident Register.
9. Release Performance Comparison.
10. Capacity Risk Register.

Performance targets must be reviewed as actual pilot usage becomes available.

# 19. FINAL ARCHITECTURAL DECISIONS

| ID | Decision |
|---|---|
| PERF-001 | Doku V1 prioritises responsive local business operations. |
| PERF-002 | The initial release targets a single-computer deployment. |
| PERF-003 | KivyMD UI operations must not be blocked by heavy processing. |
| PERF-004 | The Django backend remains authoritative for business operations. |
| PERF-005 | SQLite is limited to suitable single-node deployments. |
| PERF-006 | PostgreSQL is the proposed database for multi-user deployments. |
| PERF-007 | Large datasets must use pagination or controlled loading. |
| PERF-008 | Long-running operations must use background processing. |
| PERF-009 | Background workloads must have resource and concurrency limits. |
| PERF-010 | Financial and inventory integrity take priority over raw speed. |
| PERF-011 | AI processing must not block core business workflows. |
| PERF-012 | AI model routing must consider latency, cost, capability and privacy. |
| PERF-013 | Performance claims must be supported by repeatable measurements. |
| PERF-014 | Doku must scale incrementally using a modular monolith initially. |
| PERF-015 | Microservices must only be introduced when justified by measured needs. |
| PERF-016 | Prime connectivity must not be required for ordinary local operations. |
| PERF-017 | Performance telemetry must respect privacy restrictions. |
| PERF-018 | Resource exhaustion must result in graceful degradation wherever possible. |

# 20. DEFINITION OF DONE

The V1 performance implementation is complete when:

- Reference hardware has been established.
- Startup and UI responsiveness have been measured.
- Core workflows meet validated performance targets.
- Database queries have been profiled.
- Large lists use pagination.
- Heavy processing does not block the UI.
- Background tasks have persistent status.
- Task concurrency is controlled.
- AI requests have timeouts and resource limits.
- Storage warnings are implemented.
- Core workflows survive optional service failures.
- Performance regression tests are established.
- Extended stability tests pass.
- Pilot results support the declared V1 hardware requirements.

# 21. CONCLUSION

Doku must be powerful without becoming unnecessarily heavy.

Its long-term vision includes business intelligence, creative production, autonomous agents, distributed components, multiple branches and enterprise operations. Those capabilities will require substantial computing resources as the ecosystem grows.

However, the first release must remain practical for ordinary businesses using ordinary computers.

The engineering strategy is therefore to build a responsive local foundation, measure actual workloads, optimise the important operations and introduce additional infrastructure only when justified.

The guiding principle is:

Doku must scale because its architecture and engineering are sound, not because unnecessary infrastructure was introduced before it was needed.