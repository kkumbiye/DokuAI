# DOKU V1 PRIVACY, DATA GOVERNANCE AND DATA LIFECYCLE IMPLEMENTATION SPECIFICATION

Version: 1.0
Product: Doku
Company: DokuAI
Status: Proposed V1 Implementation Baseline

---

# 1. PURPOSE

This document defines how Doku collects, processes, stores, accesses, transfers, protects, retains, exports and deletes data.

Privacy and data governance are foundational requirements of Doku. They must be incorporated into the platform architecture, business workflows, AI infrastructure, desktop application, integrations and future cloud services.

Doku must provide businesses with meaningful control over their information while allowing authorised users and services to perform legitimate business operations.

This specification establishes:

- Data ownership and stewardship.
- Data classification.
- Data collection and processing rules.
- Data minimisation.
- Privacy and consent controls.
- Local and cloud data boundaries.
- Doku Prime privacy restrictions.
- AI data processing controls.
- Data access and isolation.
- Data retention and deletion.
- Data export and portability.
- Backup and recovery privacy.
- Audit and accountability.
- Third-party data processing.
- Privacy incident management.
- V1 implementation requirements.

This document defines engineering and governance requirements. It is not a legal opinion or a declaration of compliance with any particular country's legislation.

DokuAI must obtain appropriate legal advice and verify applicable requirements before commercial deployment in Papua New Guinea or other jurisdictions.

---

# 2. PRIVACY AND DATA GOVERNANCE PRINCIPLES

Doku must follow the principles below.

## 2.1 Business Data Ownership

Businesses retain ownership and control of their business records, subject to applicable law and third-party rights.

DokuAI provides the software and infrastructure that enable businesses to manage their information.

DokuAI must not treat customer business data as its own commercial asset.

## 2.2 Privacy by Design

Privacy requirements must be considered during:

- Product design.
- Database design.
- API development.
- Component development.
- AI integration.
- Cloud infrastructure development.
- Third-party integration.
- Testing.
- Deployment.
- Maintenance.

Privacy must not be treated as an optional feature added after development.

## 2.3 Data Minimisation

Doku must collect and process only the information reasonably required for a defined purpose.

For example, a printing business may need a customer's name and telephone number to manage an order. It should not require unrelated personal information.

## 2.4 Purpose Limitation

Information collected for one purpose must not automatically be reused for unrelated purposes.

For example:

- Customer information collected for order fulfilment must not automatically become marketing data.
- Employee attendance information must not automatically become employee performance intelligence.
- Business transaction data must not automatically become AI model training data.

Any additional use must have an appropriate legal basis, authority and transparency.

## 2.5 Least-Privilege Access

Users, components, AI agents and services must only access information necessary for their authorised responsibilities.

## 2.6 Transparency

Doku must explain:

- What information is collected.
- Why it is collected.
- Where it is stored.
- Which services can access it.
- Whether it leaves the local installation.
- How long it is retained.
- How it can be exported or deleted.

## 2.7 Accountability

Important data operations must be attributable to an authenticated user, component, agent or service.

## 2.8 Data Portability

Businesses must be able to retrieve their records in documented, usable formats.

Doku must not deliberately make customer data inaccessible to encourage continued subscription or use.

## 2.9 Secure Deletion

When information is no longer required and deletion is authorised, Doku must remove it according to the applicable retention and backup lifecycle.

## 2.10 Privacy-Preserving Intelligence

Doku's intelligence capabilities must operate within defined data permissions.

AI capabilities do not create additional rights to access, retain, transfer or reuse information.

---

# 3. DATA OWNERSHIP AND STEWARDSHIP

## 3.1 Data Ownership Model

Doku must distinguish between the following categories.

| Data Category | Ownership / Rights |
|---|---|
| Business transactions | Customer business |
| Customer records | Customer business, subject to individual rights and law |
| Supplier records | Customer business, subject to applicable rights |
| Inventory records | Customer business |
| Financial records | Customer business, subject to legal obligations |
| Employee records | Customer business, subject to employee rights and applicable law |
| Business documents | Customer business or their respective rights holders |
| Customer-created designs | Customer or applicable creator, subject to third-party rights |
| Doku source code | DokuAI or applicable rights holder |
| Doku platform configuration | DokuAI, with customer-specific configuration rights |
| Third-party component IP | Respective component developer or rights holder |
| Operational telemetry | Governed by DokuAI's disclosed service and privacy policies |
| AI-generated outputs | Determined by applicable terms, licences and third-party rights |

Data ownership must not be confused with permission to access or process data.

DokuAI may provide software that processes business records without becoming the owner of those records.

## 3.2 Data Stewardship

Each Doku installation must have an identifiable business owner or authorised administrator.

The business owner is responsible for:

- Assigning authorised users.
- Configuring roles and permissions.
- Approving access to sensitive records.
- Establishing business retention settings where permitted.
- Authorising data exports.
- Authorising integrations.
- Managing employee access.
- Approving external data transfers.
- Reviewing significant privacy and security events.

DokuAI is responsible for:

- Protecting its own infrastructure.
- Maintaining platform security.
- Disclosing its processing activities.
- Controlling DokuAI personnel access.
- Managing third-party processors.
- Maintaining security and privacy documentation.
- Responding to incidents within its operational responsibility.

