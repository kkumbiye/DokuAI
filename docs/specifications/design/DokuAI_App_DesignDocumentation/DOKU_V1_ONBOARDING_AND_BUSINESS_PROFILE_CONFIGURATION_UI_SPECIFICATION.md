# **Doku V1 — Onboarding & Business Profile Configuration UI Specification**

**Filename:** `DOKU_V1_ONBOARDING_AND_BUSINESS_PROFILE_CONFIGURATION_UI_SPECIFICATION.md`\
**Document status:** V1 UI specification\
**Product:** Doku\
**Developer:** DokuAI\
**Version:** 1.0

# **1. Purpose and Product Definition**

## **1.1 Purpose**

Onboarding & Business Profile Configuration defines how a business enters, configures and activates its Doku environment.

Doku is designed as one universal business operating environment serving many different industries. It must therefore avoid forcing every business through the same rigid setup process.

A stationery and printing business, restaurant, supermarket, hardware store, wholesale supplier and clothing retailer have different operational needs. They may share foundational capabilities, but their products, services, workflows, roles, equipment and reporting requirements differ.

Onboarding provides the guided process through which Doku learns how a business operates and prepares an appropriate working environment.

The objective is to make business setup understandable to a new user without sacrificing the configuration depth required by more advanced organisations.

## **1.2 Product definition**

Onboarding & Business Profile Configuration is the guided business establishment and configuration environment within Doku.

It enables an organisation to:

- Establish its business identity.
- Select and configure its business profile.
- Define its organisation structure.
- Configure branches and departments.
- Activate relevant Doku capabilities.
- Configure products and services.
- Establish employees, roles and authority.
- Set financial and regional preferences.
- Configure supported hardware.
- Import existing business information.
- Choose deployment preferences.
- Configure Doku Intelligence.
- Create initial workspaces.
- Validate readiness before beginning operations.

## **1.3 Core design principle**

**Doku should adapt to the business, rather than requiring the business to adapt to Doku.**

Business profiles provide a starting configuration, not a permanent restriction.

A business can activate additional capabilities, change its profile, introduce new workflows, establish new branches and grow into more complex organisational structures without needing a different Doku application.

# **2. Product Boundaries**

Onboarding coordinates the initial setup of Doku. It does not replace the specialised components responsible for each configuration domain.

| Configuration area      | Responsible Doku capability                 |
| ----------------------- | ------------------------------------------- |
| Business identity       | Business Profile Configuration              |
| Organisation structure  | Organisation Manager                        |
| Users and identities    | Identity Service                            |
| Roles and permissions   | Authority Service                           |
| Business modules        | Component Runtime and Configuration Service |
| Products and services   | Inventory and relevant business components  |
| Financial configuration | Finance Centre                              |
| Customers and suppliers | Customer Centre and Procurement Centre      |
| Printers and scanners   | System Guardian                             |
| File import             | Data Import and Migration services          |
| Workspace setup         | Workspace Manager                           |
| AI configuration        | Doku Intelligence Platform                  |
| Deployment              | Deployment Service                          |
| Security policies       | Security Centre and Trust Service           |

Onboarding coordinates these capabilities through their existing APIs and workflows. It must not create duplicate identity, finance, organisation or deployment systems.

# **3. Onboarding Design Principles**

The onboarding experience follows these principles:

1. **Guided but flexible:** Users receive clear instructions without being trapped in a rigid wizard.
2. **Progressive configuration:** Essential setup comes first; advanced settings can be completed later.
3. **Industry-aware:** Questions and recommendations adapt to the selected business profile.
4. **Universal architecture:** Business profiles configure the same Doku platform rather than creating separate editions.
5. **Human approval:** Important business, financial, legal and authority settings require confirmation.
6. **Transparent recommendations:** Doku explains why it recommends particular settings or modules.
7. **Resumable:** Users can save progress and return later.
8. **Accessible language:** Business owners should not need technical knowledge to complete onboarding.
9. **Data ownership:** Business information remains under the organisation's control.
10. **Growth-ready:** Initial configuration must not prevent future expansion.
11. **Locally adaptable:** Currency, tax, address and regional settings
12. **Deployment-aware:** Local, cloud and hybrid deployment choices must be clearly explained.
13. **Privacy-conscious:** Doku must not transfer private business data to Doku Prime without an explicitly authorised purpose and permitted data flow.
14. **No false readiness:** Doku must distinguish completed setup, optional setup and unresolved blockers.

# **4. Onboarding Entry Points**

Onboarding must support multiple entry points throughout the life of a business.

## **4.1 First launch**

The first launch experience begins when Doku is installed and opened for the first time.

The user is presented with:

- Welcome to Doku.
- A brief explanation of what Doku does.
- An option to create a new business environment.
- An option to join an existing organisation.
- An option to restore or import an existing Doku environment, where supported.

The initial screen should not overwhelm the user with technical configuration.

## **4.2 Create a new business**

This is the primary onboarding path.

The user establishes a new organisation and configures its initial business environment.

## **4.3 Join an existing organisation**

An employee or manager joining an existing organisation should not create another business profile.

Instead, the process should:

1. Identify the existing organisation.
2. Authenticate the user.
3. Verify the invitation or joining authority.
4. Assign the appropriate organisational membership.
5. Apply the authorised role and permissions.
6. Load the appropriate workspace.

Joining an organisation must be controlled by the Identity and Authority services.

## **4.4 Restore an existing environment**

Where a valid backup or migration package is available, an authorised user may restore an existing Doku environment.

The restoration process must verify:

- Package integrity.
- Compatibility.
- Version requirements.
- Organisation identity.
- Required dependencies.
- Encryption and access requirements.
- Backup completeness.

Restoration must not silently overwrite an existing organisation.

## **4.5 Reopen setup later**

An authorised user can reopen relevant configuration areas through:

- Command Centre.
- Business Profile settings.
- Organisation Manager.
- Administration Centre.
- Workspace Manager.

Onboarding must not be a one-time locked process.

# **5. Onboarding Application Shell**

The onboarding environment uses the established Doku desktop UI shell and design system.

It should feel like part of Doku rather than a separate installation application.

## **5.1 Main layout**

```
┌───────────────────────────────────────────────────────────────────┐
│ DOKU LOGO       BUSINESS SETUP                  HELP     PROFILE   │
├───────────────────────────────────────────────────────────────────┤
│                                                                   │
│  SETUP PROGRESS                MAIN CONFIGURATION AREA            │
│                                                                   │
│  ● Welcome                    ┌────────────────────────────────┐  │
│  ● Business Profile           │                                │  │
│  ○ Business Identity          │       Current setup page       │  │
│  ○ Organisation               │                                │  │
│  ○ Modules                    │                                │  │
│  ○ Products & Services        │                                │  │
│  ○ Workforce                  │                                │  │
│  ○ Financial Settings         │                                │  │
│  ○ Hardware                   │                                │  │
│  ○ Data Import                │                                │  │
│  ○ Deployment                 │                                │  │
│  ○ Intelligence               │                                │  │
│  ○ Workspace                  │                                │  │
│  ○ Readiness                  │                                │  │
│                                └────────────────────────────────┘  │
│                                                                   │
├───────────────────────────────────────────────────────────────────┤
│ SAVE PROGRESS                         BACK        CONTINUE         │
└───────────────────────────────────────────────────────────────────┘
```

## **5.2 Navigation regions**

| Region                  | Responsibility                                       |
| ----------------------- | ---------------------------------------------------- |
| Header                  | Doku identity, setup title, help and user profile    |
| Progress navigation     | Shows completed, current, optional and pending steps |
| Main configuration area | Displays the current setup task                      |
| Contextual guidance     | Explains fields and recommends configurations        |
| Footer navigation       | Save, Back, Continue and Exit                        |
| Doku Assistant          | Provides conversational setup assistance             |

