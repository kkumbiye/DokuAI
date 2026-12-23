# **Doku V1 — Business Profile & Organisation Management UI Specification**

**Filename:** `DOKU_V1_BUSINESS_PROFILE_AND_ORGANISATION_MANAGEMENT_UI_SPECIFICATION.md`\
**Product:** Doku\
**Developer:** DokuAI\
**Version:** 1.0\
**Document status:** V1 UI specification

# **1. Purpose and Product Definition**

## **1.1 Purpose**

Business Profile & Organisation Management defines how an organisation manages its identity, business activities, structure, branches, departments and organisational configuration after completing initial Doku onboarding.

Onboarding establishes the initial business environment. Business Profile & Organisation Management provides the ongoing tools to maintain, modify and expand that environment as the business develops.

A business may begin as a single-location stationery shop and eventually expand into:

- Multiple retail branches.
- A wholesale division.
- A printing and production department.
- A central warehouse.
- A regional management structure.
- A separate online sales operation.

Doku must accommodate this growth without requiring the organisation to abandon its existing environment or create disconnected business installations.

## **1.2 Product definition**

Business Profile & Organisation Management is the administrative environment responsible for managing an organisation's business identity, activities, structure, operating locations and organisational relationships.

It provides authorised users with tools to:

- Manage business profiles.
- Maintain business identity information.
- Configure business activities.
- Manage legal entities where supported.
- Establish and manage branches.
- Create departments and teams.
- Define reporting relationships.
- Configure organisational policies.
- Manage branch-level settings.
- Control centralised and decentralised operations.
- Activate and deactivate business capabilities.
- Plan organisational expansion.
- Review configuration history.
- Monitor organisational readiness.

## **1.3 Core design principle**

**An organisation must be able to grow and change without losing the continuity of its business records, operational relationships or Doku environment.**

Doku must support businesses of different sizes using the same underlying platform architecture.

# **2. Relationship With Other Doku Components**

Business Profile & Organisation Management is a management interface, not a replacement for the platform services that own the underlying records.

| Doku capability                   | Responsibility                                          |
| --------------------------------- | ------------------------------------------------------- |
| Business Profile Management       | Business identity, activities and operating profile     |
| Organisation Manager              | Organisation hierarchy and organisational relationships |
| Identity Service                  | User and service identities                             |
| Authority Service                 | Permissions, roles and approval authority               |
| Configuration Service             | Organisation and business configuration                 |
| Finance Centre                    | Financial records and accounting                        |
| Inventory Centre                  | Products, stock and inventory locations                 |
| Administration & Workforce Centre | Employees, workforce and responsibilities               |
| Workspace Manager                 | Workspaces and component arrangements                   |
| Component Runtime                 | Module availability and execution                       |
| Security Centre                   | Security policies and access oversight                  |
| Business Intelligence Centre      | Organisation and branch performance                     |
| Doku Intelligence                 | Recommendations and configuration assistance            |

The interface coordinates these capabilities through authorised APIs and workflows.

It must not create duplicate organisation, identity or financial data stores.

# **3. Access and Navigation**

## **3.1 Entry points**

The management environment should be accessible through:

- Administration Centre.
- Command Centre.
- Organisation Manager.
- Business Profile settings.
- Business Intelligence Centre, for authorised organisational insights.
- Doku Assistant commands.

## **3.2 Main navigation structure**

```
BUSINESS PROFILE & ORGANISATION MANAGEMENT
│
├── Organisation Overview
│
├── Business Profile
│   ├── Business Identity
│   ├── Business Activities
│   ├── Operating Model
│   ├── Business Branding
│   └── Profile History
│
├── Organisation Structure
│   ├── Organisation Chart
│   ├── Head Office
│   ├── Branches
│   ├── Departments
│   ├── Teams
│   └── Reporting Relationships
│
├── Business Entities
│   ├── Legal Entities
│   ├── Trading Names
│   └── Entity Relationships
│
├── Business Configuration
│   ├── Organisation Settings
│   ├── Branch Settings
│   ├── Operational Policies
│   ├── Module Configuration
│   └── Regional Configuration
│
├── Growth & Expansion
│   ├── Expansion Planning
│   ├── New Branch Setup
│   ├── New Business Activities
│   └── Restructuring
│
├── Governance
│   ├── Organisation Authority
│   ├── Configuration Approvals
│   ├── Change History
│   └── Audit Records
│
└── Organisation Intelligence
    ├── Structure Analysis
    ├── Growth Recommendations
    ├── Branch Comparison
    └── Organisation Readiness
```

Navigation items must appear according to the user's permissions and the capabilities available in the installation.

# **4. Organisation Overview**

## **4.1 Purpose**

Organisation Overview provides an at-a-glance view of the organisation's structure and configuration.

It should answer:

- What business does this organisation operate?
- How many branches does it have?
- Which business activities does it perform?
- How is the organisation structured?
- Which departments are active?
- Which capabilities are enabled?
- Are there configuration issues requiring attention?

## **4.2 Overview layout**

```
┌────────────────────────────────────────────────────────────────────┐
│ ORGANISATION MANAGEMENT                         DOKU ASSISTANT      │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  BUSINESS IDENTITY                                                 │
│  Business Name                     [Edit Profile]                 │
│  Primary Profile: Stationery & Printing                           │
│  Operating Status: Active                                          │
│                                                                    │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  ORGANISATION SUMMARY                                              │
│                                                                    │
│  Branches       Departments       Business Activities             │
│      1               3                    2                        │
│                                                                    │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  ORGANISATION STRUCTURE                                            │
│                                                                    │
│  Organisation                                                     │
│       │                                                            │
│       ▼                                                            │
│   Main Branch                                                      │
│       ├── Sales                                                    │
│       ├── Inventory                                                │
│       └── Printing                                                 │
│                                                                    │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  CONFIGURATION ATTENTION                                           │
│  • Branch contact information requires review                     │
│  • Additional business activity available                          │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
```