## 3.3 Shared Responsibility

Doku must make the boundary between customer and DokuAI responsibilities clear.

For locally hosted installations, the customer has greater responsibility for physical device security, local backups and authorised users.

For DokuAI-managed infrastructure, DokuAI has additional responsibilities for infrastructure security, availability and processor management.

A deployment configuration must clearly identify these responsibilities.

---

# 4. DATA CLASSIFICATION

Doku must classify information according to sensitivity and operational importance.

## 4.1 Classification Levels

### Level 1 — Public

Information intended for public access.

Examples:
- Public business website content.
- Published opening hours.
- Public product descriptions.
- Public marketing materials.
- Public contact details.

### Level 2 — Internal

Information intended for authorised business personnel.

Examples:
- Internal procedures.
- Non-sensitive operational notices.
- General staff schedules.
- Internal task descriptions.
- Non-confidential operational reports.

### Level 3 — Confidential

Information that could harm a business or individual if improperly disclosed.

Examples:
- Customer contact details.
- Supplier agreements.
- Sales records.
- Inventory valuations.
- Employee records.
- Customer account balances.
- Business financial reports.
- Internal business plans.

### Level 4 — Restricted

Highly sensitive information requiring additional protection.

Examples:
- Authentication credentials.
- Encryption keys.
- Financial account credentials.
- Security incident evidence.
- Sensitive identity documents.
- Highly confidential business information.
- Sensitive employee or customer information.

## 4.2 Classification Requirements

Each data domain must define:

- Its default classification.
- Who may access it.
- Whether it can be exported.
- Whether it can be transferred to cloud services.
- Whether AI processing is permitted.
- Its retention requirements.
- Its deletion requirements.
- Its audit requirements.

Classification must be enforced through backend services rather than relying only on desktop interface visibility.

## 4.3 Classification Inheritance

Where a document, report or export combines information from multiple classifications, the resulting item must inherit the highest applicable classification unless a validated transformation produces a lower classification.

For example, a report containing confidential customer balances must not automatically be classified as public merely because it is generated by a reporting component.

---

# 5. DATA COLLECTION AND PURPOSE LIMITATION

## 5.1 Collection Requirements

Every major data collection process must have a documented purpose.

Examples:

| Information | Purpose |
|---|---|
| Customer name | Identify customer and manage transactions |
| Customer phone number | Order communication, where authorised |
| Product information | Inventory and sales |
| Supplier information | Procurement |
| Employee account | Authentication and responsibility |
| Sales transaction | Business accounting and reporting |
| Printing job file | Production and fulfilment |
| Device information | Device management and security |
| Application diagnostics | Troubleshooting and reliability |

## 5.2 Collection Notices

Where personal information is collected, Doku should provide appropriate notices explaining:

- What information is requested.
- Why it is needed.
- Whether it is optional.
- How it will be used.
- Whether it will be shared.
- Where further privacy information is available.

Notices should be understandable to ordinary business users.

## 5.3 Optional Information

Optional information must be distinguished from information necessary to complete a workflow.

A user should not be forced to provide unnecessary personal information to use unrelated Doku features.

## 5.4 Sensitive Information

Sensitive information must not be collected casually.

Where a business workflow requires sensitive information, Doku should provide:

- A clear explanation.
- Restricted access.
- Additional protection.
- Defined retention.
- Appropriate audit records.
- Export controls.

---

# 6. CONSENT, AUTHORITY AND LAWFUL PROCESSING

## 6.1 Separate Consent from Business Authority

Doku must distinguish between:

1. A person agreeing to a particular use of their information.
2. A business administrator authorising a system operation.
3. A user having technical permission to perform an operation.
4. A legal basis for processing information.

These are different concepts.

For example, a business owner authorising an AI integration does not automatically establish that every individual's personal information may lawfully be sent to that integration.

## 6.2 Consent Management

Where consent is the appropriate basis for an activity, Doku should record:

- Who gave consent.
- What they agreed to.
- The purpose.
- The date and time.
- The relevant notice or policy version.
- The method of obtaining consent.
- Whether consent was withdrawn.

Consent records must be protected from unauthorised modification.

## 6.3 Withdrawal

Where processing relies on consent, withdrawal must be supported where applicable.

Doku should identify affected workflows and stop future processing that depends on the withdrawn consent, subject to applicable legal obligations and other lawful grounds.

## 6.4 Legal and Regulatory Requirements

DokuAI must not assume that one global consent model satisfies every jurisdiction.

Before deploying Doku commercially, DokuAI must review:

- Applicable privacy legislation.
- Data protection requirements.
- Employment and workplace obligations.
- Financial and accounting record requirements.
- Electronic communications requirements.
- Consumer protection requirements.
- Cross-border transfer rules.
- Sector-specific requirements.

The initial PNG market requires specific local legal review.

---

# 7. DATA LIFECYCLE MANAGEMENT

Doku must manage information throughout its lifecycle.

## 7.1 Lifecycle Stages

1. Collection.
2. Validation.
3. Classification.
4. Storage.
5. Access and processing.
6. Sharing or transfer.
7. Retention.
8. Archival.
9. Export.
10. Deletion or disposal.

Each data domain must define its lifecycle rules.