## **5.3 Progress states**

Each onboarding stage supports the following states:

- Not started.
- In progress.
- Completed.
- Requires attention.
- Optional.
- Blocked.
- Skipped with acknowledgement.

A skipped optional step must not be presented as completed.

## **5.4 Saving and recovery**

Doku should automatically save onboarding progress.

The system must:

- Save after meaningful configuration changes.
- Maintain a resumable setup session.
- Detect incomplete or inconsistent configuration.
- Preserve previously completed steps.
- Allow authorised users to revisit earlier steps.
- Avoid losing data after an unexpected application shutdown.

The user should see when the latest changes have been saved.

# **6. Welcome and First-Launch Experience**

## **6.1 Welcome screen**

This section describes the first screen users encounter when starting a new Doku environment.

The welcome screen introduces Doku without presenting a long technical explanation.

### **Primary content**

- Doku logo and product identity.
- Welcome heading.
- Short explanation of Doku's business capabilities.
- Start a new business setup.
- Join an existing business.
- Restore an existing environment.
- Help and onboarding guidance.

### **Example welcome message**

> Welcome to Doku.
>
> Your business, organised in one intelligent environment.
>
> Doku helps you manage daily operations, customers, products, finances, creative work and business growth. Let's configure your workspace around the way your business operates.

## **6.2 Setup ownership**

Before creating a business environment, Doku establishes who is initiating the setup.

The first user creating a new organisation becomes its initial organisation owner, subject to the platform's identity and authority rules.

The initial owner should be able to:

- Establish the business profile.
- Configure the organisation.
- Invite employees.
- Assign roles.
- Configure approval authority.
- Control business settings.
- Authorise future administrators.

The application must distinguish between:

- Doku account identity.
- Organisation membership.
- Business ownership.
- Administrative authority.

These are related but separate concepts.

## **6.3 Initial setup options**

| Option               | Description                                |
| -------------------- | ------------------------------------------ |
| Start fresh          | Create a new business environment          |
| Join an organisation | Join an existing Doku organisation         |
| Restore backup       | Restore an existing environment            |
| Import business data | Import supported existing business records |

Not every option must be available in every deployment or V1 installation.

# **7. Business Discovery and Profile Selection**

## **7.1 Purpose**

Business discovery identifies the type of business Doku is being configured for.

The objective is not merely to collect an industry label. Doku needs enough information to recommend appropriate modules, workflows, dashboards and configuration defaults.

## **7.2 Business profile selection screen**

The screen should display business profile cards with:

- Profile name.
- Short description.
- Typical business activities.
- Recommended modules.
- Example workflows.
- Option to view details.

### **Initial profile catalogue**

| Business profile              | Typical activities                                               |
| ----------------------------- | ---------------------------------------------------------------- |
| Stationery & Printing         | Retail stationery, photocopying, printing and document services  |
| General Retail                | Selling general consumer products                                |
| Trade Store                   | Retailing household and everyday goods                           |
| Supermarket                   | Grocery and high-volume retail                                   |
| Wholesale Supplier            | Bulk sales and business-to-business supply                       |
| Hardware & Building Materials | Construction supplies, tools and materials                       |
| Clothing Retailer             | Clothing, footwear and accessories                               |
| Restaurant & Food Service     | Food preparation, sales and service                              |
| Pharmacy                      | Pharmacy retail and relevant regulated workflows                 |
| Custom Business               | Configure an organisation without a predefined industry template |

These profiles are starting templates, not rigid editions.

## **7.3 Business profile details**

After selecting a profile, the user can inspect:

- Profile description.
- Recommended capabilities.
- Optional capabilities.
- Typical workflows.
- Suggested employee roles.
- Suggested dashboards.
- Common equipment.
- Typical reporting requirements.

Example: Stationery & Printing.

```
STATIONERY & PRINTING

Recommended capabilities

[✓] Point of Sale
[✓] Inventory Management
[✓] Customer Management
[✓] Printing Centre
[✓] Procurement
[✓] Finance Centre
[✓] Creative Studio
[✓] Business Intelligence

Optional capabilities

[ ] Marketing Centre
[ ] Fleet & Logistics
[ ] Online Store
[ ] Advanced Manufacturing
[ ] Multi-Branch Management
```

The final module configuration is confirmed in the Module Configuration stage.

## **7.4 Multiple business activities**

Some organisations operate more than one business activity.

For example:

- A stationery shop also provides printing services.
- A hardware store also supplies building contractors.
- A supermarket also operates wholesale supply.
- A clothing retailer also sells online.

Doku should support:

- One primary business profile.
- Additional business activities.
- Multiple operating divisions.
- Separate branches.
- Multiple legal entities where supported by the organisation model.

The user must not be forced to create separate Doku installations merely because the business has several activities.

## **7.5 Custom profile configuration**

A custom business profile allows an organisation to describe its activities when no predefined template is suitable.

Doku can recommend modules based on the description, but recommendations must remain reviewable.

The system must not silently activate paid services, external integrations or privileged capabilities.

# **8. Industry and Business-Type Configuration**

## **8.1 Business operating model**

The selected profile provides the initial operating model.

Doku should identify relevant characteristics such as:

- Retail.
- Wholesale.
- Service-based.
- Manufacturing.
- Food service.
- Professional services.
- Distribution.
- Online commerce.
- Mixed operations.

A business may select multiple operating models.

## **8.2 Operational characteristics**

Depending on the selected profile, Doku may ask about:

- Whether products are sold individually or in bulk.
- Whether services are delivered by appointment.
- Whether products are manufactured or assembled.
- Whether customers receive credit.
- Whether orders require production.
- Whether deliveries are performed.
- Whether inventory is stored in multiple locations.
- Whether the business operates online.
- Whether customer-specific pricing is required.

Only relevant questions should be shown.

## **8.3 Conditional questions**

The onboarding engine must support conditional fields and branching.

For example:

```
Does your business provide printing services?

    YES
      ├── Do you offer colour printing?
      ├── Do you offer photocopying?
      ├── Do you offer scanning?
      ├── Do customers submit digital files?
      └── Do you provide document preparation?

    NO
      └── Continue to the next relevant setup stage.
```

Conditional questions must be driven by versioned configuration definitions rather than hard-coded industry-specific screens.

## **8.4 Business size**

Doku may ask for an approximate business size to improve initial recommendations.

Suggested categories:

- Individual operator.
- Small business.
- Growing business.
- Medium-sized business.
- Large organisation.

Employee count, transaction volume and branch count may be collected separately where useful.

Business size must not be used to restrict legitimate platform capabilities.

# **9. Business Identity and Legal Information**

## **9.1 Purpose**

This stage establishes the identity of the organisation and its business records.

The information is used by relevant Doku components for:

- Receipts.
- Invoices.
- Quotations.
- Reports.
- Business correspondence.
- Supplier documentation.
- Tax and financial configuration.
- Organisation records.

## **9.2 Business identity screen**

Fields include:

| Field                | Description                             | Requirement |
| -------------------- | --------------------------------------- | ----------- |
| Business name        | Trading or commonly used name           | Required    |
| Legal name           | Registered legal name, where applicable | Conditional |
| Business description | Short description of operations         | Optional    |
| Business logo        | Organisation logo                       | Optional    |
| Business email       | Official business contact               | Optional    |
| Business phone       | Contact number                          | Optional    |
| Website              | Business website                        | Optional    |
| Postal address       | Postal contact address                  | Optional    |
| Physical address     | Business location                       | Recommended |
| Country              | Country of operation                    | Required    |
| Region/province      | Regional location                       | Optional    |
| City/district        | Locality                                | Optional    |

