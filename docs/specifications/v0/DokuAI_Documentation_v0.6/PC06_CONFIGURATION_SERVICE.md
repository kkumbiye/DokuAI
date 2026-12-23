# PC-06: Doku Configuration Service

**Status:** Designed  
**Decision Range:** PC-096–PC-117

## 1. Purpose

Manage configuration across all Doku environments.

## 2. Configuration Domains

- Platform.
- Business.
- Organisation.
- Branch.
- User.
- Device.
- Component.
- AI.
- Workspace.
- Environment.

## 3. Hierarchical Configuration

Support controlled inheritance and authorised overrides.

Mandatory security and financial policies cannot
be bypassed by lower-level settings.

## 4. Business Profiles

Provide industry-specific starting configurations:

- Stationery and Printing.
- Supermarket.
- Trade Store.
- Wholesale.
- Hardware.
- Restaurant.
- Clothing Retail.
- General Retail.

Profiles remain customisable.

## 5. Templates

Support reusable templates and presets.

## 6. Versioning

Maintain configuration history and versions.

Support controlled rollback and recovery.

Configuration rollback must not roll back
business transactions.

## 7. Validation

Validate configurations before activation.

Support review, approval and deployment workflows.

## 8. Synchronisation

Integrate with PC-08.

Offline installations use valid local configuration
snapshots until authorised updates are available.

## 9. AI Configuration

Manage:

- AI providers.
- Model selection.
- Voice and personality.
- Agent settings.
- AI policies.

Secrets must use a dedicated secure secrets
management mechanism.

## 10. Environments

Separate:

- Development.
- Testing.
- Sandbox.
- Production.

## 11. Administration

Establish Doku Configuration Centre.

Significant changes integrate with Trust Ledger.

## 12. AI Recommendations

Doku AI may analyse operations and recommend
configuration improvements.

Consequential changes require human approval.

## 13. Portability

Support authorised configuration export and import.