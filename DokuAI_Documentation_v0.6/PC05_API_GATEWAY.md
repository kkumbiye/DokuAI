# PC-05: Doku API Gateway

**Status:** Designed  
**Decision Range:** PC-075–PC-095

## 1. Purpose

Provide standardised and secure communication
between Doku clients, services and integrations.

## 2. API Boundaries

Support:

- Client APIs.
- Internal service APIs.
- Component APIs.
- AI agent APIs.
- Distributed execution APIs.
- External integration APIs.
- Developer APIs.

## 3. API Contracts

Standardise:

- Requests.
- Responses.
- Errors.
- Authentication.
- Validation.
- Pagination.
- Filtering.
- Sorting.
- Versioning.
- Audit information.

## 4. Authentication

Require authenticated identities.

Support human, device, component, agent,
service, node and integration credentials.

Use scoped credentials, expiry, rotation
and revocation.

## 5. Authority

Integrate API authorisation with
Doku Authority Service.

## 6. Third-Party Components

Provide approved APIs only.

Components must declare requested permissions.

No unrestricted database or platform control access.

## 7. Communication

Support synchronous HTTP communication.

Support asynchronous messaging for workflows
and distributed operations.

## 8. Versioning

Use versioned APIs.

Example:

/api/v1/
/api/v2/

Maintain backward compatibility and controlled
deprecation policies.

## 9. Resource Controls

Support configurable:

- Rate limits.
- Request limits.
- Resource quotas.
- Priority levels.

## 10. Real-Time Communication

Support authenticated real-time communication.

Django Channels is a candidate implementation.

## 11. Event Contracts

Establish standard Doku Event Contracts containing
event identity, business identity, source,
timestamp, schema version and payload.

## 12. Monitoring

Monitor API health, failures, performance and
security events.

Private business payloads must not enter
Prime control-plane telemetry.

## 13. Implementation Direction

Django REST Framework is the primary initial
HTTP API implementation.

Support future dedicated gateway infrastructure.

Each installation supports a local API Gateway.

## 14. Developer Access

Approved developers receive documentation,
credentials and sandbox environments.

External applications use controlled integration
frameworks.