## **4.3 Overview zones**

| Zone                    | Purpose                                                |
| ----------------------- | ------------------------------------------------------ |
| Business Identity       | Displays organisation identity                         |
| Operating Status        | Shows whether the organisation is active or restricted |
| Organisation Summary    | Counts branches, departments and activities            |
| Organisation Structure  | Visual hierarchy                                       |
| Business Capabilities   | Enabled business modules                               |
| Configuration Attention | Identifies incomplete or conflicting settings          |
| Recent Changes          | Displays significant organisation changes              |
| Intelligence Briefing   | Recommendations from Doku Intelligence                 |

## **4.4 Organisation status**

Suggested statuses:

- Setup.
- Active.
- Temporarily suspended.
- Restricted.
- Closing.
- Archived.

Status changes must be controlled by authorised workflows.

A status change must not automatically erase, disable or alter historical records.

# **5. Business Profile Management**

## **5.1 Purpose**

Business Profile Management allows an organisation to maintain its business identity and operating profile.

The business profile describes the organisation's activities and provides context for relevant Doku components.

It is not a substitute for legal registration records or a verification service.

## **5.2 Business Profile screen**

The screen should provide:

- Business name.
- Legal name.
- Trading name.
- Business description.
- Business logo.
- Business contact information.
- Website.
- Primary country.
- Main operating address.
- Primary business profile.
- Additional business activities.
- Operating status.

## **5.3 Business identity editing**

Authorised users can edit permitted business identity fields.

Doku must identify the impact of significant changes.

For example, changing a business name may affect:

- Receipts.
- Invoices.
- Quotations.
- Reports.
- Customer-facing documents.
- Business correspondence.
- Marketing materials.

The user should be able to preview affected document templates before applying the change.

## **5.4 Business branding**

Brand management should include:

- Logo.
- Brand colours.
- Typography preferences.
- Business imagery.
- Document branding.
- Optional brand guidelines.

Branding should be available to Creative Studio and other components through shared configuration.

## **5.5 Profile history**

Business identity changes should be recorded.

The history view should show:

- Previous value.
- New value.
- Date and time.
- User responsible.
- Approval reference, where applicable.
- Reason for change, where required.

Historical business transactions must retain the relevant original business information where legally or operationally necessary.

# **6. Business Activities and Operating Models**

## **6.1 Purpose**

An organisation may perform several related or unrelated business activities.

Doku must represent these activities without forcing the organisation into a single rigid industry category.

## **6.2 Primary and additional activities**

Each organisation can have:

- One primary business profile.
- Multiple additional business activities.
- Multiple operating models.
- Optional specialised divisions.

Example:

```
ORGANISATION
│
├── Primary Activity
│   └── Stationery Retail
│
├── Additional Activities
│   ├── Photocopying
│   ├── Document Printing
│   ├── Graphic Design
│   └── Wholesale Stationery Supply
│
└── Operating Models
    ├── Retail
    ├── Service-based
    └── Wholesale
```

## **6.3 Business activity catalogue**

Doku should provide a catalogue of supported activities.

Examples include:

- Retail sales.
- Wholesale supply.
- Printing services.
- Photocopying.
- Scanning.
- Food preparation.
- Delivery.
- Manufacturing.
- Online sales.
- Professional services.
- Equipment rental.
- Distribution.

The catalogue should be extensible.

## **6.4 Adding a business activity**

The workflow should be:

1. Select Add Business Activity.
2. Search or browse the activity catalogue.
3. Review its description.
4. Review relevant capabilities.
5. Identify configuration dependencies.
6. Select the organisational location or division responsible.
7. Confirm required modules.
8. Review any licensing or integration requirements.
9. Apply the configuration.
10. Record the change.

Doku Intelligence may recommend activities, but an authorised user must approve the configuration.

## **6.5 Removing a business activity**

Removing an activity must not automatically delete associated records.

Doku must identify:

- Existing customers.
- Historical transactions.
- Products and services.
- Open orders.
- Active workflows.
- Inventory dependencies.
- Financial records.
- External integrations.

Where historical data must be retained, the activity can be marked inactive rather than deleted.

# **7. Organisation Structure Management**

## **7.1 Purpose**

Organisation Structure Management provides a visual and structured way to define how a business operates.

It must accommodate simple and complex organisational arrangements.

## **7.2 Supported organisational elements**

The organisation model should support:

- Organisation.
- Legal entity.
- Business division.
- Head office.
- Regional office.
- Branch.
- Department.
- Team.
- Operational location.
- Warehouse or storage location.
- Other configurable organisational units.

Not every organisation requires every element.

## **7.3 Organisation chart**

The organisation chart provides a visual representation of the organisational hierarchy.

Example:

```
DOKU ORGANISATION
│
├── HEAD OFFICE
│   │
│   ├── Administration
│   ├── Finance
│   ├── Procurement
│   └── Management
│
├── BRANCH A
│   │
│   ├── Sales
│   ├── Inventory
│   └── Printing
│
└── BRANCH B
    │
    ├── Sales
    └── Inventory
```

The organisation chart should support:

- Expand and collapse.
- Search.
- Zoom.
- Filter by organisational unit.
- Select an element.
- Open its details.
- View assigned managers.
- View reporting relationships.
- Add new organisational units.

## **7.4 Structure editing**

Authorised users can:

- Add organisational units.
- Rename units.
- Change descriptions.
- Move units within permitted hierarchy rules.
- Assign managers.
- Change reporting relationships.
- Mark units inactive.
- Review the effects of restructuring.

Changes must be validated before being applied.

## **7.5 Structural integrity**

Doku must prevent invalid organisation structures.

Examples:

- A branch cannot report to itself.
- An organisation cannot contain circular reporting relationships.
- A department must have a valid organisational parent.
- A manager assignment must reference an eligible identity.
- A unit cannot be deleted while unresolved dependencies require it.

The exact validation rules should be enforced by the Organisation Service.

# **8. Head Office Management**

## **8.1 Purpose**

Head Office provides a central organisational location for businesses using centralised administration or management.

It is optional for businesses that operate from a single independent location.

## **8.2 Head Office configuration**

Fields include:

- Head office name.
- Address.
- Contact information.
- Primary management team.
- Administrative responsibilities.
- Financial reporting responsibilities.
- Procurement responsibilities.
- Central inventory responsibilities.
- Regional oversight.

## **8.3 Central management functions**

Depending on organisational policy, Head Office may manage:

- Business-wide settings.
- Financial oversight.
- Supplier relationships.
- Central procurement.
- Branch performance.
- Product catalogue standards.
- Workforce policies.
- Business reporting.
- Operational standards.

## **8.4 Head Office authority**

Head Office does not automatically have unrestricted access to all branch information.

Its access depends on:

- Organisational scope.
- Assigned roles.
- Explicit permissions.
- Financial authority.
- Data access policies.

A central office employee may have reporting access without permission to execute branch transactions.

# **9. Branch Management**

## **9.1 Purpose**

Branch Management enables organisations to create and maintain multiple operating locations.

A branch may be a retail shop, warehouse, office, restaurant or another business location.

## **9.2 Branch directory**

The Branch Management screen should display:

| Information               | Description                          |
| ------------------------- | ------------------------------------ |
| Branch name               | Branch display name                  |
| Branch code               | Unique organisational code           |
| Location                  | Physical address                     |
| Branch manager            | Assigned manager                     |
| Operating status          | Active, inactive, setup or suspended |
| Business activities       | Activities performed at the branch   |
| Departments               | Departments assigned                 |
| Modules                   | Capabilities enabled                 |
| Last configuration update | Latest significant change            |

## **9.3 Branch profile**

Selecting a branch opens its detailed profile.

Sections include:

- Overview.
- Identity and contact.
- Location.
- Management.
- Departments.
- Employees.
- Business activities.
- Enabled modules.
- Inventory locations.
- Financial configuration.
- Hardware and devices.
- Operational policies.
- Branch history.

## **9.4 Branch creation**

The branch creation workflow should include:

1. Branch identity.
2. Physical location.
3. Contact information.
4. Business activities.
5. Department structure.
6. Branch manager.
7. Employee assignments.
8. Module configuration.
9. Inventory configuration.
10. Financial and operational settings.
11. Readiness validation.
12. Activation.

The workflow should reuse relevant onboarding components without creating a second independent onboarding system.

## **9.5 Branch codes**

Doku should support unique branch codes.

Example:

```
HQ      Head Office
BR-001  Main Branch
BR-002  Secondary Branch
WH-001  Main Warehouse
```

Branch codes should be configurable and protected against duplication within the applicable organisational scope.

## **9.6 Branch activation**

Before activation, Doku should validate:

- Branch identity.
- Organisational parent.
- Required authority.
- Required configuration.
- Assigned manager, where required by policy.
- Relevant module availability.
- Inventory location configuration, where needed.
- Financial settings, where needed.

A branch can be created in a setup state before it is ready to operate.

## **9.7 Branch suspension and closure**

A branch may be temporarily suspended or permanently closed.

The workflow must identify:

- Open orders.
- Outstanding customer balances.
- Supplier obligations.
- Stock remaining.
- Employee assignments.
- Cash and financial balances.
- Equipment and assets.
- Pending approvals.
- Uncompleted workflows.

Closure must not erase the branch's historical records.

# **10. Department and Team Management**

## **10.1 Purpose**

Departments and teams represent how work is organised within a branch or organisation.

Examples include:

- Sales.
- Inventory.
- Printing.
- Finance.
- Procurement.
- Administration.
- Customer Service.
- Marketing.
- Operations.

## **10.2 Department configuration**

A department can have:

- Department name.
- Department code.
- Description.
- Parent organisational unit.
- Department manager.
- Assigned employees.
- Responsibilities.
- Relevant modules.
- Reporting relationships.
- Operational policies.

## **10.3 Team configuration**

Teams provide a more flexible structure for operational work.

Examples:

- Printing Production Team.
- Customer Service Team.
- Delivery Team.
- Stocktaking Team.

A team may exist within a department or operate across departments where permitted.

## **10.4 Cross-department teams**

Doku should support temporary or permanent teams involving employees from different departments.

For example, a new branch setup project may involve:

- Administration.
- Procurement.
- Inventory.
- Finance.
- IT.

Cross-department team membership must not automatically grant access to every department's data.

# **11. Reporting Relationships and Organisational Responsibilities**

## **11.1 Purpose**

This area defines how management responsibility flows through the organisation.

Reporting relationships are distinct from permission assignments.

## **11.2 Reporting relationship configuration**

The system should support:

- Direct manager.
- Department manager.
- Branch manager.
- Regional manager.
- Functional manager.
- Temporary project reporting.
- Delegated responsibility.

An employee may have more than one legitimate reporting relationship.

## **11.3 Functional and organisational reporting**

A finance officer may report organisationally to a branch manager but functionally to the central finance manager.

