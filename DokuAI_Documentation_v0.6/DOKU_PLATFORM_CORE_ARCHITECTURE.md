# Doku Platform Core Architecture

**Version:** 0.6  
**Status:** Foundational design completed

## 1. Purpose

The Doku Platform Core provides universal infrastructure
for all Doku installations, services and components.

It coordinates identity, organisation, authority, data,
APIs, configuration, discovery, synchronisation,
trust and deployment.

## 2. Logical Architecture

Doku Clients
    |
    v
Doku Platform API
    |
    v
Doku Platform Core
    |
    +-- Identity Service
    +-- Organisation Service
    +-- Authority Service
    +-- Data Service
    +-- API Gateway
    +-- Configuration Service
    +-- Service Discovery
    +-- Synchronisation Service
    +-- Trust Service
    +-- Deployment Service
    |
    v
Business Services and Component Runtime
    |
    v
Doku Network

## 3. Service Responsibilities

### Identity
Identifies users, businesses, devices, installations,
components, AI agents and integrations.

### Organisation
Manages businesses, ownership, subsidiaries, branches,
departments and organisational relationships.

### Authority
Evaluates permissions, delegation, approval limits,
separation of duties and execution authority.

### Data
Provides secure data storage, access, isolation,
versioning, retention, backup and portability.

### API Gateway
Provides standardised and controlled communication
between clients, services, components and integrations.

### Configuration
Manages hierarchical platform, business, branch,
device, component, AI and workspace configurations.

### Service Discovery
Registers, discovers and monitors available services
across local, central and cloud environments.

### Synchronisation
Maintains business data consistency across authorised
installations and supports offline operation.

### Trust
Maintains accountability, audit evidence, privacy
enforcement and security incident management.

### Deployment
Manages installation, activation, updates, recovery
and infrastructure expansion.

## 4. Architectural Relationships

Identity establishes who or what is acting.

Organisation establishes where the actor belongs.

Authority determines what the actor may do.

Data provides controlled access to business information.

API Gateway provides communication boundaries.

Configuration defines operational settings.

Service Discovery identifies available services.

Synchronisation exchanges and reconciles information.

Trust records and evaluates security and accountability.

Deployment manages the software and services themselves.

## 5. Distributed Architecture

Platform services may operate locally, centrally or
in cloud infrastructure.

Not every installation needs every service.

Deployment profiles determine which services are active.

Local services must support essential operations during
connectivity failures where technically feasible.

## 6. Privacy Boundary

Doku Prime operates the ecosystem control plane.

Private business information remains in the authorised
business data environment.

Technical telemetry must be classified and approved
before leaving the business environment.

## 7. Architecture Principles

- No unrestricted third-party database access.
- No implicit permission inheritance.
- No silent loss of valid transactions.
- No unrestricted AI agent authority.
- No cloud dependency for essential local operations.
- No software rollback that destroys business transactions.
- No assumption that service discovery grants permission.
- No assumption that registration establishes trust.

## 8. Completion Status

The ten foundational service domains have completed
their initial architectural design.

Implementation and integration specifications remain
future milestones.