## **9.3 Legal and registration information**

Where applicable, the user may enter:

- Business registration number.
- Tax identification number.
- Registration authority.
- Registration date.
- Legal structure.
- Registered address.
- Licence or permit references.

These fields must be configurable by country and business type.

Doku must not imply that entering a registration number verifies legal registration.

External verification should only be represented as completed when a supported authoritative verification service has actually confirmed it.

## **9.4 Papua New Guinea configuration**

For an organisation operating in Papua New Guinea, Doku should support configurable information relevant to the local operating environment.

Examples include:

- Business registration details.
- Relevant tax identification details.
- Province and district.
- Local business address.
- PNG Kina as a currency option.
- Local phone number formats.
- Regional date and time settings.

Doku must not hard-code unverified legal, tax or regulatory requirements.

The exact applicability of registration, tax and licensing fields must be established through verified country-specific configuration.

## **9.5 Business branding**

Users may upload:

- Business logo.
- Business profile image.
- Brand colours.
- Optional brand typography.
- Invoice and receipt branding.

Doku should provide basic logo validation and image preview.

Branding settings should be shared with relevant components, including:

- POS.
- Finance Centre.
- Creative Studio.
- Marketing Centre.
- Customer Centre.
- Document generation.

# **10. Organisation Structure and Branch Setup**

## **10.1 Purpose**

This stage establishes how the business is organised.

Doku must support a simple one-person business and a complex organisation with several branches, departments and management levels.

## **10.2 Organisation structure**

The Organisation Manager owns the organisation hierarchy.

A possible structure is:

```
Doku Organisation
│
├── Head Office
│   ├── Administration
│   ├── Finance
│   ├── Procurement
│   └── Management
│
├── Branch A
│   ├── Sales
│   ├── Inventory
│   └── Operations
│
└── Branch B
    ├── Sales
    ├── Inventory
    └── Operations
```

The diagram is illustrative. Businesses are not required to use this structure.

## **10.3 Initial organisation setup**

The first configuration asks:

- Does the business operate from one location?
- Does it have multiple branches?
- Does it have departments?
- Is there a central office?
- Are branches independently managed?
- Is stock shared or separately controlled?

Doku should recommend a suitable structure based on the answers.

## **10.4 Branch configuration**

Where branches are required, the user can create an initial branch.

Fields include:

- Branch name.
- Branch code.
- Branch address.
- Branch contact details.
- Branch manager, if appointed.
- Operating status.
- Time zone, where different.
- Inventory location.
- Financial reporting relationship.

A branch can be created without immediately configuring every department or employee.

## **10.5 Growth-ready configuration**

A one-branch business must be able to add further branches later.

Initial setup must not create a structure that prevents:

- Multi-branch inventory.
- Branch-level reporting.
- Regional management.
- Central procurement.
- Consolidated finance.
- Delegated approvals.

## **10.6 Organisation configuration safeguards**

- Only authorised users can create or modify organisation structures.
- Branch deletion must require confirmation.
- Historical transactions must retain their original organisational references.
- Reorganisation must not silently rewrite historical financial records.
- Changes must be audited.

# **11. Business Modules and Capability Activation**

## **11.1 Purpose**

This stage configures the Doku capabilities that the organisation needs.

The system must distinguish between:

1. Platform services required for Doku to operate.
2. Business capabilities activated for the organisation.
3. Optional integrations with external providers.
4. Future capabilities that are not yet available in the installed release.

## **11.2 Module selection screen**

Modules should be grouped into meaningful categories.

### **Business operations**

- Command Centre.
- Point of Sale.
- Inventory Centre.
- Procurement Centre.
- Operations Centre.
- Customer Centre.
- Administration & Workforce Centre.

### **Finance and intelligence**

- Finance Centre.
- Business Intelligence Centre.
- Doku Intelligence.
- Agent Studio.

### **Creative and customer engagement**

- Creative Studio.
- Printing Centre.
- Marketing Centre.
- Business Presence Studio.

### **System and administration**

- System Guardian.
- Device Manager.
- Security Centre.
- Workspace Manager.
- Organisation Manager.

### **Optional future capability families**

- Fleet & Logistics.
- Live Video Communication.
- CCTV/NVR integrations.
- Advanced enterprise management.
- External developer components.

Availability depends on the installed release, licence and deployment.

## **11.3 Module recommendation engine**

Doku recommends capabilities based on:

- Primary business profile.
- Additional business activities.
- Operating model.
- Business size.
- Branch structure.
- Services offered.
- User-selected requirements.

Every recommendation should include a short explanation.

Example:

> Printing Centre is recommended because your business provides photocopying, scanning and customer printing services. It provides job intake, file handling, production tracking and collection management.

## **11.4 Module activation behaviour**

When a user activates a module, Doku should:

1. Check availability.
2. Check dependencies.
3. Check licence requirements.
4. Present required permissions.
5. Prepare the configuration.
6. Activate the capability.
7. Confirm successful activation.
8. Add relevant navigation entries and workspace options.

If activation fails, the user must receive an understandable explanation and recovery option.

## **11.5 Module dependencies**

Some modules depend on foundational services or other capabilities.

For example:

| Capability            | Potential dependency                               |
| --------------------- | -------------------------------------------------- |
| POS                   | Identity, Authority, Data, Product Catalogue       |
| Inventory             | Identity, Authority, Data, Organisation            |
| Finance               | Identity, Authority, Data, Audit                   |
| Printing Centre       | File Management, Customer Centre, Order Management |
| Agent Studio          | Doku Intelligence, Authority, Trust                |
| Business Intelligence | Data Services, reporting permissions               |
| Fleet & Logistics     | Organisation, Identity, Maps integration           |

Dependencies must be defined in component manifests and platform configuration rather than maintained as arbitrary onboarding rules.

## **11.6 Future module changes**

Authorised administrators can activate additional modules after onboarding.

Deactivation must consider:

- Active workflows.
- Existing records.
- Data retention.
- Dependencies.
- Scheduled tasks.
- Outstanding approvals.
- External integrations.

Deactivation must not automatically delete business data.

# **12. Initial Products and Services Configuration**

## **12.1 Purpose**

The organisation needs an initial catalogue of the products and services it sells or provides.

The catalogue should be shared across relevant Doku capabilities.

There must not be separate disconnected product records for POS, Inventory, Procurement and Marketing.

## **12.2 Catalogue setup options**

The user can choose:

- Enter products manually.
- Enter services manually.
- Import a spreadsheet.
- Import a supported file.
- Start with an empty catalogue.
- Use an industry-specific template, where available.

## **12.3 Product information**

Initial product fields may include:

| Field            | Description                              |
| ---------------- | ---------------------------------------- |
| Product name     | Name displayed in Doku                   |
| Product code     | Internal identifier                      |
| Barcode          | Optional barcode                         |
| Category         | Product category                         |
| Description      | Product details                          |
| Unit of measure  | Each, packet, box, kilogram, litre, etc. |
| Cost price       | Purchase or acquisition cost             |
| Selling price    | Standard selling price                   |
| Initial quantity | Opening stock quantity                   |
| Reorder level    | Stock alert threshold                    |
| Supplier         | Preferred supplier, if known             |
| Tax category     | Configured tax treatment, if applicable  |

Financial and tax fields must follow the Finance Centre's configuration and validation rules.

## **12.4 Service information**

Service records may include:

- Service name.
- Service code.
- Description.
- Standard price.
- Pricing method.
- Estimated duration.
- Required resources.
- Applicable tax category.

For a stationery and printing business, example services include:

- Black-and-white photocopying.
- Colour photocopying.
- Document printing.
- Scanning.
- Document formatting.
- Laminating.
- Binding.
- Graphic design.