## 7.2 Data Registration

Where practical, data domains should maintain metadata describing:

- Data type.
- Business ownership.
- Classification.
- Creation date.
- Last modification.
- Source.
- Purpose.
- Retention category.
- Related business or branch.
- Relevant processing restrictions.

## 7.3 Data Provenance

Doku should preserve the origin of important records.

Examples:

- Manually entered by an employee.
- Imported from a spreadsheet.
- Generated by a POS transaction.
- Received from an external integration.
- Created by an authorised AI workflow.
- Imported from a previous software system.

Provenance is particularly important for financial, inventory and customer records.

## 7.4 Data Integrity

Doku must preserve important records through controlled domain services.

Financial transactions, inventory movements and audit events must not be silently overwritten.

Corrections should use appropriate reversal, adjustment or correction workflows.

---

# 8. LOCAL, CLOUD AND HYBRID DATA ARCHITECTURE

## 8.1 Deployment Models

Doku supports three deployment models.

### Local Deployment

Business data is stored and processed within the business's local Doku installation.

Advantages:
- Greater direct control.
- Local operation during internet outages.
- Reduced dependency on cloud connectivity.
- Business data can remain on local infrastructure.

### Cloud Deployment

Business data is hosted on authorised cloud infrastructure.

Advantages:
- Centralised access.
- Easier multi-location operation.
- Centralised backup and administration.
- Easier collaboration across locations.

Cloud deployment requires explicit infrastructure, access, retention and processor controls.

### Hybrid Deployment

Business data is divided between local and authorised cloud environments according to defined policies.

For example:
- Local POS and inventory operations.
- Approved cloud synchronisation.
- Cloud-hosted website.
- Approved cloud AI processing.
- Local financial records with controlled replication.

Hybrid deployment must not result in uncontrolled data duplication.

## 8.2 Data Plane and Intelligence Plane

Doku must maintain a clear architectural distinction.

**Customer Business Data Plane**

Contains:
- Customer records.
- Sales.
- Financial transactions.
- Inventory.
- Supplier information.
- Employee records.
- Business documents.
- Orders.
- Printing jobs.
- Internal communications.

**DokuAI Intelligence Plane**

Contains:
- Doku Prime.
- Intelligence orchestration.
- Model registry.
- Model routing.
- Approved model services.
- Platform management.
- Approved operational telemetry.

The two environments communicate through controlled interfaces.

## 8.3 Doku Prime Boundary

<IMPORTANT: Doku Prime must never receive unrestricted private customer business data.>

This is a foundational Doku architecture requirement.

Doku Prime may receive approved technical and operational information necessary to operate the Doku ecosystem.

Examples of potentially permitted information:
- Doku installation identifier.
- Application version.
- Component versions.
- Operating system category.
- Health status.
- Error codes.
- Resource utilisation.
- Update status.
- Approved usage metrics.
- Service availability information.

The following must not be transferred to Prime by default:
- Customer databases.
- Sales transaction details.
- Financial records.
- Customer contact lists.
- Employee personal records.
- Supplier records.
- Private business documents.
- Printing job contents.
- Authentication secrets.
- Encryption keys.

Any future exception must be explicitly designed, justified, authorised, documented and protected. It must not silently weaken the Prime boundary.

## 8.4 Privacy Gateway

All transfers of customer information to external intelligence services must pass through a Privacy Gateway.

Responsibilities:

- Identify the data being transferred.
- Identify its classification.
- Identify the destination.
- Check the purpose.
- Check business authority.
- Check user consent or other applicable legal basis.
- Apply data minimisation.
- Enforce approved transfer policies.
- Record the transfer decision.
- Block unauthorised transfers.

The Privacy Gateway must fail closed when a required authorisation check cannot be completed.

## 8.5 Local Independence

A business's local Doku installation must remain operational when Doku Prime is unavailable.

Loss of Prime connectivity must not prevent ordinary local business operations.

---

# 9. ACCESS CONTROL AND BUSINESS ISOLATION

## 9.1 Identity-Based Access

All access to protected information must be associated with an authenticated identity.

Identities include:
- Human users.
- Doku installations.
- Devices.
- Internal services.
- Components.
- AI agents.
- External integrations.

## 9.2 Role and Attribute-Based Access

Doku must use the existing Authority Service architecture.

Access decisions may consider:
- User role.
- Business.
- Branch.
- Department.
- Assigned responsibilities.
- Record ownership.
- Data classification.
- Approval authority.
- Session status.
- Device trust.
- Operational context.

## 9.3 Server-Side Enforcement

Permissions must be checked by backend services.

Hiding a button or screen is not sufficient security.

Every protected API operation must verify that the requesting identity has permission to perform the requested operation.

## 9.4 Business Isolation

Data belonging to one business must not be accessible to another business unless an explicitly authorised relationship exists.

This applies to:
- Databases.
- API requests.
- Background jobs.
- File storage.
- AI context.
- Reports.
- Logs.
- Caches.
- Search indexes.
- Exports.

## 9.5 Privileged Access

Administrative access must be limited and auditable.

DokuAI support personnel must not receive permanent unrestricted access to customer business data.

Where support access is required:
- The customer must authorise it.
- Access must be limited to the task.
- Access must expire.
- Sensitive operations must be logged.
- The customer must be able to review access where technically feasible.

