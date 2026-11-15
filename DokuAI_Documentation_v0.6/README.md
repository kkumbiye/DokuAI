# Doku Platform Core Architecture

**Project:** DokuAI  
**Product:** Doku  
**Architecture:** Doku Platform Core Architecture (DPCA)  
**Version:** 0.6  
**Status:** Foundational architecture design completed  
**Decision Register:** PC-001–PC-200

---

## 1. Overview

Doku Platform Core Architecture defines the foundational
services required to operate the Doku ecosystem.

It establishes the identity, organisation, authority, data,
communication, configuration, synchronisation, trust and
deployment infrastructure shared across Doku.

The Platform Core provides the foundation upon which Doku
Business Services, Doku Creative Studio, Doku Intelligence
Platform, Doku Agent Studio, Doku Component Framework and
other Doku capabilities operate.

## 2. Ten Foundational Services

1. Doku Identity Service.
2. Doku Organisation Service.
3. Doku Authority Service.
4. Doku Data Service.
5. Doku API Gateway.
6. Doku Configuration Service.
7. Doku Service Discovery.
8. Doku Synchronisation Service.
9. Doku Trust Service.
10. Doku Deployment Service.

## 3. Architectural Objectives

- Universal business identity.
- Flexible organisational structures.
- Granular authority and permission management.
- Secure and isolated business data.
- Standardised API communication.
- Hierarchical configuration management.
- Dynamic service discovery.
- Local-first synchronisation.
- Trust, security and accountability.
- Modular software deployment.
- Local, cloud and hybrid infrastructure.
- Multi-branch and distributed operation.

## 4. Foundational Principles

### Business Independence
Businesses control their data, users, permissions,
hosting arrangements and operational configurations.

### Local-First Operation
Essential business operations must remain functional
during internet or cloud outages.

### Security by Design
Identity, authority, encryption and trust controls
must apply across all execution environments.

### Modular Architecture
Services are independently managed and communicate
through defined interfaces.

### Business Scalability
Doku supports single-computer businesses through
to large multi-branch organisations.

### Privacy
Doku Prime must not receive unrestricted access
to private customer business information.

### Interoperability
Desktop, web, mobile and other authorised clients
use shared business services and APIs.

## 5. Technology Direction

Confirmed foundational technology choices:

- Python.
- KivyMD desktop interface.
- Django backend.
- Django REST Framework APIs.
- Local Django backend for Doku installations.
- Independent Django-powered web applications.
- Separate component execution and isolation architecture.

Specific databases, brokers, runtime technologies and
infrastructure products remain subject to implementation
evaluation.

## 6. Architecture Status

The ten foundational service domains have completed
their initial architectural design.

This does not mean implementation has been completed.

Implementation specifications, detailed API contracts,
database schemas, security testing and deployment
engineering remain future work.

## 7. Documentation Classification

Every architectural statement should be classified as:

- CONFIRMED: Explicitly accepted by the user.
- PROPOSED: Recommended design not yet explicitly accepted.
- UNRESOLVED: Requires further investigation or decision.
- IMPLEMENTATION: Technical implementation detail
  requiring validation during development.

## 8. Next Architectural Milestone

Following DPCA, the next milestone should establish
the integration architecture connecting the ten
Platform Core services with the wider Doku ecosystem.