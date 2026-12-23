# Doku v0.6 Decision Register

**Architecture:** Doku Platform Core Architecture  
**Version:** 0.6  
**Decision Range:** PC-001–PC-200  
**Status:** Foundational architecture decisions recorded

---

## PC-01 — Identity Service

PC-001 Universal human identity across businesses.
PC-002 Distinct human, business, device, installation,
       component and AI identities.
PC-003 Local-first authentication and offline employee access.
PC-004 Universal Doku Account.
PC-005 Independent business memberships.
PC-006 Context switching between authorised businesses.
PC-007 Independent business security policies.
PC-008 Invitation-based membership.
PC-009 Password and passwordless authentication.
PC-010 Configurable MFA.
PC-011 Individual employee PINs.
PC-012 Trusted, Restricted and Revoked device states.
PC-013 Secure account and ownership recovery.
PC-014 Centralised session management.
PC-015 Configurable offline authentication.
PC-016 Revocation reconciliation.
PC-017 Suspicious authentication detection.
PC-018 Trust Ledger integration.
PC-019 Stronger verification for sensitive operations.

Emergency Access: Controlled, limited, verified,
audited and time-limited recovery authority.

## PC-02 — Organisation Service

PC-020 Permanent Doku Business Identity.
PC-021 Registered and unregistered business profiles.
PC-022 Ownership separate from administration.
PC-023 Multiple independent businesses per account.
PC-024 Parent, subsidiary and holding structures.
PC-025 Multiple branches and regional offices.
PC-026 Configurable departments and operational units.
PC-027 Dynamic organisational hierarchy.
PC-028 Multiple authorised organisational relationships.
PC-029 Separate resource ownership and assignment.
PC-030 Centralised, decentralised and hybrid management.
PC-031 Historical organisational record preservation.
PC-032 No automatic permissions from organisational relationships.
PC-033 Multiple independent businesses under common ownership.
PC-034 Multiple trading activities under one business.
PC-035 Separate trading configurations and reporting.

## PC-03 — Authority Service

PC-036 Central Authority Evaluation Engine.
PC-037 Configurable RBAC.
PC-038 Granular action permissions.
PC-039 Organisational and resource scope.
PC-040 Multiple roles per person.
PC-041 Custom roles and reusable templates.
PC-042 Temporary and permanent delegation.
PC-043 Configurable approval matrices.
PC-044 Separation of duties.
PC-045 Independent AI agent authority.
PC-046 Runtime-enforced component permissions.
PC-047 Bounded offline authority evaluation.
PC-048 Step-up authentication.
PC-049 Doku Authority Centre.
PC-050 Trust Ledger integration.
PC-051 Combined RBAC and PBAC.

## PC-04 — Data Service

PC-052 Universal Doku Data Service.
PC-053 Structured, semi-structured, unstructured and operational data.
PC-054 Relational databases for structured business data.
PC-055 SQLite local and PostgreSQL multi-user/cloud.
PC-056 Local, Cloud and Hybrid hosting.
PC-057 Strict business data isolation.
PC-058 Business-specific encryption keys.
PC-059 Standardised data access APIs.
PC-060 No unrestricted third-party database access.
PC-061 File/object storage abstraction.
PC-062 Data versioning and historical records.
PC-063 Configurable retention and archival.
PC-064 Backup and recovery management.
PC-065 Complete data export and migration.
PC-066 Data search and indexing.
PC-067 Data integrity validation.
PC-068 Data Schema Registry.
PC-069 Prime control-plane separation.
PC-070 Doku Business Data Package.
PC-071 Doku Recovery Centre.
PC-072 Hybrid business database isolation.
PC-073 Unified permission-controlled Data Access API.
PC-074 Business-configurable backup policies.

## PC-05 — API Gateway

PC-075 Universal API Gateway.
PC-076 Logical API boundaries.
PC-077 Standard API contracts.
PC-078 Authenticated API identities.
PC-079 Authority integration.
PC-080 Internal/external API boundaries.
PC-081 Declared component permissions.
PC-082 Synchronous communication.
PC-083 Asynchronous messaging.
PC-084 API versioning.
PC-085 Configurable resource limits.
PC-086 Authenticated real-time communication.
PC-087 Doku Event Contracts.
PC-088 API monitoring and security.
PC-089 Trust integration.
PC-090 Prime telemetry privacy boundary.
PC-091 Django REST Framework initial implementation.
PC-092 Future dedicated gateway support.
PC-093 Local API Gateway per installation.
PC-094 Developer documentation and sandbox.
PC-095 Controlled external integrations.

## PC-06 — Configuration Service