Doku should represent these relationships without confusing them with system permissions.

## **11.4 Reporting visualisation**

The organisation chart should allow authorised users to switch between:

- Organisational hierarchy.
- Management reporting.
- Department structure.
- Functional relationships.
- Branch structure.

## **11.5 Responsibilities**

Organisational responsibilities should be configurable.

Examples:

| Responsibility        | Example owner       |
| --------------------- | ------------------- |
| Branch operations     | Branch Manager      |
| Stock management      | Stock Controller    |
| Financial oversight   | Finance Manager     |
| Printing production   | Printing Supervisor |
| Supplier coordination | Procurement Officer |
| Device administration | IT Officer          |

Responsibilities must not automatically confer permissions.

# **12. Business Entities and Trading Structures**

## **12.1 Purpose**

Some organisations operate several business activities through separate legal entities.

Doku should be designed to support these arrangements without confusing a business profile with a legal entity.

## **12.2 Distinct concepts**

| Concept           | Meaning                              |
| ----------------- | ------------------------------------ |
| Doku Organisation | The top-level organisation container |
| Legal Entity      | A legally recognised entity          |
| Business Profile  | Description of business activities   |
| Trading Name      | Name used in commercial operations   |
| Branch            | Operating location                   |
| Department        | Internal organisational unit         |

One Doku organisation may eventually manage multiple legal entities where the installed release supports it.

## **12.3 Legal entity management**

Where implemented, authorised users should be able to manage:

- Legal name.
- Registration identifiers.
- Country of registration.
- Registered address.
- Legal structure.
- Tax identifiers.
- Associated trading names.
- Operating branches.
- Entity status.

Legal entity changes must be governed and auditable.

## **12.4 Trading names**

A legal entity may operate using one or more trading names.

Doku should support:

- Trading name records.
- Associated legal entity.
- Relevant business activities.
- Document branding.
- Applicable operating locations.

## **12.5 Financial separation**

Where multiple legal entities are supported, Doku must preserve appropriate financial separation.

It must not merge financial records simply because the entities belong to the same parent organisation.

Consolidated reporting must be an explicitly configured reporting capability.

## **12.6 V1 scope**

Advanced multi-entity accounting is not a requirement for the initial V1 release.

The V1 data model should preserve a clear distinction between organisation identity, business profile and legal entity so that future expansion remains possible.

# **13. Business Configuration Management**

## **13.1 Purpose**

Business Configuration Management controls settings that apply across the organisation or at a specific organisational level.

## **13.2 Configuration scopes**

Doku should support:

1. Platform-wide configuration.
2. Organisation-wide configuration.
3. Legal-entity configuration, where supported.
4. Regional configuration.
5. Branch configuration.
6. Department configuration.
7. User preferences.

Not every setting should be available at every level.

## **13.3 Configuration inheritance**

A lower-level organisational unit may inherit settings from its parent.

Example:

```
ORGANISATION SETTINGS
│
├── Default Currency
├── Default Business Policies
├── Default Module Configuration
│
├── BRANCH A
│   ├── Inherits Currency
│   ├── Overrides Operating Hours
│   └── Overrides Local Printer
│
└── BRANCH B
    ├── Inherits Currency
    ├── Overrides Operating Hours
    └── Overrides Local Printer
```

## **13.4 Override rules**

Doku must clearly show:

- Inherited values.
- Locally overridden values.
- Source of inherited values.
- Whether a setting is locked by policy.
- Who can modify it.

A branch administrator must not silently override a mandatory organisation-wide security policy.

## **13.5 Configuration comparison**

Administrators should be able to compare settings across branches.

Example:

| Setting          | Branch A             | Branch B             |
| ---------------- | -------------------- | -------------------- |
| Currency         | Inherited            | Inherited            |
| Operating hours  | Local override       | Local override       |
| Inventory policy | Organisation default | Organisation default |
| Receipt printer  | Configured           | Not configured       |
| POS module       | Enabled              | Enabled              |

# **14. Centralised and Decentralised Management**

## **14.1 Purpose**

Different businesses require different management models.

Doku must support central control, branch-level independence and combinations of both.

## **14.2 Centralised management**

In a centralised model, the head office controls selected organisation-wide functions.

Examples:

- Product catalogue standards.
- Supplier approval.
- Financial policies.
- Workforce policies.
- Pricing rules.
- Branch reporting.
- Business-wide configuration.

## **14.3 Decentralised management**

In a decentralised model, branches can manage selected local operations.

Examples:

- Local stock adjustments.
- Branch operating hours.
- Local employees.
- Branch-level customer service.
- Local purchasing within authority limits.
- Local equipment configuration.

## **14.4 Hybrid management**

A hybrid model combines central oversight with delegated branch authority.

For example:

- Head Office approves new suppliers.
- Branches submit purchase requests.
- Branch managers approve small operational purchases.
- Large purchases require central approval.
- Branches manage daily stock.
- Head Office controls organisation-wide inventory policies.

## **14.5 Policy configuration interface**

The management screen should display policy scope and authority.

| Function            | Organisation        | Branch           | Notes                       |
| ------------------- | ------------------- | ---------------- | --------------------------- |
| Product catalogue   | Central control     | Restricted edits | Shared catalogue            |
| Stock adjustment    | Policy control      | Local execution  | Approval limits             |
| Supplier approval   | Central             | Request only     | Central supplier governance |
| Operating hours     | Default             | Local override   | Configurable                |
| Financial reports   | Consolidated access | Local reporting  | Permission-controlled       |
| Employee assignment | Policy control      | Local assignment | Authority-dependent         |

These are examples, not mandatory default permissions.

