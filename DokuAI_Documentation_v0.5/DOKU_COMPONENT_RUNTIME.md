# Doku Component Runtime (DCR)

**Version:** 0.5  
**Status:** Technical architecture

## 1. Purpose

Doku Component Runtime manages component installation, loading, execution, monitoring, resource allocation, recovery and lifecycle operations.

It enables components to operate independently without receiving unrestricted control over Doku.

## 2. Runtime Services

The runtime contains the following logical services:

1. Component Loader.
2. Component Registry.
3. Runtime Manager.
4. Component Sandbox.
5. Resource Manager.
6. API Gateway.
7. Communication Broker.
8. Runtime Monitor.

These are logical service boundaries and do not necessarily require eight independent processes.

## 3. Component Package

The official distribution format is the Doku Component Package (DCP).

Illustrative structure:

    inventory-manager.dcp
    |
    +-- manifest.yaml
    +-- component/
    +-- assets/
    +-- resources/
    +-- permissions/
    +-- dependencies/
    +-- documentation/
    +-- signatures/

Packages must declare identity, version, dependencies, compatibility, permissions and publisher information.

## 4. Execution Models

### 4.1 Native Doku Components

Trusted components developed and maintained by DokuAI.

They may receive privileged platform access where necessary and explicitly controlled.

### 4.2 Isolated Extension Components

Third-party and optional components execute within controlled environments.

They access Doku services through approved APIs.

### 4.3 External Service Components

Components that connect to external services.

They operate through approved integration interfaces and controlled credentials.

## 5. Execution Locations

Doku supports:

- Local execution.
- Central execution.
- Cloud execution.

Execution location depends on component requirements, business hosting choices, data permissions and available resources.

## 6. Background Execution

The Doku Background Execution Engine (DBEE) supports:

- Continuous execution.
- Event-driven execution.
- Scheduled execution.

Background execution requires declared permissions, resource limits and lifecycle controls.

## 7. Component Isolation

Isolation controls include:

- Process isolation.
- Filesystem restrictions.
- Network restrictions.
- Memory limits.
- CPU limits.
- Credential isolation.
- API restrictions.

A Python virtual environment provides dependency separation, not security isolation.

Third-party code requires stronger execution boundaries.

## 8. Resource Management

Doku monitors:

- CPU.
- Memory.
- Storage.
- Active processes.
- GPU usage where relevant.
- Execution queues.

Proposed execution priorities:

1. Critical.
2. High.
3. Normal.
4. Background.

Essential business operations must be protected from nonessential resource-intensive workloads.

## 9. Failure Management

The runtime must detect and manage:

- Component crashes.
- Resource exhaustion.
- Dependency failures.
- Compatibility failures.
- Security violations.

A component failure should not automatically crash the entire Doku application.

## 10. Updates and Rollback

Component updates require:

- Package validation.
- Signature verification.
- Dependency validation.
- Compatibility testing.
- State backup where appropriate.
- Health checks.
- Recovery planning.

Rollback must account for data migrations and compatibility.

## 11. Lifecycle

Supported lifecycle operations:

- Registration.
- Installation.
- Activation.
- Execution.
- Monitoring.
- Suspension.
- Updating.
- Recovery.
- Uninstallation.

Business records must remain separate from component installation files.

## 12. Runtime Administration Centre

Authorised administrators can inspect:

- Installed components.
- Running components.
- Component health.
- Resource usage.
- Dependencies.
- Security status.
- Updates.
- Recovery operations.
- Deployment across nodes.