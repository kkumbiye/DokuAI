# PC-07: Doku Service Discovery

**Status:** Designed  
**Decision Range:** PC-118–PC-136

## 1. Purpose

Identify, register and monitor available Doku services.

## 2. Registry Architecture

Support local and central service registries.

Local discovery continues during cloud outages
using valid local registry information.

## 3. Service Identity

Each service instance has a unique identity.

Registration includes:

- Service ID.
- Business ID.
- Node identity.
- Instance identity.
- Version.
- API version.
- Endpoint.
- Capabilities.
- Dependencies.
- Execution location.
- Security identity.

## 4. Registration

Services authenticate before registration.

Registrations use renewable leases.

Expired or invalid registrations are treated
as unavailable.

## 5. Health States

- Starting.
- Registering.
- Healthy.
- Degraded.
- Busy.
- Unavailable.
- Maintenance.
- Unresponsive.
- Stopped.
- Revoked.

## 6. Discovery and Routing

Routing considers:

- Authority.
- Locality.
- Availability.
- Compatibility.
- Connectivity.
- Capacity.
- Latency.
- Cost.
- Privacy policy.

## 7. Deployment Locations

Support local, central and cloud discovery.

## 8. Dependencies

Support:

- Mandatory dependencies.
- Optional dependencies.
- Conditional dependencies.
- Fallback dependencies.

## 9. Distributed Execution

Integrate with DDEL.

Failover must respect execution ownership,
leases, fencing and recovery policies.

## 10. Security

Discovery does not grant permission.

Registry visibility is restricted by identity
and organisational scope.

Service-to-service communication must be authenticated.

## 11. Recovery

Support automatic service recovery with restart
limits, backoff and failure monitoring.

## 12. Administration

Establish Doku Service Discovery Centre.

Significant registration, revocation and security
events integrate with Trust Ledger.

## 13. AI Assistance

Doku AI may recommend service placement
and workload optimisation.

Actual changes require authorised deployment
and execution controls.