---

# 10. AI DATA PRIVACY AND PROCESSING

## 10.1 General Rule

AI is a processing capability, not an independent data owner or authority.

AI services may only access information that the requesting workflow is authorised to use.

## 10.2 Local Intelligence

Doku Local Intelligence should handle tasks locally whenever practical.

Examples:
- Local document classification.
- Basic business assistance.
- Local search.
- Offline workflow assistance.
- Local document analysis using approved models.

Local processing reduces external transfer but does not remove the need for access controls and data protection.

## 10.3 Cloud AI Processing

Before sending information to an external model provider, Doku must evaluate:

- Whether cloud processing is necessary.
- Whether local processing is sufficient.
- The data classification.
- The provider's retention policy.
- Whether provider training on submitted data is permitted.
- The processing location.
- Security controls.
- Contractual protections.
- The user's and business's authority.
- Applicable legal requirements.

## 10.4 Data Minimisation for AI

Doku should send only the information required to complete a task.

For example, when asking AI to improve a business letter, Doku should not automatically attach the entire customer database.

## 10.5 AI Training

Customer business data must not be used to train general DokuAI models by default.

Any future customer-data training programme requires:
- A clearly defined purpose.
- Appropriate authorisation and legal basis.
- Transparent disclosure.
- Data minimisation.
- Suitable safeguards.
- Defined retention.
- A documented opt-in process where required.

## 10.6 AI Context Management

DIP and DAIS must enforce business and task boundaries.

AI context must:
- Be associated with the correct business.
- Be scoped to the current task.
- Exclude unauthorised records.
- Avoid unnecessary long-term retention.
- Respect user permissions.
- Support deletion and expiration.
- Prevent cross-business context leakage.

## 10.7 AI Memory

Doku Memory must be optional and governed.

Users and administrators should be able to:
- Enable or disable supported memory features.
- Inspect stored memory.
- Correct inaccurate information.
- Delete eligible memory.
- Set retention limits.
- Control which business information may be remembered.

Memory must not become an unrestricted copy of the business database.

## 10.8 AI Output Handling

AI-generated content must not automatically become an authoritative business record.

For example:
- AI-generated financial explanations must not replace accounting calculations.
- AI-generated stock recommendations must not change stock quantities without approval.
- AI-generated customer messages must not be sent without the required authority.
- AI-generated employee assessments must not become formal employment decisions automatically.

## 10.9 Model Provider Restrictions

DokuAI must maintain an approved model-provider register.

Each provider entry should identify:
- Provider.
- Model.
- Version.
- Hosting location.
- Licence.
- Data processing terms.
- Retention policy.
- Training policy.
- Security assessment.
- Approved data classifications.
- Permitted use cases.
- Restrictions.

---

# 11. TELEMETRY, LOGGING AND DIAGNOSTICS PRIVACY

## 11.1 Operational Telemetry

Doku may collect technical telemetry needed to maintain software reliability and security.

Examples:
- Application crashes.
- API failures.
- Component failures.
- Resource utilisation.
- Update failures.
- Database health.
- Installation health.
- Printer and scanner errors.

## 11.2 Telemetry Minimisation

Telemetry must avoid unnecessary customer information.

For example, a printer failure event should normally record the error code and device status, not automatically upload the document being printed.

## 11.3 Diagnostic Reports

Diagnostic reports must:
- Exclude secrets.
- Avoid unnecessary personal information.
- Identify included data categories.
- Require approval before external submission where sensitive information may be included.
- Provide a reviewable summary.

## 11.4 Employee Privacy

System monitoring must not become covert employee surveillance.

Doku must not silently collect:
- Keystrokes.
- Private screen activity.
- Personal browsing activity.
- Unrelated personal files.
- Covert audio or video recordings.

Any legitimate workplace monitoring feature must be transparent, appropriately authorised and reviewed against applicable law.

## 11.5 Telemetry Destination

Prime may receive only approved operational telemetry.

Customer business records must remain outside Prime's permitted telemetry boundary.

---

# 12. DATA RETENTION AND ARCHIVAL

## 12.1 Retention Policy

Every major data domain must have a defined retention category.

Retention must account for:
- Business needs.
- Legal obligations.
- Contractual requirements.
- Security requirements.
- Individual rights.
- Storage costs.
- Recovery needs.

Doku must not impose one universal retention period on all information.

## 12.2 Proposed Retention Categories

| Category | Examples | Policy |
|---|---|---|
| Active operational | Current products and orders | Retain while operationally required |
| Financial records | Transactions and accounting records | Retain according to applicable legal and business requirements |
| Customer records | Contacts and account history | Retain while required; archive or delete when appropriate |
| Employee records | User and employment information | Retain according to applicable obligations |
| Temporary files | Previews and intermediate exports | Short, configurable retention |
| AI task context | Temporary prompts and task data | Minimise and expire according to task policy |
| Security audit | Authentication and security events | Defined security retention |
| Technical logs | Application and diagnostic logs | Limited operational retention |
| Backups | Protected recovery copies | Defined backup rotation |

These categories are design guidance, not fixed legal retention periods.

## 12.3 Archival