# **15. Module and Capability Management**

## **15.1 Purpose**

The organisation may need to activate additional capabilities as its operations expand.

This interface manages capability availability and configuration at organisational or branch level.

## **15.2 Capability directory**

The screen should display:

- Available capabilities.
- Activated capabilities.
- Capabilities awaiting configuration.
- Unavailable capabilities.
- Dependencies.
- Licensing requirements.
- Organisational scope.
- Branch availability.

## **15.3 Organisation-wide modules**

Some modules may be enabled for the entire organisation.

Examples:

- Finance Centre.
- Business Intelligence Centre.
- Administration Centre.
- Organisation Manager.

## **15.4 Branch-specific modules**

Some capabilities may be activated only for selected branches.

Examples:

- POS Terminal.
- Printing Centre.
- Restaurant operations.
- Warehouse management.
- Delivery operations.

This depends on the module's declared support for scoped deployment.

## **15.5 Activation workflow**

1. Select a capability.
2. Review its description.
3. Review dependencies.
4. Review availability and licence requirements.
5. Select organisational scope.
6. Configure required settings.
7. Validate authority.
8. Activate.
9. Confirm activation.

## **15.6 Deactivation workflow**

Before deactivation, Doku must inspect:

- Active workflows.
- Pending transactions.
- Dependencies.
- Scheduled tasks.
- Business records.
- Integration connections.
- Retention requirements.

The user must receive a clear impact report.

Deactivation must not automatically erase data.

# **16. Business Growth and Expansion Management**

## **16.1 Purpose**

Business Growth & Expansion provides a structured way to extend the organisation as it develops.

It connects organisation configuration with Doku's wider business growth capabilities.

## **16.2 Expansion dashboard**

The dashboard should display:

- Current organisation structure.
- Existing branches.
- Business activities.
- Expansion opportunities.
- Configuration readiness.
- Planned organisational changes.
- Active expansion projects.

## **16.3 Expansion actions**

The user may initiate:

- Add a branch.
- Establish a warehouse.
- Add a department.
- Add a business activity.
- Establish a new operating division.
- Add a trading name.
- Configure another legal entity, where supported.
- Introduce new business capabilities.

## **16.4 New branch planning**

Before creating a branch, Doku should help the user assess:

- Proposed location.
- Expected business activities.
- Required employees.
- Equipment.
- Inventory requirements.
- Financial arrangements.
- Management responsibilities.
- Required modules.
- Operational readiness.

Doku Intelligence may provide recommendations, but financial and business decisions remain with authorised people.

## **16.5 Branch establishment workflow**

```
EXPANSION PROPOSAL
       │
       ▼
DEFINE NEW LOCATION
       │
       ▼
SELECT BUSINESS ACTIVITIES
       │
       ▼
PLAN ORGANISATION STRUCTURE
       │
       ▼
DEFINE WORKFORCE
       │
       ▼
CONFIGURE MODULES
       │
       ▼
PLAN INVENTORY AND EQUIPMENT
       │
       ▼
CONFIGURE FINANCE
       │
       ▼
REVIEW READINESS
       │
       ▼
AUTHORISE BRANCH
       │
       ▼
ACTIVATE BRANCH
```

## **16.6 Growth Mode integration**

Doku Growth Mode should guide organisations through more complex expansion.

It should coordinate:

- Organisation Manager.
- Workforce Centre.
- Finance Centre.
- Inventory Centre.
- Procurement Centre.
- Business Intelligence.
- Doku Intelligence.

Growth Mode must not independently execute high-impact changes without the required authority.

# **17. Organisational Restructuring**

## **17.1 Purpose**

Businesses sometimes change their structure without changing ownership or legal identity.

Doku should support organisational restructuring while preserving historical records.

## **17.2 Restructuring examples**

- Moving a department to another branch.
- Combining two departments.
- Creating a regional management structure.
- Changing reporting relationships.
- Separating a business division.
- Merging operational teams.
- Reassigning responsibilities.

## **17.3 Restructuring workflow**

1. Start restructuring proposal.
2. Select affected organisational units.
3. Define proposed changes.
4. Identify affected employees.
5. Identify data and workflow dependencies.
6. Review permission implications.
7. Review reporting implications.
8. Validate the proposed structure.
9. Obtain approval.
10. Schedule or apply the changes.
11. Record the final structure.

## **17.4 Effective dates**

Where appropriate, restructuring changes should support an effective date.

This prevents future organisational changes from incorrectly altering historical reporting.

## **17.5 Historical integrity**

Doku must preserve:

- Original transaction branch.
- Original organisational context.
- Historical employee assignments where required.
- Previous reporting relationships.
- Approval history.
- Relevant financial references.

Restructuring must not silently rewrite the historical business record.

# **18. Organisation Governance and Authority**

## **18.1 Purpose**

Organisation governance controls who can create, change, approve and deactivate organisational structures and settings.

## **18.2 Governance responsibilities**

The interface should support:

- Organisation ownership.
- Administrative responsibility.
- Branch management authority.
- Department management.
- Configuration approval.
- Delegated authority.
- Temporary administration.
- Governance review.

## **18.3 Authority separation**

Doku must distinguish:

- Viewing organisational information.
- Editing organisational information.
- Creating branches.
- Activating modules.
- Changing financial configuration.
- Changing user permissions.
- Changing legal identity information.
- Approving restructuring.
- Closing organisational units.

A manager's position in the organisation chart does not automatically grant every permission.

## **18.4 Sensitive changes**

The following should require appropriate elevated authority:

- Organisation ownership transfer.
- Legal entity changes.
- Business identity changes with legal impact.
- Organisation-wide security policy changes.
- Branch closure.
- Major restructuring.
- High-impact module deactivation.
- Changes to administrator permissions.

