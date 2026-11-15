# Security Model

## Threat posture

Doku V1 runs entirely on one computer: the Django API binds `127.0.0.1` only (loopback), SQLite lives on the same machine, and no cloud service participates in core operations. The attack surface is therefore local users of the same machine, not the internet.

## Controls in V1

- **Authentication:** JWT (djangorestframework-simplejwt). Access tokens 15 minutes, refresh 7 days, rotation with blacklist on rotation and logout. Passwords use Django's PBKDF2 hasher; dev fallback SECRET_KEY only when `DOKU_ENVIRONMENT=development` — production settings refuse to boot without a real key, real hosts, and DEBUG off.
- **Authorization:** every request resolves a `BusinessContext` (active membership + optional branch + effective permission codes from `UserRoleAssignment`). ViewSets declare required permission codes (`module.action`); permission checks run server-side after authentication. Branch-limited role assignments only apply in matching branches.
- **Business isolation:** all business queries filter on `business_id` from the resolved context — a user of business A can never read or write business B's data, even with a crafted UUID.
- **Immutable records:** audit events forbid updates and deletes; posted journals are only reversible; stock movements are append-only.
- **Idempotency:** `Idempotency-Key` header keys request retries (`idempotency_records` with request fingerprint); conflicting reuse rejected.
- **Uploads:** size-capped by `DOKU_MAX_UPLOAD_BYTES` (25 MB), checksummed (sha256), stored outside the web root under `STORAGE_ROOT/<business_id>/...`.
- **Audit:** `audit_events` record actor (human/system/AI/integration), action, entity, outcome, correlation id (request id) — separate from application logs.

## Deliberate V1 limitations

- No HTTPS/SSL configuration (loopback only); production hardening exists in `config/settings/production.py` for the V1.2 networked deployment.
- No rate limiting beyond DRF defaults; no CAPTCHA; no MFA. Single-machine V1 accepts this.
- No cloud sync, no external payment providers, no bank integrations — hence no external credential handling beyond `integration_configurations` placeholders.
- KivyMD desktop has no OS accessibility bridge; screen-reader support is a documented V1 limitation.
