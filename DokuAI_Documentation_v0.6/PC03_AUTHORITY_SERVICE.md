# PC-03: Doku Authority Service

**Status:** Designed  
**Decision Range:** PC-036–PC-051

## 1. Purpose

Evaluate and enforce authority across Doku.

## 2. Authority Architecture

Use combined:

- Role-Based Access Control (RBAC).
- Policy-Based Access Control (PBAC).

A central logical Authority Evaluation Engine
coordinates policy evaluation.

Actual enforcement remains at execution boundaries.

## 3. Permission Actions

Support granular actions:

- Discover.
- View.
- Create.
- Edit.
- Delete.
- Execute.
- Prepare.
- Approve.
- Publish.
- Export.
- Configure.
- Administer.

## 4. Scope

Permissions may apply to:

- Business.
- Subsidiary.
- Division.
- Region.
- District.
- Branch.
- Department.
- Team.
- Individual records.

## 5. Roles

Businesses can create custom roles and templates.

A person may hold multiple roles.

Permission composition must be explicit.

## 6. Delegation

Support temporary and permanent delegation.

Delegation records include:

- Delegator.
- Recipient.
- Scope.
- Authority.
- Limits.
- Effective dates.
- Conditions.

Onward delegation is prohibited unless explicitly
authorised.

## 7. Approval Matrices

Support approval rules based on:

- Action.
- Amount.
- Currency.
- Business unit.
- Risk.
- Required approvers.

Financial thresholds are configurable.

## 8. Separation of Duties

Support policies preventing individuals or agents
from approving their own consequential actions.

## 9. AI Agent Authority

Agents have independent permissions.

They cannot inherit creator privileges or modify
their own authority.

## 10. Component Authority

Third-party components declare permissions.

Runtime enforcement prevents unauthorised access.

## 11. Offline Authority

Support signed, integrity-protected policy snapshots
with version tracking and expiry.

Sensitive actions may require online verification.

## 12. Evaluation Outcomes

- ALLOW.
- DENY.
- REQUIRE_APPROVAL.
- REQUIRE_STEP_UP.
- REQUIRE_ONLINE.
- DEFER.

## 13. Administration

Establish Doku Authority Centre.

Integrate significant authority changes and
decisions with Trust Ledger.