PC-096 Universal Configuration Service.
PC-097 Ten configuration domains.
PC-098 Hierarchical configuration scopes.
PC-099 Controlled inheritance and overrides.
PC-100 Authority integration.
PC-101 Industry-specific Business Profile templates.
PC-102 Customisable business profiles.
PC-103 Reusable templates and presets.
PC-104 Configuration versioning.
PC-105 Controlled rollback.
PC-106 Validation before activation.
PC-107 Approval and deployment workflows.
PC-108 Synchronisation integration.
PC-109 Offline configuration snapshots.
PC-110 Secure AI configuration.
PC-111 Dedicated secrets management.
PC-112 Environment separation.
PC-113 Doku Configuration Centre.
PC-114 Trust Ledger integration.
PC-115 Configurable approval workflows.
PC-116 Configuration export/import.
PC-117 AI configuration recommendations with approval.

## PC-07 — Service Discovery

PC-118 Universal Service Discovery.
PC-119 Unique service instance identities.
PC-120 Local and central registries.
PC-121 Local discovery during cloud outages.
PC-122 Authenticated registration.
PC-123 Renewable registration leases.
PC-124 Standard health states.
PC-125 Dynamic discovery and policy routing.
PC-126 Local, central and cloud discovery.
PC-127 Dependency classifications.
PC-128 DDEL integration.
PC-129 Authenticated service communication.
PC-130 Discovery separate from permission enforcement.
PC-131 Restricted registry visibility.
PC-132 Doku Service Discovery Centre.
PC-133 Trust Ledger integration.
PC-134 Offline local discovery.
PC-135 Controlled automatic service recovery.
PC-136 AI service placement recommendations.

## PC-08 — Synchronisation Service

PC-137 Universal Synchronisation Service.
PC-138 Local-first business data.
PC-139 Local, central and branch synchronisation.
PC-140 Data-category-aware synchronisation.
PC-141 Unique change identities.
PC-142 Idempotent processing.
PC-143 Durable incoming/outgoing queues.
PC-144 Conflict classifications.
PC-145 No silent loss of valid transactions.
PC-146 Immutable history and append-only movements.
PC-147 Configurable synchronisation priorities.
PC-148 Bandwidth management and resumable transfers.
PC-149 File and creative project synchronisation.
PC-150 Configuration integration with PC-06.
PC-151 Offline operation and delayed synchronisation.
PC-152 Dead-letter handling and recovery.
PC-153 Authenticated and encrypted channels.
PC-154 Business isolation and Prime separation.
PC-155 Doku Synchronisation Centre.
PC-156 Trust Ledger integration.
PC-157 Hybrid synchronisation topology.
PC-158 Business-configurable conflict policies.
PC-159 Configurable synchronisation history retention.

## PC-09 — Trust Service

PC-160 Universal Doku Trust Service.
PC-161 Doku Trust Ledger.
PC-162 Tamper-evident ledger protections.
PC-163 Separate identity verification and trust states.
PC-164 Trust evaluation across identity categories.
PC-165 Identity and Authority integration.
PC-166 Central privacy coordination with local enforcement.
PC-167 Prime separation from private business data.
PC-168 Significant AI activity accountability.
PC-169 Component and publisher trust evaluation.
PC-170 Device and installation trust management.
PC-171 Structured incident management.
PC-172 Continuous trust evaluation.
PC-173 Data access and transfer evidence.
PC-174 Configurable retention and evidence export.
PC-175 Doku Trust Centre.
PC-176 Trust and security event integration.
PC-177 Business-controlled Trust Ledger access.
PC-178 Independent Trust Ledger backups/checkpoints.
PC-179 Automated security responses under authorised policies.

## PC-10 — Deployment Service

PC-180 Universal Doku Deployment Service.
PC-181 Single, multi-computer, multi-branch, cloud and hybrid profiles.
PC-182 Awakening and onboarding integration.
PC-183 Modular platform service installation.
PC-184 Independent component deployment.
PC-185 Package signatures and integrity validation.
PC-186 Development, Beta, Stable and LTS channels.
PC-187 Configurable update policies.
PC-188 Compatibility validation.
PC-189 Controlled rollback and recovery.
PC-190 Preservation of business transactions during recovery.
PC-191 Multiple deployment strategies.
PC-192 Deferred deployment for offline installations.
PC-193 Local, Cloud and Hybrid deployment.
PC-194 Hardware and resource suitability assessment.
PC-195 Deployment identity, authority and security.
PC-196 Doku Deployment Centre.
PC-197 Trust Ledger integration.
PC-198 Business-controlled deployment policies.
PC-199 Reusable, editable and versioned deployment templates.
PC-200 AI-assisted infrastructure planning with approval.

---

## Decision Status

PC-001 through PC-200 are recorded as confirmed
architectural decisions.

Implementation technologies and detailed technical
specifications remain subject to engineering validation.

No decision should be silently changed. Future
architectural changes must be documented through
a versioned decision amendment.