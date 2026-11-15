# Doku Version 1 Deployment Strategy

## 1. Deployment Objective

Deliver Doku incrementally, beginning with a single-computer prototype and expanding only after the essential workflows are stable.

## Stage A — Developer Prototype

Environment:

- One computer.
- KivyMD desktop application.
- Local Django backend.
- SQLite where suitable.
- Local file storage.
- Internal components.

Objective:

Demonstrate the core business workflows.

## Stage B — Real-Business Pilot

Deploy to a controlled stationery and printing business environment.

Test:

- Customer records.
- Product catalogue.
- Sales.
- Stock.
- Printing jobs.
- Quotations.
- Payments.
- Reports.
- Backup and restoration.

Use appropriate protection for real business records.

## Stage C — Multi-User LAN

After single-computer workflows are stable:

- Deploy a local server.
- Use PostgreSQL.
- Connect multiple desktop clients.
- Test concurrent access.
- Test role permissions.
- Test network interruptions.
- Test recovery.

## Stage D — Public Release

Provide:

- Installer.
- Onboarding.
- User guides.
- Update mechanism.
- Backup and restore.
- Support process.
- Issue reporting.

Release only after acceptance and security criteria pass.

## 2. Operating Systems

Windows is the likely first desktop target, subject to validation with the pilot business.

Linux server support is a candidate for LAN deployment.

macOS support may follow when justified by demand and testing capacity.

## 3. Data Migration

Provide documented:

- Import procedures.
- Export procedures.
- Migration procedures.
- Upgrade procedures.

Test upgrades against representative business data.

## 4. Operational Responsibilities

For each deployment tier, define:

- Supported hardware.
- Minimum requirements.
- Backup responsibilities.
- Update policy.
- Support arrangements.
- Known limitations.