## **18.5 Approval workflow**

Where required, configuration changes should follow a standard workflow:

```
CHANGE REQUEST
      │
      ▼
VALIDATION
      │
      ▼
IMPACT ASSESSMENT
      │
      ▼
AUTHORITY CHECK
      │
      ▼
APPROVAL
      │
      ▼
EXECUTION
      │
      ▼
AUDIT RECORD
```

The requesting user must not automatically approve their own request when separation of duties is required.

# **19. Organisation Configuration History**

## **19.1 Purpose**

The organisation must be able to understand how its structure and settings have changed over time.

## **19.2 History interface**

The history view should include:

- Event date and time.
- User or service responsible.
- Change category.
- Affected organisational unit.
- Previous configuration.
- New configuration.
- Approval status.
- Execution result.

## **19.3 Change categories**

Examples:

- Business profile change.
- Business activity added.
- Branch created.
- Branch suspended.
- Department created.
- Reporting relationship changed.
- Module activated.
- Module deactivated.
- Business identity updated.
- Policy changed.
- Organisation restructured.

## **19.4 Change comparison**

Administrators should be able to compare previous and current configuration.

Sensitive values should be displayed according to permissions.

## **19.5 Reversal and recovery**

Where a change is reversible, Doku should provide a controlled reversal process.

Reversal must not delete historical audit records.

Some changes may require a compensating change rather than restoring an earlier state.

For example, a completed financial or legal transaction must not be reversed merely by rolling back an organisation configuration snapshot.

# **20. Organisation Intelligence**

## **20.1 Purpose**

Doku Intelligence can help owners and administrators understand their organisation and identify opportunities for improvement.

## **20.2 Intelligence capabilities**

The Organisation Intelligence interface may provide:

- Structure analysis.
- Branch configuration comparison.
- Organisational complexity analysis.
- Growth readiness.
- Underutilised capabilities.
- Missing management responsibilities.
- Inconsistent branch settings.
- Organisational risk indicators.
- Expansion recommendations.

## **20.3 Example recommendations**

**Branch management**

> Your second branch does not currently have an assigned branch manager. Assigning a responsible manager may improve operational accountability.

**Module configuration**

> Your new branch offers printing services, but Printing Centre has not been activated for this location.

**Organisation structure**

> Your procurement activities are managed independently by each branch. You may want to consider central supplier approval while retaining local purchasing authority.

## **20.4 Evidence and transparency**

Recommendations should identify:

- Information used.
- Relevant organisational units.
- Analysis period.
- Assumptions.
- Confidence or uncertainty.
- Recommended action.

Doku must not present speculative business recommendations as verified facts.

## **20.5 Human authority**

Doku Intelligence can propose organisational changes and prepare configuration.

It must not independently:

- Transfer ownership.
- Create unrestricted administrators.
- Close branches.
- Change legal entities.
- Alter financial authority.
- Remove employees.
- Restructure an organisation without approval.

# **21. User Experience and Interaction Requirements**

## **21.1 General design**

The interface must follow the established Doku UI shell and component design system.

It should be:

- Clear.
- Consistent.
- Configurable.
- Role-aware.
- Accessible.
- Suitable for small and large organisations.

## **21.2 Organisation chart interaction**

The organisation chart should support:

- Dragging organisational units where permitted.
- Expand and collapse.
- Selection.
- Context menus.
- Search.
- Detail panels.
- Change previews.

Dragging an organisational unit must not immediately execute a consequential restructuring operation.

The interface should first prepare a proposed change and validate it.

## **21.3 Detail panels**

Selecting an organisation, branch or department should open a contextual detail panel.

The panel may show:

- Identity.
- Status.
- Manager.
- Employees.
- Activities.
- Modules.
- Settings.
- Related units.
- History.

## **21.4 Search and filtering**

Users should be able to search:

- Branches.
- Departments.
- Teams.
- Business activities.
- Legal entities, where supported.
- Organisational units.
- Assigned managers.

Filters should include:

- Status.
- Location.
- Type.
- Business activity.
- Management level.
- Enabled modules.

## **21.5 Responsive workspace behaviour**

Organisation Management should support:

- Docked component.
- Floating component.
- Detached window.
- Resizable panels.
- Multiple monitors.
- Saved workspace layouts.

The organisation chart should remain usable on smaller desktop displays.

# **22. Notifications and Organisation Events**

## **22.1 Purpose**

Significant organisational changes should be communicated to affected users.

## **22.2 Notification events**

Examples:

- New branch created.
- Branch activated.
- Branch suspended.
- Department created.
- Manager assigned.
- Reporting relationship changed.
- New business activity activated.
- Organisation-wide policy changed.
- Restructuring approved.
- Configuration requires review.

## **22.3 Notification targeting**

Notifications should be directed to relevant users based on:

- Organisational scope.
- Assigned responsibility.
- Role.
- Permissions.
- Event subscriptions.

Not every employee needs to receive every organisational notification.

## **22.4 Event integration**

Organisation events should integrate with the Doku Platform Integration Architecture.

Examples:

```
organisation.branch.created
organisation.branch.activated
organisation.branch.suspended
organisation.department.created
organisation.structure.changed
organisation.profile.updated
organisation.activity.added
organisation.module.activated
organisation.module.deactivated
organisation.restructuring.approved
```

Event contracts must be versioned and follow the platform's standard event rules.

# **23. Technical Integration Requirements**

## **23.1 Architectural ownership**

Organisation Management must use the existing Doku Platform Core Architecture.

The Organisation Service remains the authoritative owner of organisation hierarchy and organisational relationships.