Archived information must:
- Remain protected.
- Be clearly marked as archived.
- Be excluded from ordinary active workflows where appropriate.
- Remain searchable by authorised users where required.
- Be restorable under controlled procedures.
- Follow applicable retention requirements.

## 12.4 Deletion

Deletion must be controlled.

The system should distinguish:
- User-requested deletion.
- Administrative deletion.
- Legal retention.
- Record correction.
- Soft archival.
- Permanent deletion.
- Backup expiration.

## 12.5 Financial and Audit Records

Financial records must not be silently removed where accounting or legal requirements require preservation.

Corrections should use appropriate reversal or adjustment entries.

Audit records must have separate retention and protection rules.

## 12.6 Secure Disposal

When data reaches the end of its retention period, Doku should securely dispose of it.

The disposal method depends on the storage medium and architecture.

Deletion from an active database does not necessarily mean that every copy has disappeared from backups, snapshots or storage media.

Doku must communicate these limitations clearly.

---

# 13. DATA EXPORT AND PORTABILITY

## 13.1 Customer Export Rights

Doku must provide businesses with practical access to their records.

Export must not depend on continued access to a paid subscription where the customer has a legitimate right to retrieve their information.

## 13.2 Export Categories

The Export Centre should support:
- Products.
- Customers.
- Suppliers.
- Inventory.
- Stock movements.
- Sales.
- Payments.
- Expenses.
- Accounting records.
- Printing jobs.
- Orders.
- Employee and role records, subject to permissions.
- Business configuration.
- Documents and attachments.
- Audit records, subject to security controls.

## 13.3 Supported Formats

Initial formats:
- CSV.
- XLSX.
- JSON.
- PDF for reports and human-readable documents.
- Original files for stored attachments.

## 13.4 Full Business Export

A full export should include:
- Data files.
- File attachments.
- Export manifest.
- Schema or field descriptions.
- Export timestamp.
- Business identifier.
- Format and version information.
- Relevant relationships between records.

## 13.5 Export Security

Exports must:
- Require appropriate permission.
- Support approval for sensitive categories.
- Be protected during generation and storage.
- Avoid exposing credentials or encryption keys.
- Be logged.
- Be stored in a controlled location.
- Be removable after the configured export retention period.

## 13.6 Import Compatibility

Exported data should be structured to support future re-import where practical.

Doku should document limitations and transformation requirements.

---

# 14. BACKUP AND RECOVERY PRIVACY

## 14.1 Backup Protection

Backups must receive protection equivalent to the data they contain.

A backup of confidential business records remains confidential.

## 14.2 Encryption

Doku must define encryption for:
- Backup archives.
- Backup storage.
- Transfer channels.
- Encryption keys.
- Recovery environments.

Encryption at rest must be implemented through an explicitly selected and tested mechanism.

Using SQLite or PostgreSQL alone does not guarantee encryption at rest.

## 14.3 Backup Access

Only authorised users and services may create, inspect, restore or delete backups.

## 14.4 Prime Restrictions

Private customer backup contents must not be uploaded to Doku Prime.

Prime may receive approved backup health metadata, such as:
- Backup completed.
- Backup failed.
- Last successful backup timestamp.
- Backup version.
- Backup size, if approved.

## 14.5 Recovery

Recovery procedures must verify:
- Backup integrity.
- Correct business identity.
- Database compatibility.
- File attachment availability.
- Required encryption keys.
- Successful restoration.

## 14.6 Deletion and Backups

When a record is deleted from the active system, it may remain in an older backup until that backup expires or is securely destroyed.

Doku must document this behaviour.

Where legally required, DokuAI must define procedures for handling deletion requests that affect backup copies.

---

# 15. AUDIT AND ACCOUNTABILITY

## 15.1 Audit Requirements

Doku must record significant privacy and data operations.

Examples:
- Viewing restricted records where appropriate.
- Creating or changing permissions.
- Exporting business information.
- Changing retention settings.
- Authorising integrations.
- Approving AI data transfers.
- Restoring backups.
- Changing security settings.
- Accessing customer information through support.
- Deleting protected information.

## 15.2 Audit Event Fields

An audit event should include:
- Event identifier.
- Timestamp.
- Actor identity.
- Actor type.
- Business context.
- Action.
- Target record or resource.
- Result.
- Reason or approval reference where required.
- Originating component or service.
- Correlation identifier.

## 15.3 Audit Integrity

Audit records must be protected against unauthorised modification or deletion.

## 15.4 Audit Privacy

Audit records should contain enough information to establish accountability without unnecessarily duplicating the sensitive contents of business records.

For example, an audit event may identify that a customer record was exported without copying the customer's complete contact information into the audit log.

## 15.5 User Visibility

Business administrators should have access to relevant audit views.

Sensitive security records may require additional access restrictions.

---

# 16. THIRD-PARTY PROCESSORS AND DATA SHARING

## 16.1 Provider Register

DokuAI must maintain a register of external providers that process customer or operational information.

Examples:
- Cloud infrastructure.
- AI model providers.
- Email services.
- SMS services.
- Payment services.
- Website hosting.
- Mapping providers.
- Analytics services.
- Backup providers.
- Error-reporting services.

## 16.2 Provider Assessment