## **12.5 Industry-specific setup**

The product and service interface should adapt to the selected profile.

For a stationery and printing business, Doku may recommend:

- Paper categories.
- Stationery categories.
- Printing services.
- Photocopying services.
- Binding and laminating services.
- Printing materials.
- Ink and toner.
- Production equipment resources.

For a restaurant, it may instead recommend food categories, menu items and ingredient inventory.

## **12.6 Opening stock**

The user may enter opening stock manually or import it.

Doku should clearly identify opening stock as an initial inventory event.

It must not silently treat opening quantities as ordinary purchases.

The system should record:

- Opening quantity.
- Valuation method.
- Effective date.
- Source of the opening data.
- User who authorised the entry.

## **12.7 V1 implementation**

The V1 onboarding process should support:

- Manual product creation.
- Manual service creation.
- Basic category setup.
- CSV import where implemented.
- Opening stock entry.
- Basic price configuration.

Advanced bulk catalogue management can continue in Inventory Centre after onboarding.

# **13. Workforce, Roles and Permissions**

## **13.1 Purpose**

This stage establishes the initial workforce and defines who can perform which business activities.

Doku must separate identity, organisation membership, role assignment and permission authority.

## **13.2 Initial owner**

The first organisation owner receives the initial administrative authority required to configure the business.

This must not create an unchangeable superuser identity.

The organisation should support additional authorised administrators and ownership transfer through governed procedures.

## **13.3 Employee setup**

The owner can:

- Add employees.
- Invite users.
- Create employee records.
- Assign branch membership.
- Assign departments.
- Assign one or more roles.
- Configure employment status.

Employee records and user login identities are distinct.

A person may have an employee record without yet having an active Doku login.

## **13.4 Role templates**

Doku provides suggested templates.

| Role                | Typical responsibilities             |
| ------------------- | ------------------------------------ |
| Business Owner      | Overall business authority           |
| Business Manager    | Daily business management            |
| Branch Manager      | Branch operations                    |
| Cashier             | Sales and payment processing         |
| Sales Assistant     | Customer sales                       |
| Stock Controller    | Inventory activities                 |
| Printing Operator   | Printing job production              |
| Finance Officer     | Financial records and reconciliation |
| Procurement Officer | Purchasing and supplier coordination |
| Administrator       | Assigned administrative duties       |
| IT Officer          | Technical and device administration  |

These are templates, not fixed permission packages.

## **13.5 Role configuration**

A role includes:

- Role name.
- Description.
- Organisational scope.
- Dashboard.
- Responsibilities.
- Accessible modules.
- Allowed actions.
- Approval authority.
- Reporting obligations.

## **13.6 Permission configuration**

The interface must distinguish:

- Viewing information.
- Creating records.
- Editing records.
- Approving transactions.
- Executing sensitive actions.
- Managing other users.
- Configuring permissions.

A user having access to a dashboard does not automatically have authority to perform every action visible on it.

## **13.7 Approval limits**

Where relevant, the owner can define approval limits for:

- Discounts.
- Refunds.
- Customer credit.
- Supplier payments.
- Purchase orders.
- Stock adjustments.
- Financial corrections.

Limits must be validated by the Authority Service.

## **13.8 Initial workforce setup options**

The user can choose:

- Owner only.
- Add employees now.
- Invite employees later.
- Import supported employee information.

Doku should not force a new small business to create employee records before it can begin operating.

## **13.9 AI and employee roles**

AI agents must have distinct identities and permissions.

Onboarding must never grant an AI agent the organisation owner's unrestricted authority.

Any AI-enabled operational action must follow the approved authority, permission and autonomy policies.

# **14. Financial and Regional Configuration**

## **14.1 Purpose**

This stage establishes the foundational financial and regional settings used throughout Doku.

The settings influence:

- POS.
- Finance Centre.
- Invoices.
- Receipts.
- Reports.
- Inventory valuation.
- Customer accounts.
- Supplier accounts.
- Business Intelligence.

## **14.2 Regional settings**

Fields include:

| Field             | Description                           |
| ----------------- | ------------------------------------- |
| Country           | Primary operating country             |
| Time zone         | Local business time zone              |
| Currency          | Primary operating currency            |
| Date format       | Preferred date display                |
| Time format       | 12-hour or 24-hour                    |
| Language          | Primary interface language            |
| Number format     | Decimal and thousands separators      |
| Measurement units | Metric, imperial or configurable      |
| Address format    | Country-specific address presentation |

Regional settings should use standard locale identifiers and time-zone databases where appropriate.

## **14.3 Papua New Guinea defaults**

For a PNG business, the recommended initial configuration should support:

- Country: Papua New Guinea.
- Currency: Papua New Guinea Kina (PGK).
- Time zone: Select the appropriate PNG time zone.
- Measurement: Metric.
- Phone number: Internationally aware formatting.
- Address fields: Province, district and locality where relevant.

The user must be able to change applicable settings.

## **14.4 Financial configuration**

The user should select a financial operating mode.

| Mode         | Intended user                                           |
| ------------ | ------------------------------------------------------- |
| Simple       | Small businesses needing basic financial records        |
| Professional | Businesses requiring more detailed accounting           |
| Advanced     | Organisations with more complex accounting requirements |

These modes adjust interface complexity, not the integrity of underlying financial records.

## **14.5 Financial setup fields**

- Financial year start.
- Default currency.
- Cash account.
- Bank accounts, where applicable.
- Payment methods.
- Invoice numbering preferences.
- Receipt numbering preferences.
- Expense categories.
- Opening balances, where supported.
- Tax configuration.

## **14.6 Tax configuration**

Tax configuration must be country-specific and versioned.

Doku must not assume that a business is registered for a particular tax or automatically apply an unverified rate.

The user should be able to:

- Select applicable tax treatment.
- Configure supported tax categories.
- Enter verified tax identifiers.
- Review tax settings.
- Defer advanced tax configuration where permitted.

Tax configuration should be reviewed before financial transactions begin.

## **14.7 Payment methods**

The user may configure the payment methods accepted by the business.

Examples:

- Cash.
- Bank transfer.
- Card, where supported.
- Mobile or electronic payment, where supported.
- Customer account or approved credit.

Payment integrations must be activated only when supported and properly configured.

Doku must not present an unintegrated payment method as though it can automatically verify or receive payments.

## **14.8 Opening balances**

Where a business is migrating from an existing system, it may need to establish opening balances.

This requires a controlled process:

1. Identify relevant accounts.
2. Enter or import balances.
3. Identify the effective date.
4. Validate balancing requirements.
5. Review supporting information.
6. Obtain authorised confirmation.
7. Record an auditable opening-balance event.

Doku must not fabricate balancing entries to hide incomplete migration data.

# **15. Hardware, Printers and Scanners Setup**

## **15.1 Purpose**

Doku must help the user prepare the computer and connected devices needed to operate the business.

Hardware setup is especially relevant to stationery and printing businesses.

## **15.2 Device discovery**

The System Guardian and Device Manager should identify supported devices, including:

- Printers.
- Scanners.
- Combined printer/scanner devices.
- Barcode scanners.
- Cash drawers.
- Receipt printers.
- Supported external storage devices.

Discovery must use supported operating-system interfaces and device drivers.

## **15.3 Hardware configuration screen**

```
HARDWARE SETUP

Detected devices

┌──────────────────────────────────────────────────────────────┐
│ Device                  Status          Action               │
├──────────────────────────────────────────────────────────────┤
│ Office Printer          Detected        Configure            │
│ Receipt Printer         Not detected    Troubleshoot         │
│ Document Scanner       Detected        Configure            │
│ Barcode Scanner        Detected        Test                  │
└──────────────────────────────────────────────────────────────┘

[Refresh devices]                     [Continue without devices]
```

