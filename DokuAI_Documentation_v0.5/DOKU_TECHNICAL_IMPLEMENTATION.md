# Doku Technical Implementation Architecture

**Version:** 0.5  
**Status:** Technology direction

## 1. Purpose

This document establishes the initial software technology direction for Doku.

The architecture is Python-first and separates user interfaces, backend services, component execution and distributed infrastructure.

## 2. Primary Technology Direction

| Layer | Technology |
|---|---|
| Desktop Interface | KivyMD |
| Backend | Django |
| Backend APIs | Django REST Framework |
| Initial SDK Language | Python |
| Web Applications | Django-supported architecture |
| Local Database | SQLite |
| Central Database | PostgreSQL |
| API Communication | HTTP and gRPC candidates |
| Real-time Communication | Django Channels candidate |
| Background Processing | Celery candidate |
| Message Broker | Redis or alternative |
| Component Isolation | OS process isolation and containers |
| Component Packaging | DCP |

All supporting technology choices remain subject to evaluation.

## 3. KivyMD and Django

KivyMD is the primary desktop interface framework.

Django is the primary backend framework.

KivyMD communicates with Django through approved APIs.

Business logic, authoritative validation and permissions belong to backend services rather than desktop UI code.

## 4. Independent Web Architecture

Django can independently power web applications.

Potential applications:

- Owner dashboards.
- Employee portals.
- Supplier portals.
- Customer portals.
- Developer portals.
- Remote administration.

Desktop and web interfaces share business services.

## 5. Local Django Backend

Every Doku installation receives its own local backend services.

The local backend supports appropriate offline operations.

Not every installation needs to run every Doku service.

Services may be deployed locally, centrally or in cloud environments.

## 6. Component Runtime Separation

Django must not become an unrestricted component execution environment.

Third-party components execute through Doku Component Runtime in controlled environments.

Django provides application APIs and management interfaces.

## 7. Process Architecture

The proposed architecture separates:

- Doku Core Services.
- Component Processes.
- Background Workers.
- Platform Services.
- Data Services.

A multi-process architecture protects essential application functions from extension failures.

## 8. Data Architecture

Three logical storage categories:

### Business Data

Products, sales, customers, employees, inventory and financial records.

### Component Registry and Configuration

Installed components, versions, dependencies, permissions and configuration.

### Execution State

Task records, leases, checkpoints, attempts and recovery information.

## 9. Background Processing

Candidate technologies include Celery and Redis.

These may support appropriate background workloads but do not replace the complete Doku Background Execution Engine or DDEL.

Important tasks require persistent state and reliable recovery.

## 10. Cross-Platform Support

The architecture separates platform-independent services from operating-system-specific integrations.

Potential platforms:

- Windows.
- Linux.
- macOS, subject to market and engineering evaluation.

Hardware access, printers, scanners, USB and process isolation require platform-specific adapters.

## 11. Deployment Configurations

### Doku Desktop

Single-computer installation with local services.

### Doku Business Server

Central business environment with authorised branch nodes.

### Doku Hybrid/Cloud

Combination of local services, central infrastructure and approved cloud services.

## 12. Development Strategy

Implementation should proceed incrementally.

Initial prototype:

1. Component loader.
2. Component registry.
3. Manifest validation.
4. Python SDK.
5. Managed execution.
6. Isolation.
7. Communication.
8. Background execution.
9. Resource management.
10. Package verification.
11. Recovery.
12. Distributed execution.

## 13. Technology Selection Principle

Architectural requirements are established before finalising implementation libraries.

Technology choices must be evaluated for:

- Security.
- Performance.
- Reliability.
- Maintainability.
- Cross-platform support.
- Development complexity.
- Operating costs.