Before integration, assess:
- Provider identity.
- Service purpose.
- Data categories.
- Processing location.
- Security measures.
- Retention.
- Deletion.
- Sub-processors.
- Training and reuse policies.
- Incident notification.
- Contractual terms.
- Exit and data export options.

## 16.3 Data Sharing

External sharing must be:
- Purpose-specific.
- Authorised.
- Limited.
- Transparent.
- Logged where appropriate.

## 16.4 Integration Permissions

Each integration must declare:
- Data requested.
- Data returned.
- Required permissions.
- Optional permissions.
- Transfer destination.
- Retention behaviour.
- Revocation behaviour.

A business must not be forced to grant unrelated permissions to activate an integration.

## 16.5 Revocation

When an integration is disconnected:
- Future transfers must stop.
- Credentials must be revoked or invalidated where possible.
- Background tasks must be cancelled or safely completed.
- Local copies must follow the configured retention policy.
- The disconnection must be recorded.

---

# 17. CROSS-BORDER DATA TRANSFERS AND DATA RESIDENCY

## 17.1 Data Location Transparency

Doku must identify where customer data is stored and processed.

This is particularly important for cloud AI, hosted websites, cloud databases and external integrations.

## 17.2 Regional Configuration

Doku should support regional configuration for:
- Hosting location.
- Database location.
- Backup location.
- AI provider location.
- Integration endpoints.
- Data retention.
- Legal and regulatory requirements.

## 17.3 Cross-Border Transfer Review

Before a business's information is transferred across national borders, DokuAI must evaluate applicable legal, contractual and security requirements.

## 17.4 Customer Disclosure

The business should be able to understand:
- Which information leaves its country.
- Why it leaves.
- Which provider receives it.
- Where processing occurs.
- Whether onward transfers may occur.

## 17.5 V1 Position

The initial local-first V1 should avoid unnecessary cross-border transfer of business records.

External AI processing must be explicit and controlled.

---

# 18. PRIVACY INCIDENT AND DATA BREACH RESPONSE

## 18.1 Incident Definition

A privacy incident may include:
- Unauthorised access.
- Unauthorised disclosure.
- Loss of a device containing business data.
- Accidental export.
- Cross-business data exposure.
- Unauthorised AI transfer.
- Compromised integration credentials.
- Improper deletion.
- Unauthorised support access.

## 18.2 Response Stages

1. Detection.
2. Initial assessment.
3. Containment.
4. Investigation.
5. Impact assessment.
6. Recovery.
7. Notification where required.
8. Remediation.
9. Lessons learned.

## 18.3 Incident Record

An incident record should include:
- Incident identifier.
- Discovery time.
- Affected system.
- Data categories involved.
- Affected businesses or individuals, where known.
- Suspected cause.
- Containment actions.
- Investigation findings.
- Recovery actions.
- Notification decisions.
- Corrective measures.

## 18.4 Escalation

DokuAI must establish incident severity levels.

Critical incidents involving cross-business exposure, credential compromise or unauthorised disclosure of restricted data require immediate escalation.

## 18.5 Notification

DokuAI must determine whether customers, affected individuals, regulators or other parties must be notified under applicable law and contractual obligations.

Doku must not assume that the same notification deadline applies in every jurisdiction.

## 18.6 Incident Learning

After resolution, DokuAI should review:
- Root cause.
- Security control failure.
- Detection effectiveness.
- Response effectiveness.
- Customer impact.
- Required architectural changes.
- Required policy changes.

---

# 19. DATA SUBJECT REQUESTS

## 19.1 Supported Requests

Where applicable under relevant law, Doku should support requests relating to:
- Access to personal information.
- Correction.
- Deletion.
- Restriction of processing.
- Objection to processing.
- Withdrawal of consent.
- Data portability.

## 19.2 Request Workflow

A request workflow should include:

1. Request received.
2. Identity verification.
3. Scope determination.
4. Legal and retention review.
5. Relevant data identification.
6. Approval where required.
7. Execution.
8. Verification.
9. Response to requester.
10. Audit record.

## 19.3 Identity Verification

Doku must avoid disclosing personal information to an unauthorised requester.

Identity verification must be proportionate to the sensitivity of the request.

## 19.4 Business and Individual Rights

A business administrator must not automatically be assumed to have authority over every personal information right held by employees, customers or other individuals.

Requests must be handled according to applicable law and the relevant relationship.

## 19.5 V1 Implementation

V1 should provide administrative capabilities to locate, correct, export and manage relevant records.

A complete automated data-subject request portal may be delivered in a later release.

---

# 20. PRIVACY IMPACT ASSESSMENTS

## 20.1 Purpose

DokuAI must assess privacy risks before introducing features that significantly change how information is collected, processed, stored or transferred.

## 20.2 Assessment Triggers

A privacy impact assessment should be considered for:
- New AI data processing.
- New cloud data transfers.
- New employee monitoring features.
- CCTV and video intelligence.
- Large-scale personal information processing.
- New biometric capabilities.
- New third-party integrations.
- Cross-border data processing.
- New data-sharing arrangements.
- Significant changes to data retention.

## 20.3 Assessment Contents

