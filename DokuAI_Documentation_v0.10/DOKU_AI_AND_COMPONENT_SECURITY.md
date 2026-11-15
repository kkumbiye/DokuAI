# Doku AI & Component Security

## 1. AI Security

AI requests pass through:

- Identity.
- Authority.
- Orchestration.
- Privacy Gateway.
- Applicable security policies.

Models may propose or generate outputs.

Trusted Doku services validate, authorise and execute actions.

## 2. AI Restrictions

AI must not:

- Grant itself permissions.
- Bypass business authority.
- Transfer private data to unapproved providers.
- Silently change financial records.
- Make prohibited employment decisions.
- Change business ownership.
- Execute consequential actions without required approval.

## 3. Model Governance

Models must be evaluated for:

- Provenance.
- Commercial licence.
- Security.
- Performance.
- Hardware requirements.
- Privacy.
- Cost.
- Suitability.

Approved models are maintained in a controlled model registry.

## 4. Component Security

Components must declare:

- Identity.
- Publisher.
- Version.
- Dependencies.
- Permissions.
- Data access.
- Network requirements.
- Execution model.
- Resource requirements.

Packages must be signed and integrity-checked.

## 5. Component Isolation

Third-party components must run in isolated environments with least privilege.

A Python virtual environment provides dependency isolation. It is not a security sandbox.

Security isolation requires operating-system process controls, filesystem and network restrictions, and appropriate sandbox or container mechanisms.

## 6. Software Supply Chain

Doku should implement:

- Dependency lockfiles.
- Vulnerability scanning.
- Software bills of materials where feasible.
- Controlled updates.
- Rollback.
- Component revocation.

## 7. Human Review

Actions affecting money, permissions, external publication or sensitive records must pass defined authority and approval checks.