## **15.4 Printer configuration**

For each supported printer, Doku should allow:

- Display name.
- Device selection.
- Paper sizes.
- Default paper source, where supported.
- Colour or monochrome capability.
- Duplex capability.
- Print quality.
- Default printer assignment.
- Test print.

## **15.5 Scanner configuration**

Where supported:

- Select scanner.
- Set resolution.
- Set colour mode.
- Configure output format.
- Test scanning.
- Configure destination folder.
- Configure OCR processing preferences.

OCR and document classification must remain subject to user review where results are uncertain.

## **15.6 Barcode scanners**

Doku should support common keyboard-emulation barcode scanners in V1.

Advanced device integration may be introduced later.

## **15.7 Cash drawers and receipt printers**

The POS configuration may require:

- Receipt printer selection.
- Cash drawer connection.
- Supported opening mechanism.
- Test receipt.
- Test drawer operation.

The user must be informed when a device is detected but not fully supported.

## **15.8 Device safety**

Doku must not:

- Execute software from connected USB storage.
- Silently install drivers.
- Modify system device settings without appropriate permission.
- Claim a printer is ready when a test has not confirmed operation.

# **16. Data Import and Migration**

## **16.1 Purpose**

Many businesses already have records stored in spreadsheets, documents or other business applications.

Doku should provide a controlled migration experience.

## **16.2 Import sources**

Potential sources include:

- CSV files.
- XLSX spreadsheets.
- Supported database exports.
- Previous Doku backups.
- Supported third-party application exports.
- Manually entered information.

## **16.3 Import categories**

- Products.
- Services.
- Inventory quantities.
- Customers.
- Suppliers.
- Employees.
- Price lists.
- Opening financial balances.
- Historical transactions, where supported.

## **16.4 Import workflow**

```
SELECT SOURCE
     │
     ▼
UPLOAD OR SELECT FILE
     │
     ▼
INSPECT FILE
     │
     ▼
MAP SOURCE FIELDS
     │
     ▼
VALIDATE RECORDS
     │
     ▼
PREVIEW IMPORT
     │
     ▼
AUTHORISE IMPORT
     │
     ▼
IMPORT RECORDS
     │
     ▼
RECONCILIATION REPORT
```

## **16.5 Import inspection**

Doku should identify:

- File format.
- File size.
- Column headings.
- Record count.
- Empty fields.
- Duplicate records.
- Invalid values.
- Unsupported fields.
- Potential encoding problems.

## **16.6 Field mapping**

Users must be able to map source fields to Doku fields.

Doku may suggest mappings but must allow the user to review and correct them.

## **16.7 Import preview**

The preview must display:

- Records ready to import.
- Records with warnings.
- Records that cannot be imported.
- Potential duplicates.
- Records requiring manual correction.

## **16.8 Import authority**

Importing data can materially affect business records.

The process must:

- Require appropriate permission.
- Present a final preview.
- Record the authorised user.
- Record the source file and import date.
- Maintain an import result report.
- Provide recovery options where technically possible.

## **16.9 Migration limitations**

The V1 implementation should prioritise:

- CSV product import.
- CSV customer import.
- CSV supplier import.
- Opening inventory quantities.
- Basic opening financial information where supported.

Full migration from arbitrary accounting systems is not a V1 requirement.

# **17. Deployment Configuration**

## **17.1 Purpose**

Doku supports local, cloud and hybrid deployment models.

Onboarding must explain these options in business language rather than requiring users to understand infrastructure architecture.

## **17.2 Deployment options**

| Deployment | Description                                                  | Typical use                                                |
| ---------- | ------------------------------------------------------------ | ---------------------------------------------------------- |
| Local      | Doku operates using local business infrastructure            | Single computer or local environment                       |
| Cloud      | Supported Doku services operate through cloud infrastructure | Organisations needing remote access                        |
| Hybrid     | Local business operation with selected cloud services        | Businesses needing local continuity and cloud capabilities |

The availability of each option depends on the installed release and infrastructure.

## **17.3 V1 deployment recommendation**

For the initial Doku V1 stationery and printing pilot:

- Single-computer installation.
- Local Django backend.
- Local database.
- Local file storage.
- Local-first business operation.
- Configurable backup destination.
- Optional authorised external AI provider integration.

The V1 implementation should not pretend to offer a complete multi-branch cloud architecture before those capabilities are implemented.

## **17.4 Deployment explanation**

Doku should explain:

**Local operation**

Your core business activities can operate on your own computer or supported local infrastructure.

**Cloud services**

Selected capabilities can use supported cloud infrastructure where configured and authorised.

**Hybrid operation**

Local business operations can work alongside selected cloud services.

## **17.5 Doku Prime relationship**

Doku Prime is the central DokuAI intelligence and ecosystem platform.

It must not receive unrestricted private business information.

Onboarding should explain that:

- Local business data remains within the business environment by default.
- External AI requests are subject to configured permissions and privacy controls.
- Approved technical telemetry may be transmitted under defined policies.
- Private customer records and business transactions must not be sent to Doku Prime merely because an installation is registered.

## **17.6 Deployment configuration safeguards**

- Deployment changes require appropriate authority.
- Network exposure must be explicitly configured.
- Remote access must use approved secure mechanisms.
- Local backups must be configured and verified.
- Cloud connections must be authenticated.
- Sensitive data transfers must pass through the Privacy Gateway.

# **18. Doku Intelligence Configuration**

## **18.1 Purpose**

Doku Intelligence introduces AI-assisted capabilities into the business environment.

Onboarding should allow the organisation to configure its preferred intelligence behaviour without requiring users to understand model infrastructure.

## **18.2 Intelligence configuration screen**

The screen should contain:

- Doku Intelligence activation.
- Assistant appearance.
- Language and communication preferences.
- Voice preferences, where supported.
- AI provider configuration.
- Privacy and data-transfer settings.
- AI capability preferences.
- Approval and autonomy controls.

## **18.3 Assistant appearance**

Users may select:

- Neutral presentation.
- Male presentation.
- Female presentation.

Where voice and visual presentation are available, these preferences should be configurable independently.

Appearance must never affect permissions, model capabilities or decision authority.

## **18.4 Communication preferences**

Possible settings include:

- Preferred language.
- Formal or conversational communication.
- Response detail.
- Voice interaction preference.
- Notification preferences.

## **18.5 AI capability activation**

The user may activate supported capabilities such as:

- Writing assistance.
- Document assistance.
- OCR and document understanding.
- Business analysis.
- Creative assistance.
- Product and inventory insights.
- Operational assistance.

The availability of each capability depends on the installed release and configured providers.

## **18.6 AI provider configuration**

Where an external AI provider is used, Doku must support a controlled configuration process.

This includes:

- Provider selection.
- Authentication configuration.
- Connectivity testing.
- Model capability selection.
- Usage and cost settings, where available.
- Data-transfer permissions.
- Failure and fallback behaviour.

Credentials must be stored securely and must not be exposed in ordinary logs or interface messages.

## **18.7 Privacy configuration**

The user should be able to understand which information may be processed externally.

Data categories should distinguish:

- Public business information.
- Internal operational information.
- Customer information.
- Employee information.
- Financial information.
- Confidential documents.
- Credentials and security information.

Sensitive categories require appropriate restrictions.

The user must not be presented with a blanket consent that bypasses the platform's mandatory privacy controls.

## **18.8 Autonomy configuration**

Doku should introduce AI autonomy gradually.

Suggested levels:

| Level | Behaviour                                                   |
| ----- | ----------------------------------------------------------- |
| 0     | AI provides information only                                |
| 1     | AI recommends actions                                       |
| 2     | AI prepares actions for approval                            |
| 3     | AI executes specifically authorised low-risk actions        |
| 4     | AI performs broader approved workflows within strict limits |