Business profile records and business configuration should be managed by their respective services according to the established data ownership model.

## **23.2 Suggested interface structure**

```
doku/
│
├── desktop/
│   └── organisation_management/
│       ├── screens/
│       │   ├── organisation_overview.py
│       │   ├── business_profile.py
│       │   ├── business_activities.py
│       │   ├── organisation_chart.py
│       │   ├── head_office.py
│       │   ├── branch_directory.py
│       │   ├── branch_details.py
│       │   ├── department_management.py
│       │   ├── team_management.py
│       │   ├── entity_management.py
│       │   ├── configuration.py
│       │   ├── expansion.py
│       │   ├── restructuring.py
│       │   ├── governance.py
│       │   ├── history.py
│       │   └── organisation_intelligence.py
│       │
│       ├── components/
│       │   ├── organisation_tree.py
│       │   ├── branch_card.py
│       │   ├── department_card.py
│       │   ├── organisation_detail_panel.py
│       │   ├── configuration_comparison.py
│       │   ├── change_preview.py
│       │   └── approval_status.py
│       │
│       ├── services/
│       │   ├── organisation_api.py
│       │   ├── business_profile_api.py
│       │   ├── branch_api.py
│       │   ├── configuration_api.py
│       │   ├── governance_api.py
│       │   └── history_api.py
│       │
│       └── state/
│           └── organisation_state.py
│
└── backend/
    └── apps/
        ├── organisation/
        ├── business_profiles/
        ├── business_activities/
        ├── organisation_configuration/
        ├── governance/
        └── organisation_events/
```

This is a proposed interface organisation. It must be reconciled with the existing Doku V1 project structure and database specifications before implementation.

## **23.3 API responsibilities**

The interface should consume APIs for:

- Organisation retrieval.
- Organisation hierarchy.
- Organisational unit creation and updates.
- Branch management.
- Department and team management.
- Business profile management.
- Business activity configuration.
- Module activation.
- Configuration inheritance.
- Restructuring proposals.
- Governance and approval.
- Organisation history.
- Readiness validation.

## **23.4 API safeguards**

Every API operation must:

- Authenticate the caller.
- Verify organisation membership.
- Check organisational scope.
- Validate the requested operation.
- Enforce authority.
- Validate dependencies.
- Record applicable audit events.
- Return structured errors.

## **23.5 Restructuring execution**

Restructuring may affect multiple services.

The execution workflow should support:

- Durable workflow state.
- Idempotency.
- Dependency checks.
- Approval gates.
- Retry and recovery.
- Compensating operations.
- Audit records.

A partially completed restructuring must be clearly identified and recoverable.

# **24. Security and Privacy Requirements**

Organisation Management must follow the established Doku Security Architecture.

Mandatory requirements:

1. Organisation data must remain isolated.
2. Organisational hierarchy access must be permission-controlled.
3. Branch administrators must have only authorised branch scope.
4. Reporting access must not automatically grant transaction authority.
5. Organisation ownership changes require elevated authority.
6. Legal identity changes require appropriate controls.
7. Configuration changes must be auditable.
8. Sensitive organisational information must be protected.
9. AI recommendations must follow Privacy Gateway rules.
10. Organisational events must not disclose confidential information to unauthorised users.
11. Historical financial records must retain their integrity after restructuring.
12. Branch suspension and closure must preserve required records.
13. Administrative changes must use approved workflows.
14. No user or AI agent may grant itself additional authority.

# **25. V1 Screen Inventory**

| ID      | Screen                    | Priority |
| ------- | ------------------------- | -------- |
| ORG-001 | Organisation Overview     | P0       |
| ORG-002 | Business Profile          | P0       |
| ORG-003 | Business Identity Editor  | P0       |
| ORG-004 | Business Activities       | P0       |
| ORG-005 | Organisation Chart        | P0       |
| ORG-006 | Organisation Unit Details | P0       |
| ORG-007 | Branch Directory          | P0       |
| ORG-008 | Branch Profile            | P0       |
| ORG-009 | Branch Creation           | P0       |
| ORG-010 | Branch Configuration      | P1       |
| ORG-011 | Department Management     | P1       |
| ORG-012 | Team Management           | P1       |
| ORG-013 | Reporting Relationships   | P1       |
| ORG-014 | Organisation Settings     | P0       |
| ORG-015 | Module Configuration      | P0       |
| ORG-016 | Organisation History      | P1       |
| ORG-017 | Configuration Readiness   | P0       |
| ORG-018 | Organisation Intelligence | P2       |
| ORG-019 | Expansion Planning        | P2       |
| ORG-020 | Restructuring             | P2       |
| ORG-021 | Legal Entity Management   | P2       |
| ORG-022 | Governance and Approvals  | P1       |
| ORG-023 | Configuration Comparison  | P2       |

Priority definitions:

- **P0:** Required for the initial V1 organisational management experience.
- **P1:** Important capability, potentially delivered in a later V1 iteration.
- **P2:** Future capability designed for architectural compatibility.

# **26. V1 Implementation Scope**

## **26.1 Included in initial V1**

The first V1 implementation should support:

- Viewing the organisation overview.
- Editing basic business profile information.
- Managing the primary business profile.
- Managing supported business activities.
- Maintaining a single-branch organisation.
- Viewing the organisation structure.
- Creating and editing basic organisational units where implemented.
- Configuring branch identity.
- Managing basic organisation settings.
- Viewing activated modules.
- Managing supported module configuration.
- Recording significant configuration changes.
- Basic organisation readiness checks.
- Role-controlled access to organisation management.

## **26.2 Deferred capabilities**

