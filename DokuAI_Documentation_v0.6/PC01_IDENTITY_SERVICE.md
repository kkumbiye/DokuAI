# PC-01: Doku Identity Service

**Status:** Designed  
**Decision Range:** PC-001–PC-019

## 1. Purpose

Establish universal identity management across Doku.

## 2. Identity Categories

- Human users.
- Business organisations.
- Doku installations.
- Registered devices.
- Software components.
- AI agents.
- External service integrations.

Identity is separate from permission.

## 3. Human Identity

Each person receives a universal Doku identity.

A person may belong to multiple independent businesses.

Business memberships remain separate.

One person may use multiple devices.

Multiple users may use one shared POS computer,
but each must authenticate individually.

Email and telephone numbers are optional identity
attributes rather than mandatory requirements.

## 4. Business Membership

Businesses invite existing Doku users.

Invitations include:
- Business identity.
- Proposed role.
- Invitation token.
- Expiry.
- Acceptance or rejection.

Membership is established only after acceptance.

Removing membership does not delete the universal
human identity.

## 5. Authentication

Supported authentication methods:

- Password.
- Passwordless authentication.
- Configurable MFA.
- Employee PIN for local access.
- Device authentication.
- Recovery credentials.
- Future passkey support.

PIN authentication is intended for convenient
local access and is not equivalent to strong
authentication for sensitive operations.

## 6. Sessions

Support:

- Multiple sessions.
- Session inspection.
- Session revocation.
- Expiry.
- Idle locking.
- Device trust.
- Suspicious authentication detection.

## 7. Offline Authentication

Support bounded offline authentication using
secure local credentials and cached policies.

Revocations must reconcile when connectivity returns.

Sensitive operations may require online verification.

## 8. Device Identity

Each registered installation/device has a unique
Doku identity and revocable credentials.

Device registration, employee account creation
and business membership are separate processes.

## 9. AI Agent Identity

AI agents receive independent identities.

Agents must not borrow human credentials or
inherit creator privileges.

Agents cannot grant themselves permissions.

## 10. Emergency Access

Support controlled recovery access with:

- Additional verification.
- Limited authority.
- Explicit configuration.
- Notifications.
- Expiry.
- Audit records.

Emergency access does not provide unrestricted
business data access.

## 11. Security Integration

Integrate identity security events with the
Doku Trust Ledger.

Stronger verification is required for sensitive
operations.