These levels are a framework for configuring autonomy, not blanket permission for every agent.

Authority must remain action-specific.

The V1 onboarding experience should default to conservative settings.

## **18.9 AI approval rules**

The following actions must remain subject to the appropriate human authority:

- Financial payments.
- Sensitive financial adjustments.
- Permission changes.
- User removal.
- Ownership changes.
- High-value purchases.
- Destructive data operations.
- External publication of business content.
- Other consequential actions defined by policy.

An AI agent cannot approve its own request or grant itself additional authority.

# **19. Initial Workspace Creation**

## **19.1 Purpose**

Once the business profile and core configuration are established, Doku creates an initial workspace environment.

The workspace should reflect the organisation's business activities and the user's role.

## **19.2 Workspace recommendations**

For a stationery and printing business, the initial workspace may include:

- Command Centre.
- POS Terminal.
- Inventory Centre.
- Printing Centre.
- Customer Centre.
- Finance Centre.
- Operations Centre.

The exact components depend on the activated capabilities.

## **19.3 Role-aware workspaces**

Different users should receive different starting workspaces.

Examples:

| Role              | Initial workspace        |
| ----------------- | ------------------------ |
| Business Owner    | Business Command Centre  |
| Branch Manager    | Branch Operations        |
| Cashier           | POS Terminal             |
| Stock Controller  | Inventory Operations     |
| Printing Operator | Printing Production      |
| Finance Officer   | Finance Centre           |
| Administrator     | Administration Workspace |

## **19.4 Workspace configuration**

The user may:

- Accept recommended workspace.
- Select another template.
- Create a custom workspace.
- Configure component arrangement.
- Choose available dashboards.
- Save the workspace profile.

## **19.5 Multi-monitor configuration**

Where multiple monitors are detected, Doku may recommend an arrangement.

Example:

```
MONITOR 1
┌─────────────────────────────────────┐
│ Command Centre                      │
│                                     │
│ Business overview and notifications│
└─────────────────────────────────────┘

MONITOR 2
┌─────────────────────────────────────┐
│ POS Terminal                        │
│                                     │
│ Sales and payment processing        │
└─────────────────────────────────────┘
```

Monitor recommendations must not prevent the user from changing layouts later.

# **20. Business Activation and Readiness Checks**

## **20.1 Purpose**

The final onboarding stage confirms whether the business environment is ready for operational use.

Doku must not equate completing the onboarding screens with being ready to perform every business activity.

Readiness must be evaluated against actual configuration and capability requirements.

## **20.2 Readiness dashboard**

The screen should display the configuration status of major areas.

```
BUSINESS READINESS

Business Identity             Complete
Business Profile              Complete
Organisation                  Complete
Business Modules              Complete
Products and Services         Requires attention
Workforce                     Complete
Financial Configuration       Requires attention
Hardware                      Complete
Data Migration                Skipped
Deployment                    Complete
Doku Intelligence             Complete
Workspace                     Complete

Overall status: READY WITH WARNINGS
```

The status is illustrative.

## **20.3 Readiness categories**

### **Required**

Configuration required for the organisation to activate or perform a particular operation.

### **Recommended**

Configuration that significantly improves usability or operational reliability.

### **Optional**

Configuration that can be completed later.

### **Blocked**

A condition that prevents activation or a specific capability from being used safely.

## **20.4 Capability-specific readiness**

A business may be ready to use POS while still having incomplete printing configuration.

Doku should therefore evaluate readiness at multiple levels:

- Organisation readiness.
- Business profile readiness.
- Module readiness.
- Workflow readiness.
- Device readiness.
- Financial readiness.
- Deployment readiness.

## **20.5 Activation checks**

The final validation process should check:

- Organisation identity exists.
- Initial owner is established.
- Organisation permissions are valid.
- Required modules are available.
- Core configuration is consistent.
- Required financial settings are valid for enabled financial workflows.
- Database is accessible.
- Backup configuration is present and validated where required.
- Required hardware is available for the workflows being activated.
- Workspace configuration is valid.
- Security configuration is acceptable.

## **20.6 Activation result**

Possible results:

| Result              | Meaning                                                        |
| ------------------- | -------------------------------------------------------------- |
| Ready               | Required checks passed                                         |
| Ready with warnings | Business can operate, but recommended setup remains            |
| Partially ready     | Some modules or workflows cannot yet operate                   |
| Blocked             | A critical configuration or security issue prevents activation |

## **20.7 Final activation**

Once required checks pass, the authorised user selects:

**Activate Business Environment**

Doku then:

1. Validates the configuration.
2. Confirms organisation authority.
3. Finalises the initial business configuration.
4. Activates eligible modules.
5. Creates the initial workspace.
6. Records the activation event.
7. Opens the Command Centre.

Activation must be transactional where possible. If activation fails, Doku should preserve the saved configuration and explain how to recover.

# **21. Onboarding State and Configuration Management**

## **21.1 Onboarding session**

An onboarding session should have its own persistent state.

Suggested states:

- Created.
- In progress.
- Paused.
- Validation required.
- Ready for activation.
- Activated.
- Abandoned.
- Cancelled.

Abandoned sessions should not automatically delete the organisation or its configuration.

## **21.2 Configuration versioning**

Business profile configuration should be versioned.

This allows Doku to:

- Track changes.
- Identify outdated configuration.
- Apply compatible profile updates.
- Preserve user modifications.
- Support recovery.
- Explain configuration changes.

## **21.3 Profile updates**

When a business profile template changes, Doku must not silently overwrite existing settings.

Instead:

1. Identify available profile updates.
2. Compare existing and proposed configurations.
3. Show additions and removals.
4. Identify conflicts.
5. Present recommended changes.
6. Obtain authorisation.
7. Apply approved changes.
8. Record the result.

## **21.4 Reconfiguration**

An organisation can reopen configuration after activation.

Examples:

- Add a new business activity.
- Activate another module.
- Add a branch.
- Change financial settings.
- Add employees.
- Change its workspace.
- Add a printer.
- Configure a new AI capability.

Changes must be validated against existing workflows and data.

# **22. Doku Intelligence Onboarding Assistant**

## **22.1 Purpose**

The onboarding assistant guides users through setup using conversational interaction.

It must supplement the normal interface, not replace it.

## **22.2 Assistant capabilities**

The assistant may:

- Explain configuration fields.
- Recommend business profiles.
- Explain modules.
- Suggest organisation structures.
- Help configure products and services.
- Explain financial settings.
- Identify incomplete setup.
- Interpret import errors.
- Recommend workspace templates.
- Explain readiness warnings.

## **22.3 Example interaction**

**User:** I operate a stationery shop and provide photocopying, printing and scanning.

**Doku:** Your business fits the Stationery & Printing profile. I recommend activating Point of Sale, Inventory, Printing Centre, Customer Centre and Finance Centre. I can also prepare a starting product and service catalogue for your review.

**User:** Yes, prepare it.

**Doku:** I have prepared a suggested catalogue. Please review the products, services and prices before importing them into your business records.

## **22.4 Conversational configuration safeguards**

The assistant may prepare configuration changes, but it must not silently:

- Change legal identity information.
- Alter financial records.
- Create unrestricted administrators.
- Grant itself permissions.
- Transfer business data externally.
- Activate paid integrations.
- Publish business information.
- Delete existing business records.

Actions with material consequences require appropriate authorisation.

## **22.5 AI recommendations**

Every significant recommendation should explain:

- What is being recommended.
- Why it is relevant.
- What will change.
- Whether it is optional.
- Any dependencies or costs.
- Whether approval is required.