The following are designed for but not required in the initial release:

- Advanced multi-branch administration.
- Regional management structures.
- Complex multi-entity legal structures.
- Advanced cross-branch reporting relationships.
- Sophisticated restructuring workflows.
- Full organisation-wide configuration inheritance.
- Advanced centralised procurement policies.
- Complex decentralised authority policies.
- Automated expansion planning.
- Advanced organisation intelligence.
- Complex legal entity consolidation.
- Advanced organisational change simulation.

## **26.3 Initial pilot configuration**

For the first stationery and printing business deployment, the expected structure is:

```
DOKU ORGANISATION
│
└── STATIONERY & PRINTING BUSINESS
    │
    └── MAIN BUSINESS LOCATION
        │
        ├── Sales
        ├── Inventory
        ├── Printing
        └── Administration
```

The organisation should be able to expand this structure later without replacing its initial business environment.

# **27. Acceptance Criteria**

## **27.1 Organisation overview**

- An authorised user can view the organisation overview.
- The overview displays relevant organisational information.
- Configuration warnings are presented clearly.
- Information is filtered according to permissions.

## **27.2 Business profile**

- An authorised user can edit permitted profile information.
- Business activities can be reviewed.
- Additional supported activities can be configured.
- Changes are validated and recorded.
- Historical records are preserved.

## **27.3 Organisation structure**

- The organisation hierarchy can be displayed.
- Organisational units can be created where supported.
- Invalid hierarchy changes are rejected.
- Reporting relationships are distinguishable from permissions.
- Changes are auditable.

## **27.4 Branch management**

- The organisation can view its branch directory.
- An authorised user can configure supported branch information.
- Branch status is displayed accurately.
- Branch configuration does not overwrite historical transactions.
- Future multi-branch expansion remains architecturally supported.

## **27.5 Configuration**

- Organisation settings can be managed.
- Branch-level overrides are clearly identified where supported.
- Mandatory policies cannot be bypassed by lower-level administrators.
- Module availability and dependencies are validated.

## **27.6 Governance**

- Sensitive changes require appropriate authority.
- Approval requirements are enforced.
- Users cannot grant themselves additional authority.
- Change history is accessible to authorised users.

## **27.7 Growth and restructuring**

- The architecture supports additional branches and organisational units.
- Future restructuring preserves historical records.
- Expansion proposals can be prepared without automatically executing them.
- Organisational changes are auditable.

# **28. Proposed UI Decision Register**

The following decisions are proposals for review and are not automatically approved architectural decisions.

| ID         | Proposed decision                                                       | Reason                                           |
| ---------- | ----------------------------------------------------------------------- | ------------------------------------------------ |
| ORG-UI-001 | Provide one unified Organisation Management environment                 | Maintains a consistent administrative experience |
| ORG-UI-002 | Separate business profiles from legal entities                          | Prevents conceptual and data-model confusion     |
| ORG-UI-003 | Support multiple business activities                                    | Reflects real-world business operations          |
| ORG-UI-004 | Use Organisation Service as hierarchy authority                         | Preserves platform service ownership             |
| ORG-UI-005 | Provide a visual organisation chart                                     | Improves organisational understanding            |
| ORG-UI-006 | Support branches as organisational units                                | Enables future multi-location growth             |
| ORG-UI-007 | Support departments and teams                                           | Reflects internal work structures                |
| ORG-UI-008 | Separate reporting relationships from permissions                       | Prevents automatic authority escalation          |
| ORG-UI-009 | Support centralised and decentralised management                        | Accommodates different operating models          |
| ORG-UI-010 | Support configuration inheritance where appropriate                     | Reduces repetitive configuration                 |
| ORG-UI-011 | Allow controlled branch-level overrides                                 | Supports local operational requirements          |
| ORG-UI-012 | Support organisation-wide module management                             | Simplifies capability administration             |
| ORG-UI-013 | Support branch-specific module availability                             | Allows different branches to operate differently |
| ORG-UI-014 | Provide controlled branch closure and suspension                        | Preserves records and accountability             |
| ORG-UI-015 | Provide organisation configuration history                              | Supports audit and recovery                      |
| ORG-UI-016 | Introduce structured restructuring workflows                            | Protects organisational integrity                |
| ORG-UI-017 | Provide guided business expansion                                       | Supports business growth                         |
| ORG-UI-018 | Integrate Doku Intelligence for recommendations                         | Improves administrative decision support         |
| ORG-UI-019 | Require human approval for consequential organisational changes         | Preserves owner authority                        |
| ORG-UI-020 | Keep advanced multi-entity management outside initial V1 scope          | Maintains realistic implementation scope         |
| ORG-UI-021 | Preserve historical organisational references                           | Protects reporting and transaction integrity     |
| ORG-UI-022 | Make organisational settings scope-aware                                | Prevents configuration ambiguity                 |
| ORG-UI-023 | Integrate organisation changes with platform events                     | Supports coordinated Doku workflows              |
| ORG-UI-024 | Keep Organisation Management independent of individual business modules | Maintains universal platform architecture        |

# **29. Final Design Position**

Business Profile & Organisation Management is the long-term administrative foundation through which an organisation maintains its identity, structure and operating model inside Doku.

It connects the initial onboarding process with the ongoing evolution of the business.

The organisation must be able to start small, introduce new activities, add branches, establish departments, delegate responsibilities and adopt additional capabilities without losing continuity.

Doku should not treat organisational growth as a collection of unrelated setup tasks. It should provide a connected environment in which structural changes are understood, validated, authorised and reflected across the relevant business components.

The guiding principle is:

**One organisation. One connected business environment. A structure that grows with the business.**

**End of document.**