Each assessment should document:
- Feature description.
- Data categories.
- Processing purposes.
- Individuals affected.
- Data flows.
- Access controls.
- Storage locations.
- External providers.
- Retention.
- Potential harm.
- Risk level.
- Mitigation measures.
- Residual risks.
- Approval decision.

## 20.4 Approval

High-risk features must not be released until the required privacy and security reviews are completed.

---

# 21. PRIVACY ARCHITECTURE INTEGRATION

Privacy requirements must be implemented through existing Doku platform services.

| Platform Service | Privacy Responsibility |
|---|---|
| Identity Service | Identify users, services and agents |
| Organisation Service | Establish business and organisational boundaries |
| Authority Service | Enforce permissions and approvals |
| Data Service | Apply data ownership and domain access rules |
| API Gateway | Enforce authenticated access |
| Configuration Service | Store privacy and retention policies |
| Synchronisation Service | Control permitted data replication |
| Trust Service | Maintain trust and audit records |
| Deployment Service | Apply deployment-specific privacy settings |
| DIP | Enforce AI processing boundaries |
| Privacy Gateway | Control external data transfers |
| DAIS | Enforce agent permissions and task context |

Privacy must be enforced across the complete architecture rather than implemented as a standalone settings screen.

---

# 22. V1 IMPLEMENTATION SCOPE

The V1 implementation must be realistic for an initial single-computer business deployment.

## 22.1 Mandatory V1 Requirements

- Business-scoped data storage.
- Authenticated user access.
- Server-side permission enforcement.
- Basic data classification.
- Secure credential storage.
- Controlled file access.
- Audit records for important operations.
- Local-first processing.
- Explicit external AI processing.
- AI data minimisation.
- No automatic customer-data training.
- No unrestricted Prime access to business data.
- Controlled data export.
- Backup protection.
- Defined retention categories.
- Controlled record archival.
- Safe deletion workflows.
- Integration permission definitions.
- Privacy-aware logging.
- No covert employee monitoring.

## 22.2 Recommended V1 Requirements

- Privacy settings in Administration.
- Data export manifest.
- Diagnostic report review.
- AI provider register.
- Integration access register.
- Retention configuration.
- Data classification metadata.
- Administrative privacy review screen.
- Documented data flow diagrams.

## 22.3 Deferred Capabilities

The following may be developed after V1:

- Automated privacy compliance dashboards.
- Advanced data discovery.
- Automated data-subject request portal.
- Automated data retention engine across all domains.
- Advanced data loss prevention.
- Automated cross-border transfer assessments.
- Enterprise privacy management workflows.
- Advanced anonymisation and privacy-preserving analytics.

Deferring these features must not remove the foundational privacy restrictions.

---

# 23. DATABASE AND API IMPLEMENTATION REQUIREMENTS

## 23.1 Database

The V1 database architecture must support:
- Business identifiers on business-owned records.
- UUID-based record identifiers.
- Created and modified timestamps.
- Record provenance where appropriate.
- Archival status.
- Classification metadata where required.
- Audit relationships.
- Retention metadata where appropriate.

## 23.2 API

The API must:
- Authenticate all protected requests.
- Verify business context.
- Enforce object-level permissions.
- Validate export permissions.
- Enforce approval workflows.
- Prevent unauthorised cross-business access.
- Avoid exposing sensitive fields unnecessarily.
- Record significant data operations.

## 23.3 File Storage

File storage must:
- Use controlled storage paths.
- Prevent path traversal.
- Enforce file access permissions.
- Validate file types.
- Avoid publicly accessible private files.
- Support backup and recovery.
- Support retention and deletion.
- Avoid leaking private file paths through logs.

## 23.4 Synchronisation

The Synchronisation Service must:
- Transfer only authorised data.
- Preserve business boundaries.
- Use authenticated endpoints.
- Protect data in transit.
- Record synchronisation status.
- Handle deletion and correction events.
- Prevent unauthorised replication.

---

# 24. TESTING AND ACCEPTANCE CRITERIA

Privacy and data governance are release requirements.

## 24.1 Access Control Tests

- An unauthorised user cannot access restricted records.
- A user cannot access another business's records.
- A component cannot bypass backend permissions.
- An AI agent cannot access data outside its assigned scope.
- A revoked integration cannot continue transferring data.

## 24.2 AI Privacy Tests

- AI processing does not automatically receive entire business databases.
- External AI transfers require policy checks.
- Restricted information is blocked unless specifically authorised.
- AI memory respects business boundaries.
- Customer data is not used for general model training by default.
- Failed privacy checks block external transfer.

## 24.3 Prime Boundary Tests

- Prime cannot query local customer databases.
- Prime cannot retrieve unrestricted financial records.
- Prime cannot retrieve customer contact lists.
- Prime cannot access private printing job files.
- Prime receives only approved telemetry.
- Loss of Prime connectivity does not interrupt local business operations.

## 24.4 Export Tests

- Export requires permission.
- Exported records belong to the correct business.
- Export includes required relationships and attachments.
- Export does not expose credentials or encryption keys.
- Export activity is recorded.

## 24.5 Retention and Deletion Tests

- Archived records are handled correctly.
- Deletion permissions are enforced.
- Financial records follow their correction and retention rules.
- Temporary AI context expires according to policy.
- Backup retention is documented.
- Deletion behaviour is tested across active storage and backup lifecycle.