# **23. Error Handling and Recovery**

## **23.1 General behaviour**

Errors should be understandable and actionable.

Avoid presenting users with raw technical exceptions.

## **23.2 Common scenarios**

| Scenario                     | Expected behaviour                       |
| ---------------------------- | ---------------------------------------- |
| Network unavailable          | Continue supported local setup           |
| Invalid business information | Highlight the affected field             |
| Import file unsupported      | Explain supported formats                |
| Device unavailable           | Offer troubleshooting or skip            |
| Module unavailable           | Explain dependency or release limitation |
| Permission denied            | Explain required authority               |
| Database failure             | Preserve recoverable progress            |
| AI provider unavailable      | Continue without AI where possible       |
| Activation failure           | Preserve setup and offer recovery        |
| Duplicate business identity  | Warn and request review                  |

## **23.3 Recovery requirements**

- Saved progress must survive normal application restarts.
- Failed configuration changes must not leave partially activated modules.
- Imported records must have traceable results.
- Destructive operations must have recovery safeguards.
- Error logs must avoid exposing sensitive data.

# **24. Accessibility and Localisation**

Onboarding must follow the established Doku accessibility and localisation specifications.

Requirements include:

- Clear labels.
- Keyboard navigation.
- Screen-reader-compatible controls where supported.
- High-contrast presentation.
- Scalable text.
- Understandable validation messages.
- Consistent date and number formats.
- Localised terminology.
- Configurable language.
- Avoidance of unexplained technical terms.

Doku should be designed for business owners who may have limited experience using business software.

# **25. Proposed V1 Screen Inventory**

| ID      | Screen                       | Priority              |
| ------- | ---------------------------- | --------------------- |
| ONB-001 | Welcome and First Launch     | P0                    |
| ONB-002 | Setup Ownership              | P0                    |
| ONB-003 | Business Profile Selection   | P0                    |
| ONB-004 | Business Activities          | P0                    |
| ONB-005 | Business Identity            | P0                    |
| ONB-006 | Business Contact and Address | P0                    |
| ONB-007 | Organisation Structure       | P0                    |
| ONB-008 | Initial Branch Setup         | P1                    |
| ONB-009 | Module Selection             | P0                    |
| ONB-010 | Product and Service Setup    | P0                    |
| ONB-011 | Opening Inventory            | P1                    |
| ONB-012 | Workforce Setup              | P0                    |
| ONB-013 | Role and Permission Setup    | P0                    |
| ONB-014 | Regional Settings            | P0                    |
| ONB-015 | Financial Configuration      | P0                    |
| ONB-016 | Payment Methods              | P1                    |
| ONB-017 | Hardware Discovery           | P1                    |
| ONB-018 | Printer Configuration        | P1                    |
| ONB-019 | Scanner Configuration        | P1                    |
| ONB-020 | Data Import                  | P1                    |
| ONB-021 | Deployment Configuration     | P0                    |
| ONB-022 | Doku Intelligence Setup      | P1                    |
| ONB-023 | Privacy and AI Permissions   | P0 when AI is enabled |
| ONB-024 | Initial Workspace Creation   | P0                    |
| ONB-025 | Business Readiness           | P0                    |
| ONB-026 | Business Activation          | P0                    |
| ONB-027 | Setup Summary                | P0                    |

Priority definitions:

- **P0:** Required for the V1 onboarding path.
- **P1:** Important but may be deferred or completed after activation.
- **P2:** Future enhancement.

# **26. V1 Implementation Scope**

## **26.1 Included in V1**

The initial V1 implementation should support:

- First-launch welcome.
- New business creation.
- Initial owner establishment.
- Stationery & Printing business profile.
- Business identity.
- Basic organisation configuration.
- Single-branch setup.
- Module activation for implemented capabilities.
- Basic product and service creation.
- Initial employee and role configuration.
- Basic regional settings.
- PNG Kina support.
- Basic financial configuration.
- Local deployment configuration.
- Local device discovery.
- Printer and scanner configuration where supported.
- Basic CSV import.
- Initial workspace creation.
- Basic Doku Intelligence configuration.
- Privacy and external AI permissions.
- Readiness checks.
- Business activation.
- Saving and resuming onboarding.

## **26.2 Deferred capabilities**

The following should be designed for but not required for the initial V1 release:

- Advanced multi-branch onboarding.
- Complex legal entity structures.
- Full enterprise organisation modelling.
- Advanced employee bulk provisioning.
- Comprehensive third-party accounting migration.
- Automated legal registration verification.
- Automated tax authority verification.
- Full cloud deployment provisioning.
- Complex hybrid infrastructure orchestration.
- Advanced AI agent autonomy setup.
- Automated website and e-commerce establishment.
- Advanced hardware fleet provisioning.
- Full industry-specific configuration catalogue.

## **26.3 V1 pilot configuration**

For the initial stationery and printing pilot, the recommended onboarding path is:

```
WELCOME
   │
   ▼
CREATE BUSINESS
   │
   ▼
STATIONERY & PRINTING PROFILE
   │
   ▼
BUSINESS IDENTITY
   │
   ▼
SINGLE LOCATION
   │
   ▼
ACTIVATE V1 MODULES
   │
   ▼
PRODUCTS AND SERVICES
   │
   ▼
OWNER AND EMPLOYEES
   │
   ▼
REGIONAL AND FINANCIAL SETTINGS
   │
   ▼
PRINTER AND SCANNER SETUP
   │
   ▼
LOCAL DATA AND BACKUP CONFIGURATION
   │
   ▼
DOKU INTELLIGENCE
   │
   ▼
INITIAL WORKSPACE
   │
   ▼
READINESS CHECK
   │
   ▼
ACTIVATE BUSINESS
   │
   ▼
COMMAND CENTRE
```

# **27. Technical Integration Requirements**

## **27.1 Architectural integration**

The onboarding interface must communicate through the established Doku V1 API architecture.

It must not directly manipulate business databases from the KivyMD interface.

Relevant services include:

- Identity Service.
- Organisation Service.
- Authority Service.
- Data Service.
- Configuration Service.
- API Gateway.
- Trust Service.
- Deployment Service.
- Synchronisation Service.
- Component Runtime.
- Workspace Manager.
- Doku Intelligence Platform.

## **27.2 Suggested application structure**

```
doku/
│
├── desktop/
│   └── onboarding/
│       ├── screens/
│       │   ├── welcome.py
│       │   ├── business_profile.py
│       │   ├── business_identity.py
│       │   ├── organisation.py
│       │   ├── modules.py
│       │   ├── products_services.py
│       │   ├── workforce.py
│       │   ├── financial_setup.py
│       │   ├── hardware.py
│       │   ├── data_import.py
│       │   ├── deployment.py
│       │   ├── intelligence.py
│       │   ├── workspace.py
│       │   └── readiness.py
│       │
│       ├── components/
│       │   ├── progress_navigation.py
│       │   ├── setup_card.py
│       │   ├── profile_card.py
│       │   ├── configuration_form.py
│       │   ├── validation_panel.py
│       │   └── recommendation_panel.py
│       │
│       ├── services/
│       │   ├── onboarding_service.py
│       │   ├── profile_service.py
│       │   ├── configuration_service.py
│       │   ├── readiness_service.py
│       │   └── activation_service.py
│       │
│       └── state/
│           └── onboarding_state.py
│
└── backend/
    └── apps/
        ├── onboarding/
        ├── business_profiles/
        ├── organisation/
        ├── configuration/
        └── readiness/
```

This is a proposed implementation organisation and must be reconciled with the existing Doku V1 project structure specification before coding.

## **27.3 Configuration-driven profiles**

Business profiles should be represented using versioned configuration definitions.

A simplified conceptual example:

