# Doku Network, Device & Video Security

## 1. Network Trust

Doku nodes and services must authenticate each other.

Requirements include:

- Encrypted communication.
- Scoped credentials.
- Certificate and key lifecycle controls.
- Credential revocation.
- Restricted service exposure.

## 2. Device Security

Devices must be registered and managed according to their responsibilities.

Doku should support:

- Device identity.
- Access restrictions.
- Security-state monitoring.
- Device revocation.

## 3. External Drives

External drives are untrusted by default.

Doku must:

- Disable autorun where supported.
- Scan before opening or executing files.
- Avoid automatic execution.
- Request approval for sensitive operations.
- Support safe removal.

## 4. File Safety

AI must not silently delete, move or rename files.

File operations require:

- Preview.
- Approval.
- Recoverability.
- Audit records.

## 5. Printers and Scanners

Device integrations use supported operating-system interfaces and vendor drivers.

Doku must accurately report device availability and failures.

## 6. CCTV and NVR

CCTV access must be:

- Authenticated.
- Authorised.
- Encrypted.
- Scoped.
- Auditable.

Cameras must not be exposed directly to the public internet.

Use a secured gateway or compatible NVR integration.

## 7. Video and Employee Privacy

Doku must not support covert recording or hidden employee monitoring.

Camera coverage, access rules, retention and authorised purposes must be transparent.

Facial recognition and employee scoring are not default capabilities.

## 8. Vehicle and Location Tracking

Tracking must be transparent and governed by business policy.

Policies define:

- Tracking periods.
- Access permissions.
- Retention.
- Permitted purposes.
- Audit requirements.