## 24.6 Logging Tests

- Logs do not expose passwords.
- Logs do not expose encryption keys.
- Logs do not unnecessarily duplicate sensitive business records.
- Diagnostic reports are reviewed before external submission where required.

## 24.7 Release Acceptance

V1 must not be released if a critical privacy test fails.

In particular, cross-business data exposure or unauthorised external transfer of restricted information is a release-blocking defect.

---

# 25. IMPLEMENTATION ROADMAP

## Phase 1 — Foundational Privacy Controls

- Define data classifications.
- Define business data boundaries.
- Implement business-scoped records.
- Implement server-side permissions.
- Establish audit events.
- Protect credentials and secrets.
- Define file access controls.

## Phase 2 — Local Data Governance

- Implement archival.
- Implement controlled deletion.
- Implement data export.
- Establish retention categories.
- Document backup data handling.
- Establish privacy-aware diagnostics.

## Phase 3 — AI Privacy

- Implement Privacy Gateway.
- Define AI data classifications.
- Implement external transfer approvals.
- Establish model-provider register.
- Implement AI context boundaries.
- Establish AI memory controls.

## Phase 4 — External Integrations

- Establish provider register.
- Implement integration permissions.
- Record data transfers.
- Implement revocation.
- Document data location and retention.

## Phase 5 — Advanced Governance

- Privacy impact assessment workflows.
- Data-subject request management.
- Automated retention management.
- Advanced data discovery.
- Enterprise privacy reporting.

---

# 26. GOVERNANCE AND DOCUMENTATION

DokuAI must maintain the following internal records:

1. Data Classification Register.
2. Data Inventory and Processing Register.
3. Data Flow Diagrams.
4. Data Retention Schedule.
5. AI Model and Provider Register.
6. External Processor Register.
7. Privacy Impact Assessment Register.
8. Data Export and Deletion Procedures.
9. Privacy Incident Response Procedure.
10. Data Access and Support Access Policy.
11. Regional Legal and Regulatory Review Register.
12. Privacy Testing Evidence.

These records must be version-controlled and reviewed when the architecture or processing activities change.

---

# 27. FINAL ARCHITECTURAL DECISIONS

The following decisions are established as the proposed V1 baseline.

| ID | Decision |
|---|---|
| PRIV-001 | Customer businesses retain ownership and control of their business records. |
| PRIV-002 | Privacy by Design is mandatory across Doku. |
| PRIV-003 | Data must be classified according to sensitivity. |
| PRIV-004 | Data collection must have a defined purpose. |
| PRIV-005 | Data minimisation is required for ordinary and AI processing. |
| PRIV-006 | Business data access must be enforced by backend services. |
| PRIV-007 | Customer business data must remain isolated between businesses. |
| PRIV-008 | Doku Prime must never receive unrestricted private customer business data. |
| PRIV-009 | Prime may receive approved operational telemetry only. |
| PRIV-010 | External AI processing must pass through the Privacy Gateway. |
| PRIV-011 | Customer business data must not be used for general model training by default. |
| PRIV-012 | Doku Local Intelligence should process data locally where practical. |
| PRIV-013 | Data retention must be defined by category and purpose. |
| PRIV-014 | Important financial records must not be silently deleted or overwritten. |
| PRIV-015 | Businesses must have practical data export capabilities. |
| PRIV-016 | Backups must receive protection equivalent to the data they contain. |
| PRIV-017 | Significant privacy and data operations must be auditable. |
| PRIV-018 | Third-party processors must be assessed and documented. |
| PRIV-019 | Cross-border transfers require appropriate review and controls. |
| PRIV-020 | Privacy incidents require documented response procedures. |
| PRIV-021 | High-risk features require privacy impact assessment. |
| PRIV-022 | Privacy restrictions must remain effective when Doku Prime is unavailable. |

---

# 28. DEFINITION OF DONE

The Doku V1 privacy and data governance implementation is complete when:

- Business data ownership and boundaries are documented.
- Data classifications are defined.
- Backend access controls are enforced.
- Business isolation tests pass.
- Data export is functional.
- Backup protection is implemented.
- Retention and archival rules are documented.
- Deletion procedures are controlled.
- AI processing is permission-aware.
- External AI transfers are controlled.
- Prime's telemetry boundary is enforced.
- Integration data access is documented.
- Privacy-aware diagnostics are implemented.
- Important data operations are auditable.
- Privacy incident procedures are documented.
- Critical privacy tests pass.
- Required legal and regulatory reviews are completed before applicable commercial deployment.

---

# 29. CONCLUSION

Privacy and data governance are fundamental to Doku's long-term credibility.

Businesses must be able to trust that Doku will help them manage their operations without taking control of their information away from them.

DokuAI must therefore build an environment in which:

- Businesses control their records.
- Employees receive appropriate access.
- AI operates within defined boundaries.
- External services receive only authorised information.
- Customer information remains isolated.
- Data can be exported and recovered.
- Retention and deletion are transparent.
- Doku Prime supports the ecosystem without becoming an unrestricted repository of private business information.

The central principle is:

DokuAI builds and operates the intelligence and software environment. The customer business retains control of its business information.

This principle must remain intact as Doku develops from a local business application into a connected, intelligent and distributed business operating environment.