```
BUSINESS_PROFILE = {    "code": "stationery_printing",    "name": "Stationery & Printing",    "version": 1,    "recommended_modules": [        "pos",        "inventory",        "printing",        "customers",        "procurement",        "finance",        "creative_studio",    ],    "optional_modules": [        "marketing",        "business_intelligence",        "fleet_logistics",    ],    "workflows": [        "retail_sales",        "printing_jobs",        "stock_replenishment",        "customer_orders",    ],}
```

This is illustrative configuration, not a final API or database contract.

The actual profile catalogue should be stored and versioned through the platform's configuration architecture.

## **27.4 API responsibilities**

The backend should provide operations for:

- Creating onboarding sessions.
- Retrieving onboarding progress.
- Updating configuration sections.
- Listing business profiles.
- Retrieving profile recommendations.
- Activating modules.
- Creating initial business records.
- Validating configuration.
- Checking readiness.
- Activating the business environment.
- Retrieving activation results.

All operations must enforce authentication, organisation scope and authority.

## **27.5 Transaction boundaries**

Business activation involves multiple platform services.

The system should use controlled workflows rather than assuming a single database transaction can cover every service.

If activation spans multiple services, the orchestration layer must support:

- Idempotent operations.
- Durable workflow state.
- Retry and recovery.
- Compensating actions where appropriate.
- Audit events.
- Clear partial-failure reporting.

# **28. Security and Privacy Requirements**

Onboarding handles foundational business information and therefore requires strong protection.

Mandatory requirements:

1. Only authenticated users can establish an organisation.
2. The first owner receives explicitly defined initial authority.
3. Organisation records must be isolated.
4. User invitations must be authenticated and validated.
5. Role assignments must be authorised.
6. Sensitive financial settings must be protected.
7. External AI data transfers must follow privacy policy.
8. Credentials must never be stored in plaintext.
9. Imports must be validated before processing.
10. Activation must be auditable.
11. Configuration changes must preserve historical accountability.
12. Business identity and ownership changes must require appropriate authority.
13. Backup and recovery must be considered during setup.
14. Doku Prime must not gain unrestricted access to private business data.

# **29. Acceptance Criteria**

The onboarding implementation is acceptable when the following conditions are met.

## **29.1 First launch**

- A new user can start a new business setup.
- An existing user can join an organisation through an authorised process.
- Setup progress can be saved and resumed.
- Users can exit without losing saved configuration.

## **29.2 Business profiles**

- The user can select an available business profile.
- The system presents relevant recommendations.
- A custom profile path is available where implemented.
- Business profiles do not create separate application editions.
- Users can configure additional business activities.

## **29.3 Business identity**

- Required identity information is validated.
- Optional information can be deferred.
- Business branding can be configured.
- Country-specific fields are configurable.
- Registration details are not falsely represented as verified.

## **29.4 Organisation**

- The user can establish a single-location organisation.
- The system supports future branch expansion.
- Branch and department structures can be configured by authorised users.
- Organisation changes are audited.

## **29.5 Modules**

- The user can review recommended modules.
- Dependencies and availability are checked.
- Activation results are reported accurately.
- Deactivation does not silently delete business records.

## **29.6 Products and services**

- The user can create initial products and services.
- Basic categories can be configured.
- Opening inventory is recorded separately from ordinary purchases.
- Supported imports can be previewed and validated.

## **29.7 Workforce**

- The initial owner is established.
- Employees can be added or deferred.
- Roles can be assigned.
- Permissions and approval authority remain distinct.
- AI agents cannot obtain unrestricted owner authority.

## **29.8 Finance and regional settings**

- Currency and regional preferences are configurable.
- PNG Kina is supported.
- Financial settings are validated.
- Tax settings do not assume unverified legal requirements.
- Opening balances follow controlled validation.

## **29.9 Hardware**

- Supported devices can be discovered.
- Printer and scanner configuration is available where supported.
- Test results are accurately reported.
- Users can continue without optional devices.

## **29.10 Deployment and intelligence**

- Deployment choices are explained accurately.
- Local-first configuration is supported.
- External AI processing is subject to permissions.
- Doku Prime does not receive unrestricted private business data.
- Conservative AI autonomy defaults are applied.

## **29.11 Activation**

- Readiness checks identify incomplete required configuration.
- Optional steps do not unnecessarily block activation.
- Critical security or configuration failures do block affected operations.
- Activation is auditable.
- Failed activation does not destroy saved onboarding progress.
- Successful activation opens the configured Command Centre.

# **30. Proposed UI Decision Register**

The following decisions are proposals for review. They are not automatically approved architectural decisions.

| ID         | Proposed decision                                                           | Reason                                       |
| ---------- | --------------------------------------------------------------------------- | -------------------------------------------- |
| ONB-UI-001 | Use one unified onboarding environment for all business profiles            | Preserves universal application architecture |
| ONB-UI-002 | Make business profiles configurable templates                               | Avoids rigid industry editions               |
| ONB-UI-003 | Support multiple business activities                                        | Reflects real business operations            |
| ONB-UI-004 | Make onboarding resumable                                                   | Supports lengthy setup                       |
| ONB-UI-005 | Use progressive disclosure                                                  | Prevents overwhelming new users              |
| ONB-UI-006 | Allow optional setup to be deferred                                         | Supports faster activation                   |
| ONB-UI-007 | Use profile-driven module recommendations                                   | Improves relevance                           |
| ONB-UI-008 | Keep identity and legal information separate                                | Supports different legal structures          |
| ONB-UI-009 | Use Organisation Manager for hierarchy configuration                        | Maintains service ownership                  |
| ONB-UI-010 | Use shared product and service records                                      | Prevents disconnected catalogues             |
| ONB-UI-011 | Provide role templates with customisation                                   | Simplifies workforce setup                   |
| ONB-UI-012 | Keep permission and approval authority separate                             | Strengthens governance                       |
| ONB-UI-013 | Use country-specific financial configuration                                | Supports localisation                        |
| ONB-UI-014 | Provide guided hardware setup                                               | Reduces technical difficulty                 |
| ONB-UI-015 | Provide controlled data migration                                           | Protects business records                    |
| ONB-UI-016 | Explain deployment options in business language                             | Improves accessibility                       |
| ONB-UI-017 | Apply privacy controls to all external AI processing                        | Protects business information                |
| ONB-UI-018 | Default AI autonomy to conservative levels                                  | Preserves human authority                    |
| ONB-UI-019 | Create role-aware initial workspaces                                        | Improves first-use experience                |
| ONB-UI-020 | Use capability-specific readiness checks                                    | Avoids misleading activation status          |
| ONB-UI-021 | Support post-activation reconfiguration                                     | Enables business growth                      |
| ONB-UI-022 | Version business profile templates                                          | Supports controlled updates                  |
| ONB-UI-023 | Record activation as an auditable event                                     | Preserves accountability                     |
| ONB-UI-024 | Keep onboarding separate from specialised business configuration interfaces | Maintains modular architecture               |

# **31. Final Design Position**

Onboarding & Business Profile Configuration is the bridge between Doku's universal platform architecture and the real organisation that will use it.

Its purpose is not simply to create a business account. It establishes the initial operational structure through which Doku understands:

- What the business does.
- How the business is organised.
- Which capabilities it needs.
- What products and services it provides.
- Who works in the organisation.
- Who has authority to make decisions.
- How the business manages money.
- Which devices support its operations.
- How its data is stored and protected.
- How Doku Intelligence may assist.
- How employees interact with the business environment.

The onboarding experience must be approachable for a small business owner while retaining the architecture needed for larger organisations.

The final outcome is a configured Doku environment that is ready to operate, can grow over time and remains governed by the organisation that owns it.

**End of document.**