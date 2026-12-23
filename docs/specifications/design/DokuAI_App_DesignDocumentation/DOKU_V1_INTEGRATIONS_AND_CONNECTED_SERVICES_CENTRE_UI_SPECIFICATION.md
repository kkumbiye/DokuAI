# **Doku V1 — Integrations & Connected Services Centre UI Specification**

This specification defines how businesses discover, connect, configure, monitor and manage external services within Doku. It builds on the existing External Integrations and Provider Management engineering specification, Doku Component Architecture, DPCA and DPIA.

**Filename:** `DOKU_V1_INTEGRATIONS_AND_CONNECTED_SERVICES_CENTRE_UI_SPECIFICATION.md`

````
# Doku V1 — Integrations & Connected Services Centre UI Specification

**Document ID:** DOKU-V1-UI-INT-001  
**Product:** Doku  
**Division:** Doku Platform / Doku Business Environment  
**Document Type:** Desktop UI Design Specification  
**Version:** 1.0  
**Status:** Design Specification  
**Platform:** Windows Desktop (KivyMD)  
**Backend:** Local Django + Django REST Framework  
**Architecture:** Doku Platform Core Architecture (DPCA), Doku Platform Integration Architecture (DPIA), Doku Component Architecture and DokuAI Intelligence Platform (DIP).

---

# 1. Document Purpose

## 1.1 Purpose

This document defines the user interface and interaction design for the Doku V1 Integrations & Connected Services Centre.

The Centre provides a unified environment for managing connections between Doku and external applications, platforms, providers, devices, infrastructure and business services.

It enables authorised users to:

- Discover available integrations.
- Connect external services.
- Configure provider accounts.
- Manage integration credentials securely.
- Monitor connection health.
- Configure data synchronisation.
- Manage API connections.
- Configure webhook integrations.
- Monitor integration activity.
- Investigate failures.
- Review data exchange history.
- Control integration permissions.
- Disconnect or replace providers.
- Manage integration updates and compatibility.

The Centre must make integrations understandable to business owners and administrators who may not have technical backgrounds, while still providing advanced configuration and diagnostics for IT administrators and developers.

## 1.2 Core Design Principle

Doku must operate as a connected business environment without becoming dependent on a single external provider.

Businesses should be able to connect services they already use, adopt new providers when needed and replace providers without rebuilding their entire business environment.

For example, a stationery and printing business may connect:

- Email services.
- SMS providers.
- Cloud storage.
- Online payment providers.
- Website hosting.
- Domain management.
- Accounting or external financial systems.
- Maps and delivery services.
- Printer and scanner services.
- AI model providers.
- External document conversion services.
- Business communication platforms.

Doku must provide a consistent interface for managing these connections.

## 1.3 What This Centre Is Not

The Centre is not:

- A replacement for the external provider's application.
- A general-purpose API development environment.
- A full software developer IDE.
- A marketplace for every type of third-party component.
- A replacement for Agent Studio.
- A replacement for System Guardian and Device Manager.
- A replacement for the Doku Platform Administration interface.

It is the management and monitoring environment for Doku's external connections.

---

# 2. Relationship with Other Doku Centres

The Integrations & Connected Services Centre is a cross-platform capability.

| Doku Centre | Integration Relationship |
|---|---|
| Application Settings & Administration | Global integration policies and application configuration |
| Security Centre | Credential protection, access monitoring and security incidents |
| System Guardian & Device Manager | Local hardware and peripheral connections |
| System Updates & Maintenance | Integration compatibility and update coordination |
| Backup & Recovery Centre | Backup and recovery of integration configuration where appropriate |
| Data Import, Export & Migration | Data exchange and migration |
| Finance Centre | Payment, accounting and financial service integrations |
| POS Terminal | Payment terminals and supported payment providers |
| Customer Centre | CRM, communication and customer data integrations |
| Marketing Centre | Websites, advertising and marketing services |
| Creative Studio | Fonts, assets, media and creative service integrations |
| Printing Centre | Printer, scanner and document processing integrations |
| Fleet & Logistics Centre | Maps, tracking, routing and delivery providers |
| Business Intelligence Centre | Approved analytics and reporting data sources |
| Doku Intelligence & AI Assistant | AI model and intelligence provider configuration |
| Agent Studio | Approved agent tools and external service capabilities |
| Developer Centre | API documentation, SDKs and integration development resources |
| Workspace Manager | Integration management components and workspace layouts |

The Integrations Centre manages the connection.

The relevant business Centre manages the business workflow that uses that connection.

For example, an external payment provider is configured here, but customer checkout and payment operations remain within POS and Finance.

---

# 3. Design Objectives

## 3.1 Primary Objectives

The Centre must:

1. Provide one location for managing external connections.
2. Make available integrations discoverable.
3. Support multiple providers for suitable service categories.
4. Allow authorised users to connect and configure providers.
5. Protect credentials and sensitive configuration.
6. Display connection health.
7. Display synchronisation status.
8. Provide integration activity history.
9. Detect and explain connection failures.
10. Support controlled reconnection.
11. Support provider replacement.
12. Provide API and webhook configuration.
13. Support integration permissions.
14. Provide integration testing.
15. Support local, cloud and hybrid service configurations.
16. Preserve business data ownership.
17. Prevent external providers from gaining unauthorised access to Doku data.
18. Provide clear separation between business configuration and technical administration.

## 3.2 Usability Objectives

A business owner should be able to understand:

- Which services are connected.
- What each connection does.
- Which business functions depend on it.
- Whether it is working.
- Whether action is required.
- What information is exchanged.
- Who authorised the connection.

An IT administrator should additionally be able to inspect:

- Authentication status.
- API configuration.
- Sync configuration.
- Webhook events.
- Error logs.
- Provider capabilities.
- Integration versions.
- Technical diagnostics.

---

# 4. Core Integration Model

## 4.1 Integration Definition

An integration represents an authorised connection between Doku and an external system or service.

An integration may involve:

- External provider.
- Provider account.
- Authentication configuration.
- Connection instance.
- Permissions.
- Data exchange configuration.
- Event subscriptions.
- Synchronisation jobs.
- Webhooks.
- Health monitoring.
- Activity history.

## 4.2 Provider and Connection Distinction

Doku must distinguish between a provider and an individual connection.

**Provider**

The external service or platform that Doku supports.

Examples:

- An email provider.
- A cloud storage provider.
- A payment service.
- A maps provider.
- An AI model provider.

**Connection**

The configured relationship between a particular Doku business and that provider.

A business may have multiple connections to the same provider.

For example:

- One connection for a business email account.
- Another connection for a separate marketing email account.

Each connection must have its own identity, permissions and operational state.

## 4.3 Integration Categories

Suggested categories:

| Category | Examples |
|---|---|
| Communication | Email, SMS, messaging |
| Payments | Payment gateways, supported terminals |
| Finance | External accounting and financial services |
| Cloud Storage | File and document storage |
| AI & Intelligence | AI model and inference providers |
| Maps & Location | Maps, geocoding, routing |
| Marketing | Advertising and marketing platforms |
| Websites & Domains | Hosting, domain registration, website services |
| Productivity | Calendars, document services |
| Business Systems | CRM, ERP and other business applications |
| Hardware & Devices | Printers, scanners and supported peripherals |
| Security | Approved CCTV/NVR and security service integrations |
| Data Services | Import, export and data exchange providers |
| Developer Services | APIs, webhooks and external developer platforms |

The categories should be extensible.

---

# 5. Global Centre Layout

## 5.1 Main Interface Regions

The Centre uses the established Doku desktop shell.

Its primary regions are:

1. Centre Navigation Panel.
2. Centre Header.
3. Integration Command Bar.
4. Main Workspace.
5. Integration Details Panel.
6. Doku Intelligence Panel.
7. Notification and Activity Integration.

## 5.2 Centre Navigation

Navigation items:

| Navigation Item | Purpose |
|---|---|
| Overview | Summary of all integration activity |
| Connected Services | Active configured connections |
| Discover Integrations | Available providers and services |
| Integration Categories | Browse by service type |
| API Connections | API-based connections |
| Webhooks | Incoming and outgoing webhook configuration |
| Synchronisation | Data sync jobs and schedules |
| Activity & Logs | Integration activity history |
| Connection Health | Provider and connection monitoring |
| Permissions | Integration access and authority |
| Developer Tools | Technical integration tools where authorised |
| Settings | Centre configuration |

Navigation visibility must respect user permissions and deployment configuration.

## 5.3 Centre Header

Display:

- Centre name.
- Active organisation.
- Active branch where relevant.
- Number of connected services.
- Number of connections requiring attention.
- Synchronisation state.
- Search.
- View selector.
- Refresh.

## 5.4 Integration Command Bar

Actions:

- Connect Service.
- Discover Provider.
- Add API Connection.
- Configure Webhook.
- Run Connection Test.
- View Activity.
- Refresh Status.

Actions must be permission-controlled.

---

# 6. Integrations Overview Dashboard

## 6.1 Purpose

The Overview dashboard gives users a consolidated view of their connected services.

## 6.2 Dashboard Zones

### Zone A — Connection Summary

Display:

- Total connected services.
- Active connections.
- Connections requiring attention.
- Disconnected services.
- Failed connections.
- Pending setup.

Selecting a metric opens the relevant filtered view.

### Zone B — Connection Health

Display a summary of:

- Healthy.
- Degraded.
- Disconnected.
- Authentication Expired.
- Configuration Required.
- Error State.

Health indicators must distinguish between connection status and provider availability.

### Zone C — Recent Integration Activity

Display:

- Successful synchronisation.
- Failed synchronisation.
- New connection.
- Disconnection.
- Credential renewal.
- Webhook delivery.
- Provider configuration change.

### Zone D — Synchronisation Overview

Display:

- Active sync jobs.
- Completed sync jobs.
- Failed jobs.
- Pending jobs.
- Last successful synchronisation.
- Next scheduled synchronisation.

### Zone E — Attention Required

Display:

- Expired credentials.
- Provider service interruptions.
- Failed API requests.
- Webhook delivery failures.
- Synchronisation conflicts.
- Permission changes required.
- Provider compatibility issues.

### Zone F — Connected Service Categories

Provide a visual overview of connected service categories.

### Zone G — Doku Intelligence Briefing

Doku may identify:

- Repeated connection failures.
- Unusual API activity.
- Increasing provider response times.
- Expiring credentials.
- Synchronisation delays.
- Integration usage patterns.
- Potentially redundant connections.

Recommendations must include supporting evidence.

## 6.3 Dashboard Views

- Overview.
- Connections.
- Synchronisation.
- Activity.
- Health.
- Security.

---

# 7. Discover Integrations

## 7.1 Purpose

The discovery workspace allows users to find external providers supported by Doku.

## 7.2 Discovery Layout

Display:

- Search field.
- Category navigation.
- Provider cards.
- Featured integrations.
- Recently added integrations.
- Recommended integrations.
- Compatible providers.
- Installed or connected state.

## 7.3 Provider Card

Each provider card should display:

- Provider name.
- Provider logo or icon.
- Category.
- Short description.
- Supported capabilities.
- Compatibility status.
- Connection availability.
- Documentation link.
- Connection action.

The interface must distinguish:

- Supported and available.
- Supported but requires configuration.
- Supported through an optional component.
- Not currently supported.
- Unsupported provider version.

Doku must not imply that an integration is available merely because a provider exists.

## 7.4 Search

Search should support:

- Provider name.
- Service category.
- Capability.
- Business function.
- Integration type.

Examples:

- "Email service."
- "Cloud file storage."
- "Payment gateway."
- "AI model provider."
- "Website hosting."
- "Maps and delivery."
- "SMS provider."

## 7.5 Category Browsing

Users may browse by:

- Communication.
- Payments.
- Finance.
- Cloud Storage.
- AI & Intelligence.
- Marketing.
- Websites and Domains.
- Maps and Location.
- Productivity.
- Hardware.
- Security.
- Developer Services.

## 7.6 Provider Details

Selecting a provider opens its detail page.

Display:

- Provider description.
- Official provider website.
- Supported features.
- Authentication methods.
- Required permissions.
- Data accessed.
- Data transmitted.
- Data received.
- Supported regions where verified.
- Integration version.
- Compatibility.
- Known limitations.
- Pricing information where available and current.
- Setup requirements.
- Privacy considerations.
- Documentation.

Provider claims and capabilities must come from verified provider documentation or maintained integration metadata.

Doku must not invent provider capabilities.

---

# 8. Connection Setup Wizard

## 8.1 Purpose

The Connection Setup Wizard guides users through connecting an external service.

The wizard must accommodate both simple OAuth-based connections and more technical API configurations.

## 8.2 Setup Stages

```text
Select Provider
      |
      v
Review Capabilities
      |
      v
Review Permissions
      |
      v
Authenticate
      |
      v
Configure Connection
      |
      v
Test Connection
      |
      v
Confirm
      |
      v
Connection Active
````

## **8.3 Step 1 — Provider Selection**

Display:

- Provider identity.
- Service category.
- Integration description.
- Compatibility.
- Connection requirements.

## **8.4 Step 2 — Capability Review**

Explain what the integration will enable.

Example:

An email integration may enable:

- Sending approved business emails.
- Receiving service notifications where supported.
- Accessing permitted email metadata.
- Managing delivery status where supported.

The interface must clearly distinguish capabilities that are supported from capabilities that are not.

## **8.5 Step 3 — Permission Review**

Display the exact permission scopes requested by the integration.

For each permission, explain:

- What information is accessed.
- Why access is required.
- Which Doku Centre uses it.
- Whether it is read-only or write-enabled.
- Whether it can be revoked independently.

Permissions must follow least-privilege principles.

## **8.6 Step 4 — Authentication**

Supported methods may include:

- OAuth 2.0.
- API keys.
- Access tokens.
- Client credentials.
- Provider-specific authentication.
- Local network authentication where supported.

The authentication interface must adapt to the provider's supported method.

Doku must not request passwords or credentials through insecure or unnecessary fields.

## **8.7 Step 5 — Connection Configuration**

Possible settings:

- Connection name.
- Business account.
- Branch association.
- Default service.
- Data access scope.
- Synchronisation preferences.
- Notification preferences.
- Connection owner.

## **8.8 Step 6 — Connection Test**

The system should perform an appropriate provider test.

Possible checks:

- Authentication validity.
- API reachability.
- Permission validity.
- Account identity.
- Provider compatibility.
- Required endpoint availability.

The test must not perform unexpected business transactions.

For example, testing a payment integration must not charge a real customer.

## **8.9 Step 7 — Confirmation**

Display a final review of:

- Provider.
- Account.
- Permissions.
- Data exchange.
- Connection settings.
- Test result.

The user confirms activation.

## **8.10 Step 8 — Active Connection**

After successful confirmation:

- Create the connection record.
- Store secrets in the approved secure credential system.
- Register the integration with the runtime.
- Record the responsible user.
- Initialise permitted background jobs.
- Display the connection in Connected Services.

The UI must not report success until the backend confirms activation.

# **9. Connected Services Workspace**

## **9.1 Purpose**

The Connected Services workspace manages all configured provider connections.

## **9.2 Connection Register**

Recommended columns:

| Column         | Description                     |
| -------------- | ------------------------------- |
| Connection     | Human-readable connection name  |
| Provider       | External service                |
| Category       | Service category                |
| Account        | Connected provider account      |
| Business Scope | Organisation or branch          |
| Status         | Connection state                |
| Health         | Current health assessment       |
| Last Activity  | Most recent operation           |
| Last Sync      | Last successful synchronisation |
| Owner          | Responsible user                |
| Updated        | Last configuration update       |

## **9.3 Register Controls**

Provide:

- Search.
- Filtering.
- Sorting.
- Saved views.
- Category filters.
- Status filters.
- Branch filters.
- Provider filters.
- Bulk selection where safe.

Bulk operations must not bypass individual connection permissions.

## **9.4 Connection Statuses**

Suggested states:

- Not Connected.
- Setup Required.
- Pending Authentication.
- Testing.
- Active.
- Degraded.
- Authentication Expired.
- Disconnected.
- Suspended.
- Error.
- Retired.

## **9.5 Connection Actions**

Depending on permissions:

- Open Details.
- Configure.
- Test.
- Reconnect.
- Refresh Credentials.
- Pause.
- Resume.
- Disconnect.
- View Activity.
- View Logs.
- Review Permissions.

# **10. Connection Details Workspace**

## **10.1 Purpose**

Each connection must have a detailed management workspace.

## **10.2 Header**

Display:

- Connection name.
- Provider.
- Connection status.
- Health.
- Account identity.
- Connection owner.
- Last successful operation.

## **10.3 Tabs**

| Tab             | Content                              |
| --------------- | ------------------------------------ |
| Overview        | Connection summary                   |
| Capabilities    | Available functions                  |
| Configuration   | Connection settings                  |
| Permissions     | Granted scopes                       |
| Synchronisation | Sync configuration and history       |
| API             | API configuration where applicable   |
| Webhooks        | Webhook subscriptions                |
| Activity        | Integration activity                 |
| Diagnostics     | Health and technical details         |
| Security        | Credential and access information    |
| Dependencies    | Doku components using the connection |

## **10.4 Overview**

Display:

- Provider identity.
- Account.
- Connection date.
- Connection owner.
- Business scope.
- Current status.
- Last test.
- Last successful activity.
- Known issues.
- Dependent Doku Centres.

## **10.5 Capabilities**

Show the provider capabilities available through the current connection.

Example:

```
Email Connection

Available:
- Send approved business email
- Send customer notifications
- Retrieve permitted delivery status

Unavailable:
- Access unrelated personal mailboxes
- Delete provider account messages
- Modify unrelated account settings
```

The displayed capabilities must reflect the actual provider permissions.

## **10.6 Configuration**

Allow authorised users to modify supported configuration.

Configuration changes must be validated and audited.

## **10.7 Dependencies**

Display which Doku functions depend on the connection.

Example:

```
Connected Service: Business Email

Used by:
- Customer Centre
- Marketing Centre
- Order Management
- Notification Centre
- Help and Support Centre
```

Before disconnecting a connection, Doku should identify affected workflows.

# **11. API Connections Workspace**

## **11.1 Purpose**

The API Connections workspace provides authorised administrators with a controlled interface for managing external API connections.

## **11.2 API Connection Register**

Display:

- Connection name.
- Provider.
- Base endpoint.
- Authentication type.
- API version.
- Status.
- Last request.
- Last error.
- Responsible administrator.

## **11.3 API Configuration**

Fields may include:

- Connection name.
- Provider.
- Base URL.
- API version.
- Authentication method.
- Request timeout.
- Retry policy.
- Allowed operations.
- Rate-limit configuration.
- Environment.

The system must validate endpoints and provider compatibility.

## **11.4 Authentication Configuration**

Possible authentication types:

- OAuth 2.0.
- API key.
- Bearer token.
- Client credentials.
- Mutual TLS where supported.
- Provider-specific authentication.

Secret values must never be displayed in full after storage.

## **11.5 API Testing**

The interface may provide controlled test operations.

Tests must:

- Use approved endpoints.
- Respect configured permissions.
- Avoid destructive actions.
- Avoid real financial transactions.
- Record test activity.
- Mask sensitive values.

## **11.6 API Request History**

Display:

- Request identifier.
- Timestamp.
- Operation.
- Endpoint category.
- Response status.
- Duration.
- Retry count.
- Result.

Sensitive request and response content must be excluded or redacted by default.

## **11.7 Advanced API Controls**

Advanced users may configure:

- Request timeouts.
- Rate limits.
- Retry policies.
- Circuit-breaker behaviour.
- Allowed HTTP methods.
- IP restrictions where supported.
- TLS configuration.
- Request signing.

These controls must be validated by backend services.

The Centre must not expose unrestricted network access to arbitrary external endpoints.

# **12. Webhooks Workspace**

## **12.1 Purpose**

Webhooks allow external systems to notify Doku about relevant events and allow Doku to send approved event notifications to external systems.

## **12.2 Webhook Categories**

**Incoming Webhooks**

External systems send events to Doku.

Examples:

- Payment confirmation.
- Website order received.
- External service status update.
- Delivery status update.

**Outgoing Webhooks**

Doku sends approved events to an external endpoint.

Examples:

- Order completed.
- Invoice issued.
- Customer record updated.
- Fulfilment completed.

## **12.3 Webhook Register**

Columns:

- Webhook name.
- Direction.
- Provider.
- Event category.
- Status.
- Last delivery.
- Success rate.
- Responsible owner.

## **12.4 Webhook Creation**

Fields:

- Name.
- Direction.
- Provider or destination.
- Event subscriptions.
- Authentication method.
- Secret reference.
- Payload version.
- Retry policy.
- Enabled state.

## **12.5 Incoming Webhook Security**

Incoming webhook configuration must support appropriate security mechanisms.

Examples:

- Signed payload verification.
- Shared secret verification.
- Timestamp validation.
- Replay protection.
- Rate limiting.
- Source restrictions where supported.

Unauthenticated or invalid events must be rejected.

## **12.6 Outgoing Webhook Security**

Outgoing webhook delivery must support:

- Authenticated destinations.
- TLS.
- Signed payloads where supported.
- Delivery tracking.
- Retry controls.
- Failure handling.
- Secret protection.

## **12.7 Webhook Event Mapping**

The interface should display:

- External event.
- Internal Doku event.
- Mapping rules.
- Validation status.
- Transformation version.

Untrusted external payloads must never be treated as executable instructions.

## **12.8 Delivery History**

Display:

- Event ID.
- Destination.
- Delivery timestamp.
- Response status.
- Retry count.
- Failure reason.
- Payload reference.

Payloads should be masked or redacted where they contain sensitive information.

## **12.9 Replay**

Authorised administrators may request replay of eligible failed events.

Replay must:

- Preserve the original event identity.
- Use idempotent processing.
- Record the replay actor.
- Avoid duplicate business transactions.

# **13. Synchronisation Centre**

## **13.1 Purpose**

The Synchronisation workspace manages data exchange between Doku and external systems.

It must distinguish between:

- Local Doku synchronisation.
- Cross-device synchronisation.
- Cross-branch synchronisation.
- Cloud synchronisation.
- External provider synchronisation.

These are related but not identical operations.

## **13.2 Synchronisation Dashboard**

Display:

- Active jobs.
- Pending jobs.
- Successful jobs.
- Failed jobs.
- Conflicts.
- Last successful sync.
- Next scheduled sync.

## **13.3 Synchronisation Jobs**

Each job must identify:

- Job ID.
- Connection.
- Data category.
- Direction.
- Trigger.
- Start time.
- Completion time.
- Records processed.
- Records rejected.
- Errors.
- Result.

## **13.4 Synchronisation Directions**

Supported patterns may include:

- Doku to External Provider.
- External Provider to Doku.
- Bidirectional.
- Manual import.
- Manual export.

Bidirectional synchronisation must define conflict resolution and ownership rules.

## **13.5 Synchronisation Configuration**

Possible settings:

- Data category.
- Direction.
- Schedule.
- Trigger.
- Scope.
- Batch size.
- Conflict policy.
- Retry policy.
- Approval requirement.

## **13.6 Scheduling**

Support:

- Manual.
- Event-triggered.
- Periodic.
- Scheduled windows.
- Provider-triggered.

Schedules must respect the deployment's local time zone.

## **13.7 Conflict Resolution**

When two systems contain conflicting changes, Doku must not silently overwrite records.

The interface should display:

- Doku value.
- External value.
- Last updated time.
- Source system.
- Conflict reason.
- Recommended resolution.

Where the authoritative owner of a field is defined, that ownership rule should determine the default resolution.

## **13.8 Sync Failure**

Display:

- Failed job.
- Affected records.
- Failure reason.
- Retry availability.
- Required user action.
- Related connection.
- Diagnostic reference.

## **13.9 Synchronisation History**

Maintain searchable history of sync operations.

Sensitive data must not be copied unnecessarily into operational logs.

# **14. Connection Health and Monitoring**

## **14.1 Purpose**

The Health workspace provides visibility into the reliability of connected services.

## **14.2 Health States**

Suggested states:

| State                  | Meaning                                      |
| ---------------------- | -------------------------------------------- |
| Healthy                | Connection is operating normally             |
| Degraded               | Connection works but has reduced reliability |
| Unreachable            | Provider or endpoint cannot be reached       |
| Authentication Failure | Authentication is invalid or expired         |
| Permission Failure     | Required permission is unavailable           |
| Configuration Error    | Connection configuration is invalid          |
| Rate Limited           | Provider has restricted requests             |
| Maintenance            | Provider reports maintenance                 |
| Unknown                | Health cannot currently be determined        |

## **14.3 Health Indicators**

The Centre may monitor:

- API availability.
- Authentication validity.
- Response time.
- Request success rate.
- Rate-limit status.
- Synchronisation success.
- Webhook delivery.
- Provider maintenance notices.
- Credential expiry.

## **14.4 Health Detail**

Each connection should show:

- Current health.
- Last successful check.
- Last failure.
- Recent response times.
- Recent failure count.
- Current incidents.
- Dependent Doku components.

## **14.5 Monitoring Frequency**

Monitoring frequency must be configurable and respectful of provider limits.

Doku must not create unnecessary monitoring traffic.

## **14.6 Provider Outages**

Where provider status information is available, Doku may display it.

Provider-reported incidents must be distinguished from Doku's own observed failures.

# **15. Integration Activity and Logs**

## **15.1 Purpose**

The Activity workspace provides a unified view of integration-related operations.

## **15.2 Activity Categories**

- Connection creation.
- Authentication.
- Credential renewal.
- Configuration changes.
- API requests.
- Webhook events.
- Synchronisation.
- Connection tests.
- Disconnection.
- Permission changes.
- Security alerts.
- Provider failures.

## **15.3 Activity Register**

Columns:

- Timestamp.
- Connection.
- Activity type.
- Actor.
- Result.
- Severity.
- Reference ID.

## **15.4 Activity Details**

Display:

- Activity identifier.
- Connection.
- Event type.
- Initiating actor.
- Timestamp.
- Operation result.
- Related workflow.
- Diagnostic reference.
- Relevant error information.

## **15.5 Log Redaction**

Logs must not expose:

- API keys.
- Access tokens.
- Refresh tokens.
- Passwords.
- Private keys.
- Authentication headers.
- Unnecessary customer information.
- Full sensitive request payloads.

## **15.6 Audit Integration**

Security-relevant events must be recorded through the Doku Trust and audit architecture.

Operational logs and authoritative audit records must remain distinct.

# **16. Credential and Secret Management**

## **16.1 Purpose**

This section provides visibility into credential health without exposing the credentials themselves.

## **16.2 Credential Types**

Examples:

- API keys.
- OAuth access tokens.
- OAuth refresh tokens.
- Client secrets.
- Certificates.
- Private keys.
- Webhook signing secrets.
- Provider-specific credentials.

## **16.3 Credential Overview**

Display:

- Credential reference.
- Associated connection.
- Credential type.
- Creation date.
- Expiry date where known.
- Last rotation.
- Status.
- Responsible administrator.

Never display complete stored secrets.

## **16.4 Credential Actions**

Depending on provider support and permissions:

- Reauthorise.
- Rotate.
- Revoke.
- Replace.
- Test.
- Review usage.
- Review access history.

## **16.5 Secure Storage**

The UI must use approved credential-management services.

Secrets must not be stored:

- In plain text configuration files.
- In ordinary application logs.
- In UI preferences.
- In unencrypted database fields.
- In source code.
- In exported diagnostic bundles.

The actual storage mechanism must follow the Doku Security Implementation Specification and deployment environment.

## **16.6 Credential Expiry**

The Centre may notify authorised administrators when credentials are approaching expiry.

Credential expiry must be distinguishable from provider service failure.

## **16.7 Credential Revocation**

Revocation must require appropriate authority and confirmation.

Before revocation, Doku should identify dependent connections and workflows.

# **17. Integration Permissions and Governance**

## **17.1 Purpose**

The Permissions workspace controls what a connection is allowed to do.

## **17.2 Permission Dimensions**

Permissions should distinguish:

- Read external data.
- Write external data.
- Send messages.
- Receive events.
- Upload files.
- Download files.
- Create records.
- Update records.
- Delete records.
- Access specific data categories.
- Access specific branches.
- Access specific business functions.

Not all providers support every permission type.

## **17.3 Permission Overview**

Display:

- Permission.
- Provider scope.
- Data category.
- Purpose.
- Granted date.
- Granted by.
- Last used.
- Dependent Doku components.

## **17.4 Permission Changes**

Authorised users may:

- Grant permitted scopes.
- Revoke scopes.
- Review unused permissions.
- Request additional access.
- Review permission history.

## **17.5 Least Privilege**

Doku must request only the permissions required for the selected capabilities.

A connection must not receive broad access merely because the provider supports it.

## **17.6 Business and Branch Scope**

Where supported, connections should be restricted to the relevant:

- Organisation.
- Legal entity.
- Branch.
- Department.
- Data category.

## **17.7 Third-Party Access**

A provider connection must not automatically grant the provider unrestricted access to Doku.

Doku controls what data is transmitted and what operations are permitted.

# **18. Integration Replacement and Disconnection**

## **18.1 Purpose**

Businesses must be able to replace or disconnect providers without losing ownership of their Doku data.

## **18.2 Disconnect Workflow**

Before disconnecting, display:

- Connection identity.
- Current status.
- Dependent Doku functions.
- Active sync jobs.
- Pending operations.
- Outstanding webhook deliveries.
- Data that may remain at the external provider.

## **18.3 Disconnection Actions**

Possible actions:

- Pause Connection.
- Disable Synchronisation.
- Revoke Credentials.
- Disconnect Provider.
- Retire Connection.

The system must explain the consequences of each action.

## **18.4 Replacement Workflow**

A provider replacement may follow:

```
Review Existing Connection
          |
          v
Select Replacement Provider
          |
          v
Configure New Connection
          |
          v
Test Compatibility
          |
          v
Review Data and Permissions
          |
          v
Approve Replacement
          |
          v
Switch Dependent Workflows
          |
          v
Verify Operation
          |
          v
Retire Old Connection
```

## **18.5 Data Ownership**

Disconnecting a provider must not delete Doku-owned business records.

Where external data has been imported into Doku, it remains governed by Doku data ownership, retention and deletion policies.

Where data exists only at the provider, the user must be informed that disconnecting does not necessarily preserve or export it.

## **18.6 Graceful Disconnection**

Where possible, Doku should:

- Stop new requests.
- Complete or safely suspend active jobs.
- Preserve relevant history.
- Revoke credentials.
- Disable event subscriptions.
- Record the disconnection.

# **19. AI and Intelligence Provider Integrations**

## **19.1 Purpose**

This workspace manages external AI model providers used by Doku Intelligence.

It must integrate with the established DokuAI Intelligence Platform architecture.

## **19.2 Provider Configuration**

Display:

- Provider.
- Model family.
- Supported capabilities.
- API availability.
- Authentication.
- Usage configuration.
- Cost information where available.
- Data handling requirements.
- Current status.

## **19.3 AI Capability Categories**

Examples:

- Language.
- Vision.
- Document understanding.
- Speech recognition.
- Voice generation.
- Image generation.
- Creative assistance.
- Coding assistance.
- Business analysis.

These are capability categories, not a requirement for separate external providers.

## **19.4 Model Configuration**

Authorised administrators may configure:

- Provider.
- Model identifier.
- API endpoint.
- Authentication reference.
- Context limits where known.
- Supported capabilities.
- Timeout.
- Usage limits.
- Fallback configuration.

The Model Registry and Model Router remain authoritative for model selection.

## **19.5 Data Handling Review**

Before activating an external AI provider, display:

- Data categories that may be transmitted.
- Intended purpose.
- Provider retention terms where verified.
- Provider training-use terms where verified.
- Regional processing information where verified.
- Applicable consent requirements.
- Privacy restrictions.

Unknown provider policies must be labelled as unknown rather than assumed safe.

## **19.6 AI Provider Usage**

Display:

- Requests.
- Token or usage metrics where available.
- Estimated cost where supported.
- Errors.
- Latency.
- Model availability.

Usage estimates must be distinguished from confirmed provider billing.

## **19.7 Privacy Gateway**

All external AI requests must follow the Doku Privacy Gateway.

The Integrations Centre must not provide a bypass around privacy controls.

## **19.8 Prime Separation**

Doku Prime must not gain unrestricted access to private business data merely because an AI provider is connected.

All data exchange must follow the established isolation and authorisation architecture.

# **20. Payment and Financial Service Integrations**

## **20.1 Purpose**

This section manages connections to supported payment and financial service providers.

## **20.2 Provider Configuration**

Display:

- Provider.
- Account.
- Supported payment methods.
- Currency support where verified.
- Transaction capabilities.
- Settlement information where available.
- Authentication state.
- Connection health.

## **20.3 Payment Integration Controls**

Where supported:

- Enable or disable payment methods.
- Configure test mode.
- Configure production mode.
- Review provider permissions.
- Test connection.
- Review transaction status.
- Review webhook configuration.

## **20.4 Test and Production Separation**

Test and production credentials must be clearly distinguished.

The UI must warn before activating production operations.

Test operations must not be presented as real customer payments.

## **20.5 Financial Safety**

The Integrations Centre must not independently create accounting entries or declare a payment successful.

The authoritative payment service must confirm the transaction.

Financial records must be managed by POS and Finance services.

## **20.6 Regional Compatibility**

Provider availability, supported currencies and payment methods must be verified for the business's operating region.

Doku must not assume a provider supports Papua New Guinea merely because it supports other countries.

# **21. Communication Integrations**

## **21.1 Purpose**

The Centre manages connections to external communication services.

## **21.2 Supported Categories**

Potential integrations include:

- Email.
- SMS.
- Business messaging.
- Voice services.
- Meeting platforms.
- Notification gateways.

## **21.3 Configuration**

Display:

- Provider.
- Account.
- Sending identity.
- Supported channels.
- Permissions.
- Usage limits where available.
- Connection status.

## **21.4 Communication Safety**

The interface must distinguish between:

- Internal Doku notifications.
- Customer communications.
- Marketing communications.
- Employee communications.
- Security alerts.

External communications must respect the permissions and consent requirements of the relevant Doku Centre.

## **21.5 Delivery Status**

Where supported, display:

- Queued.
- Sent.
- Delivered.
- Failed.
- Rejected.
- Unknown.

Doku must not claim delivery where the provider only confirms submission.

# **22. Cloud Storage and Document Integrations**

## **22.1 Purpose**

The Centre manages connections to external file and document storage services.

## **22.2 Configuration**

Display:

- Provider.
- Connected account.
- Storage location.
- Access scope.
- Upload and download capabilities.
- Sync status.
- Storage limits where available.

## **22.3 File Access**

The integration must define:

- Which folders or storage locations are accessible.
- Whether Doku may read files.
- Whether Doku may upload files.
- Whether Doku may modify files.
- Whether Doku may delete files.

Deletion permission must not be requested by default.

## **22.4 File Security**

External files must be treated as untrusted input.

Doku must apply relevant file inspection and access controls.

External file synchronisation must not bypass System Guardian and Device Manager security policies.

## **22.5 Conflict Handling**

When a file changes in both locations, the system must follow configured conflict rules.

Silent overwriting must be avoided.

# **23. Website, Domain and Hosting Integrations**

## **23.1 Purpose**

This section supports connections required by Doku Marketing Centre and Presence Studio.

## **23.2 Integration Categories**

- Domain registration.
- DNS management.
- Website hosting.
- Content delivery.
- Website analytics.
- Search performance.
- External content platforms.

## **23.3 Connection Details**

Display:

- Provider.
- Domain or website.
- Connected account.
- Domain status.
- Hosting status.
- DNS management capability.
- Renewal information where available.
- Connection health.

## **23.4 Domain Ownership**

The business must retain ownership and portability of its domain and website content.

Doku must not create unnecessary provider lock-in.

## **23.5 Website Integration**

The interface may provide:

- Connection testing.
- Domain verification.
- Hosting status.
- Publishing status.
- DNS diagnostics.
- Analytics connection status.

Website creation and content management remain within Marketing Centre and Presence Studio.

# **24. Maps, Location and Logistics Integrations**

## **24.1 Purpose**

The Centre manages supported map and location service providers.

## **24.2 Provider Capabilities**

Potential capabilities:

- Geocoding.
- Reverse geocoding.
- Map display.
- Route calculation.
- Distance estimation.
- Place search.
- Location data.

## **24.3 Configuration**

Display:

- Provider.
- API access.
- Enabled capabilities.
- Usage limits.
- Billing information where available.
- Connection health.

## **24.4 Provider Substitution**

The architecture should allow compatible providers to be replaced.

The Fleet & Logistics Centre must consume Doku's provider-independent location interfaces wherever practical.

## **24.5 Location Privacy**

Location data must be accessed only for authorised business purposes.

Employee tracking must remain transparent and governed by the Doku Security and Privacy policies.

# **25. Hardware and Local Service Integrations**

## **25.1 Purpose**

This section provides visibility into integrations with local devices and services.

Examples:

- Printers.
- Scanners.
- Document cameras.
- Barcode scanners.
- Payment terminals.
- Local network services.
- Supported CCTV/NVR gateways.

## **25.2 Responsibility Boundary**

System Guardian and Device Manager remains responsible for device discovery, local device administration and peripheral health.

The Integrations Centre may display relevant connection dependencies and provider status.

## **25.3 Device Connection Details**

Display where applicable:

- Device or service identity.
- Local connection method.
- Associated Centre.
- Status.
- Permissions.
- Last communication.
- Error state.

## **25.4 Local Network Security**

Local service integrations must not automatically expose devices to the public internet.

Network access must follow Doku security controls.

# **26. Integration Compatibility and Version Management**

## **26.1 Purpose**

The Centre must help administrators understand whether a provider integration is compatible with the installed Doku environment.

## **26.2 Compatibility Information**

Display:

- Integration version.
- Doku version requirement.
- Provider API version.
- Supported capabilities.
- Dependency requirements.
- Known compatibility issues.

## **26.3 Version States**

Suggested states:

- Current.
- Update Available.
- Deprecated.
- Incompatible.
- Unsupported.
- Security Warning.

## **26.4 Update Behaviour**

Integration updates must follow Doku System Updates and Maintenance Centre policies.

The UI must display:

- Changes.
- New permissions.
- Removed capabilities.
- Compatibility impact.
- Migration requirements.

Updates that introduce new permissions must require appropriate review.

## **26.5 Provider API Deprecation**

Where a provider announces API deprecation, Doku should identify affected connections and provide a migration recommendation.

Doku must not silently switch to an incompatible API.

# **27. Integration Security Centre Integration**

## **27.1 Purpose**

The Integrations Centre provides operational visibility while Security Centre provides broader security monitoring and administration.

## **27.2 Security Events**

Relevant events include:

- Unusual authentication activity.
- Credential compromise indicators.
- Repeated failed requests.
- Unexpected permission changes.
- Suspicious webhook activity.
- Unrecognised connection attempts.
- Provider account changes.
- Unexpected data transfer patterns.

## **27.3 Security Actions**

Where authorised:

- Suspend connection.
- Revoke credential.
- Disable webhook.
- Restrict permission.
- Require reauthentication.
- Open Security Centre incident.

## **27.4 Security Boundaries**

The Integrations Centre must not independently override Security Centre restrictions.

Security controls remain authoritative.

# **28. Developer Tools**

## **28.1 Purpose**

The Developer Tools section provides technical information for authorised developers and integration administrators.

It is not intended to replace a full Developer Centre or IDE.

## **28.2 Features**

Potential features:

- API documentation.
- Integration manifest viewer.
- Connection test tools.
- Event schema viewer.
- Webhook testing.
- API request inspection.
- Integration diagnostics.
- Provider capability viewer.

## **28.3 API Documentation**

Display:

- Endpoint.
- Method.
- Authentication requirements.
- Request schema.
- Response schema.
- Error codes.
- Rate limits where known.
- Version information.

## **28.4 Integration Manifest**

Where an integration is distributed as a Doku component, the interface may display:

- Component identity.
- Version.
- Publisher.
- Required permissions.
- Supported provider.
- Dependencies.
- Package signature status.

## **28.5 Development and Production Environments**

Where supported, separate:

- Development.
- Testing.
- Staging.
- Production.

Production credentials and data must not be accidentally used in development tests.

# **29. Multi-Organisation and Multi-Branch Connections**

## **29.1 Purpose**

The Centre must support different connection scopes.

## **29.2 Connection Scopes**

Possible scopes:

- Personal user connection.
- Department connection.
- Branch connection.
- Organisation-wide connection.
- Legal entity connection.
- System-level connection.

## **29.3 Scope Display**

Every connection must clearly display its ownership and scope.

## **29.4 Inheritance**

Where supported, an organisation-wide connection may be available to authorised branches.

Branch-level overrides must be explicit.

## **29.5 Access Restrictions**

A user must not gain access to another branch's connection simply because both belong to the same organisation.

Access must follow Identity, Organisation and Authority services.

# **30. Offline and Local-First Behaviour**

## **30.1 Purpose**

Doku must remain usable when external providers or internet connectivity are unavailable.

## **30.2 Offline Behaviour**

The Centre should allow users to:

- View locally stored connection configuration.
- View recent activity.
- Review cached diagnostics.
- Prepare configuration changes where safe.
- Queue permitted operations.
- View synchronisation state.

## **30.3 Restricted Operations**

The following generally require an available provider or network:

- New OAuth authentication.
- External API testing.
- Live provider status checks.
- Credential refresh.
- External synchronisation.
- Webhook delivery.
- External account changes.

The UI must clearly distinguish queued, pending and completed operations.

## **30.4 Offline Safety**

Queued operations must be revalidated before execution.

A queued operation must not automatically bypass changed permissions or expired credentials.

# **31. Data Model and UI Concepts**

The Centre must use the established Doku data and integration architecture.

The following concepts are proposed for implementation alignment.

| Entity                         | Purpose                                |
| ------------------------------ | -------------------------------------- |
| IntegrationProvider            | External provider definition           |
| IntegrationCapability          | Provider-supported capability          |
| IntegrationDefinition          | Doku integration package or definition |
| IntegrationConnection          | Configured provider connection         |
| IntegrationCredentialReference | Secure credential reference            |
| IntegrationPermission          | Granted access scope                   |
| IntegrationConfiguration       | Connection configuration               |
| IntegrationHealthRecord        | Connection health observation          |
| IntegrationActivity            | Operational activity record            |
| IntegrationDiagnostic          | Diagnostic information                 |
| IntegrationSyncJob             | Synchronisation job                    |
| IntegrationSyncRecord          | Sync execution result                  |
| IntegrationConflict            | Data synchronisation conflict          |
| WebhookSubscription            | Webhook subscription                   |
| WebhookDelivery                | Delivery record                        |
| APIConnection                  | API connection configuration           |
| APIRequestRecord               | Sanitised API request metadata         |
| ProviderIncident               | Provider outage or incident            |
| IntegrationDependency          | Doku component dependency              |
| IntegrationVersion             | Integration version metadata           |
| IntegrationAuditEvent          | Security-relevant integration event    |

These entities do not need to belong to a single Django application.

Service ownership must follow DPCA and DPIA.

## **31.1 Provider Registry**

The provider registry should contain verified metadata.

It may include:

- Provider name.
- Provider identity.
- Official website.
- Service category.
- Integration definition.
- Authentication methods.
- Capabilities.
- Supported regions where verified.
- Documentation references.
- Compatibility.
- Version.

## **31.2 Connection Record**

Every configured connection should contain:

- Immutable connection ID.
- Provider ID.
- Organisation ID.
- Connection scope.
- Owner.
- Configuration reference.
- Credential reference.
- Status.
- Creation date.
- Last updated date.

Secret values must remain outside ordinary connection records.

## **31.3 Activity Ownership**

Integration activity must preserve:

- Connection reference.
- Actor.
- Source service.
- Event type.
- Timestamp.
- Result.
- Diagnostic reference.

Sensitive payloads should not be stored in general activity records.

# **32. API and Service Integration**

## **32.1 Integration Principle**

The KivyMD interface must interact with backend services through documented Doku APIs.

It must not access provider credentials or manipulate integration database tables directly.

## **32.2 Required Services**

| Service                        | Responsibility                   |
| ------------------------------ | -------------------------------- |
| Identity Service               | User identity                    |
| Organisation Service           | Organisation and branch context  |
| Authority Service              | Permissions and approval         |
| Data Service                   | Authoritative data access        |
| API Gateway                    | API access and routing           |
| Configuration Service          | Integration configuration        |
| Service Discovery              | Provider and component discovery |
| Synchronisation Service        | Data synchronisation             |
| Trust Service                  | Audit and integrity              |
| Deployment Service             | Deployment configuration         |
| Integration Management Service | Connection lifecycle             |
| Credential Management Service  | Secret references and lifecycle  |
| Provider Registry              | Provider definitions             |
| Integration Runtime            | Integration execution            |
| Event Service                  | Event distribution               |
| Notification Service           | Alerts and notifications         |
| Monitoring Service             | Health and diagnostics           |
| Privacy Gateway                | Data exchange controls           |
| Doku Intelligence Gateway      | AI-related integrations          |

## **32.3 Proposed API Operations**

These are logical proposals and must be reconciled with the existing Doku V1 API Specification.

```
GET    /api/v1/integrations/providers/
GET    /api/v1/integrations/providers/{provider_id}/

GET    /api/v1/integrations/connections/
POST   /api/v1/integrations/connections/
GET    /api/v1/integrations/connections/{connection_id}/
PATCH  /api/v1/integrations/connections/{connection_id}/

POST   /api/v1/integrations/connections/{connection_id}/test/
POST   /api/v1/integrations/connections/{connection_id}/activate/
POST   /api/v1/integrations/connections/{connection_id}/pause/
POST   /api/v1/integrations/connections/{connection_id}/resume/
POST   /api/v1/integrations/connections/{connection_id}/reconnect/
POST   /api/v1/integrations/connections/{connection_id}/disconnect/

GET    /api/v1/integrations/connections/{connection_id}/health/
GET    /api/v1/integrations/connections/{connection_id}/activity/
GET    /api/v1/integrations/connections/{connection_id}/permissions/
GET    /api/v1/integrations/connections/{connection_id}/dependencies/

GET    /api/v1/integrations/sync/jobs/
POST   /api/v1/integrations/sync/jobs/
GET    /api/v1/integrations/sync/jobs/{job_id}/
POST   /api/v1/integrations/sync/jobs/{job_id}/retry/

GET    /api/v1/integrations/webhooks/
POST   /api/v1/integrations/webhooks/
GET    /api/v1/integrations/webhooks/{webhook_id}/
PATCH  /api/v1/integrations/webhooks/{webhook_id}/
POST   /api/v1/integrations/webhooks/{webhook_id}/test/
POST   /api/v1/integrations/webhooks/{webhook_id}/replay/

GET    /api/v1/integrations/api-connections/
POST   /api/v1/integrations/api-connections/
GET    /api/v1/integrations/api-connections/{api_connection_id}/
POST   /api/v1/integrations/api-connections/{api_connection_id}/test/

GET    /api/v1/integrations/credentials/
POST   /api/v1/integrations/credentials/{credential_id}/rotate/
POST   /api/v1/integrations/credentials/{credential_id}/revoke/

GET    /api/v1/integrations/diagnostics/
GET    /api/v1/integrations/activity/
```

## **32.4 Event Integration**

Potential events:

```
integration.provider_discovered
integration.connection_created
integration.connection_activated
integration.connection_updated
integration.connection_paused
integration.connection_disconnected

integration.authentication_expired
integration.authentication_failed
integration.permission_changed

integration.health_degraded
integration.health_restored
integration.provider_unavailable

integration.sync_started
integration.sync_completed
integration.sync_failed
integration.sync_conflict_detected

integration.webhook_received
integration.webhook_rejected
integration.webhook_delivered
integration.webhook_failed

integration.credential_rotated
integration.credential_revoked

integration.configuration_changed
integration.security_alert
```

Events must be authenticated, versioned and idempotently processed.

## **32.5 Runtime Boundary**

Integration execution must occur through the approved Doku integration runtime.

The UI must not execute arbitrary external code.

Third-party integration code must follow the Doku Component Standard and established isolation requirements.

# **33. UI Component Architecture**

## **33.1 Reusable Components**

Suggested reusable UI components:

| Component                   | Purpose                     |
| --------------------------- | --------------------------- |
| IntegrationProviderCard     | Provider discovery          |
| IntegrationCategoryTile     | Category navigation         |
| IntegrationStatusIndicator  | Connection state            |
| IntegrationHealthIndicator  | Health assessment           |
| IntegrationConnectionTable  | Connected services register |
| IntegrationDetailsPanel     | Connection details          |
| IntegrationSetupWizard      | Guided setup                |
| IntegrationPermissionList   | Permission display          |
| IntegrationCredentialPanel  | Credential metadata         |
| IntegrationSyncQueue        | Synchronisation queue       |
| IntegrationSyncHistory      | Sync history                |
| IntegrationActivityFeed     | Activity timeline           |
| IntegrationDiagnosticsPanel | Technical diagnostics       |
| APIConnectionEditor         | API configuration           |
| WebhookConfigurationPanel   | Webhook management          |
| WebhookDeliveryTable        | Delivery history            |
| ProviderCapabilityList      | Provider capabilities       |
| IntegrationDependencyPanel  | Dependent Doku components   |
| IntegrationWarningCard      | Warnings and exceptions     |
| IntegrationTestResult       | Connection test result      |

## **33.2 Component Behaviour**

Components must:

- Follow the Doku Design System.
- Respect theme and accessibility settings.
- Support resizing.
- Provide loading and error states.
- Respect permissions.
- Avoid displaying secrets.
- Support Workspace Manager.
- Use backend-confirmed status.

## **33.3 Detachable Components**

Where appropriate, users may detach:

- Connected Services.
- Connection Health.
- Synchronisation Queue.
- Webhook Activity.
- API Diagnostics.
- Integration Activity.

Detachment must not change security context or authority.

# **34. Workspace Manager Integration**

## **34.1 Suggested Workspace Profiles**

### **Integration Administration Workspace**

- Connected Services.
- Provider Registry.
- Connection Details.
- Activity.

### **Integration Monitoring Workspace**

- Connection Health.
- Synchronisation Queue.
- Provider Incidents.
- Integration Alerts.

### **API Administration Workspace**

- API Connections.
- Request History.
- Webhooks.
- Diagnostics.

### **AI Provider Management Workspace**

- AI Provider Connections.
- Model Capabilities.
- Usage Overview.
- Privacy and Permission Review.

### **Business Owner Integration Workspace**

- Connected Services.
- Service Health.
- Required Attention.
- Business Dependencies.

## **34.2 Workspace Behaviour**

Users may:

- Save layouts.
- Detach panels.
- Move panels across monitors.
- Share approved layouts.
- Restore sessions.

Workspace sharing must never grant integration permissions.

# **35. Accessibility and Usability**

The Centre must follow the Doku Accessibility and Inclusive Design specification.

Requirements include:

- Keyboard navigation.
- Clear focus indicators.
- Accessible labels.
- Scalable text.
- Appropriate contrast.
- Clear status descriptions.
- Screen reader support where available.
- Understandable technical error messages.
- Progressive disclosure of advanced settings.

Technical terminology should be explained in plain language.

For example:

Instead of displaying only:

`HTTP 401`

Display:

`Authentication failed. Doku could not verify the credentials supplied by the external service. Reconnect or review the provider's authentication settings.`

Advanced diagnostic details may remain available to authorised administrators.

# **36. Performance Requirements**

The Centre must remain responsive as the number of connections increases.

Requirements:

1. Use paginated connection lists.
2. Avoid loading complete activity histories by default.
3. Retrieve diagnostics on demand.
4. Use background health checks.
5. Respect provider rate limits.
6. Use asynchronous connection tests.
7. Cache permitted provider metadata.
8. Avoid blocking the main UI thread.
9. Use background processing for synchronisation.
10. Provide visible progress for long-running operations.

Suggested initial targets:

| Operation                      | Initial Target            |
| ------------------------------ | ------------------------- |
| Open Integrations Overview     | Under 3 seconds           |
| Load first connection list     | Under 2 seconds           |
| Open connection details        | Under 2 seconds           |
| Load recent activity           | Under 2 seconds           |
| Local configuration validation | Under 1 second            |
| Start connection test          | Immediate acknowledgement |

External provider response time is outside Doku's direct control.

The UI must distinguish Doku processing time from provider response time.

# **37. Error and Recovery States**

The Centre must handle:

- Provider unavailable.
- Authentication failure.
- Invalid credentials.
- Expired credentials.
- Permission denied.
- API rate limit.
- Invalid endpoint.
- TLS or certificate failure.
- Webhook signature failure.
- Synchronisation conflict.
- Invalid payload.
- Provider API version incompatibility.
- Integration runtime failure.
- Local network failure.
- External network failure.
- Credential storage failure.

For every error, display:

1. What happened.
2. Which connection is affected.
3. Whether Doku data was changed.
4. Whether the operation can be retried.
5. Whether administrator action is required.
6. Whether another Doku workflow is affected.
7. Where further diagnostics can be found.

The UI must not report an operation as successful before backend confirmation.

# **38. Security and Privacy**

## **38.1 Security Principles**

The Centre must follow:

- Least Privilege.
- Zero Trust.
- Secure Credential Management.
- Business Data Isolation.
- Authenticated Provider Communication.
- Auditable Changes.
- Privacy by Design.
- Secure Defaults.
- Controlled Third-Party Execution.
- Data Minimisation.

## **38.2 Provider Trust**

External providers must not be trusted merely because they appear in the provider registry.

Every connection must be authenticated and authorised.

## **38.3 External Data**

External data must be treated as untrusted.

It must not:

- Execute automatically.
- Override Doku permissions.
- Modify unrelated records.
- Trigger unrestricted AI actions.
- Bypass validation.
- Become trusted business data without applicable checks.

## **38.4 Credential Security**

Credential storage and access must follow the Doku security architecture.

Credentials must be encrypted and access-controlled.

Secret values must never appear in normal application logs.

## **38.5 AI and Data Privacy**

External AI integrations must pass through DIP and Privacy Gateway controls.

Doku Prime must not receive unrestricted private business data.

## **38.6 Audit**

Sensitive operations must be audited, including:

- Creating connections.
- Changing permissions.
- Rotating credentials.
- Revoking credentials.
- Configuring webhooks.
- Changing data scopes.
- Disconnecting providers.
- Changing integration ownership.

# **39. V1 Implementation Scope**

The Integrations Centre must be delivered incrementally.

## **39.1 V1 Core Features**

The first release should include:

- Integrations Overview.
- Connected Services register.
- Provider metadata registry.
- Provider detail view.
- Basic connection setup workflow.
- Connection status.
- Connection testing.
- Connection details.
- Basic credential references.
- Secure credential storage integration.
- Connection permissions overview.
- Integration activity history.
- Basic health monitoring.
- Connection pause and disconnect.
- Error and diagnostic display.
- Integration settings.
- Role-based access.
- Audit integration.

## **39.2 Initial Provider Priorities**

The initial provider list must be selected according to actual business needs and verified availability.

Potential priorities:

1. One supported email provider.
2. One supported SMS or messaging provider, if commercially and regionally suitable.
3. One external AI model provider.
4. Basic cloud storage integration where required.
5. A supported payment provider only after regional availability and compliance are verified.

The initial implementation should use a small number of reliable providers rather than attempting to support every available platform.

## **39.3 V1 Technical Integration Capabilities**

Where practical:

- OAuth connection support.
- API key authentication.
- Connection testing.
- Basic API request monitoring.
- Basic webhook configuration.
- Basic synchronisation status.
- Credential expiry awareness.
- Provider health checks.

## **39.4 Deferred Features**

The following should not block the initial V1 release:

- Full integration marketplace.
- Self-service third-party developer publishing.
- Complex visual API workflow builder.
- Advanced integration orchestration.
- Large-scale multi-provider data synchronisation.
- Enterprise service mesh.
- Advanced webhook transformation designer.
- Automated provider migration.
- Full developer portal.
- Advanced integration billing and usage marketplace.
- Automated AI-driven provider replacement.

The architecture should retain appropriate extension points.

# **40. Initial Stationery and Printing Business Scenario**

## **40.1 Scenario**

A stationery and printing business wants Doku to send customer notifications and use an external AI provider for selected creative assistance.

## **40.2 Email Connection**

The business owner opens Integrations Centre.

The owner selects an available email provider.

Doku displays:

- Provider identity.
- Required permissions.
- Email sending capabilities.
- Data access explanation.

The owner authenticates with the provider.

Doku tests the connection.

After successful confirmation, the email service appears in Connected Services.

The Notification Centre and relevant business workflows may now use the approved email capability.

## **40.3 AI Provider Connection**

The owner or authorised administrator selects a supported AI provider.

Doku displays:

- Model capabilities.
- Authentication requirements.
- Data handling information.
- Usage configuration.
- Privacy considerations.

The administrator connects the provider and tests it.

The connection becomes available to DIP according to approved capabilities and privacy controls.

## **40.4 Connection Failure**

Several days later, the email provider's credentials expire.

Doku identifies the authentication failure.

The Integrations Overview displays an attention notification.

The owner opens the affected connection.

Doku explains that customer email notifications may be affected.

The owner reauthenticates.

Doku tests the connection.

After successful confirmation, the connection returns to Active.

The incident and recovery activity remain recorded.

## **40.5 Scenario Outcome**

The business owner can manage connected services without manually editing application configuration files or handling API secrets.

Doku retains control over permissions, data exchange and business workflows.

# **41. Acceptance Criteria**

The Centre is ready for its V1 release when the following requirements are met.

## **41.1 Provider Discovery**

- Users can browse available providers.
- Provider categories are displayed.
- Provider capabilities are visible.
- Unsupported providers are not presented as available.
- Provider metadata is maintained and versioned.

## **41.2 Connection Management**

- Authorised users can create connections.
- Connections have unique identities.
- Connection setup is validated.
- Connection tests are available.
- Connection status is displayed.
- Connections can be paused or disconnected.
- Connection ownership and scope are visible.

## **41.3 Credential Security**

- Secrets are stored through approved secure services.
- Secret values are not exposed after storage.
- Credential access is controlled.
- Credential changes are audited.
- Expiry and authentication failures are distinguishable.

## **41.4 Monitoring**

- Connection health is visible.
- Synchronisation status is visible.
- Recent integration activity is available.
- Failures include actionable explanations.
- Provider-reported incidents are distinguishable from Doku-observed failures.

## **41.5 Synchronisation and Webhooks**

- Sync jobs can be monitored.
- Failed jobs can be investigated.
- Conflicts are not silently overwritten.
- Webhook events are authenticated.
- Webhook delivery history is available.
- Replay operations are idempotent.

## **41.6 Security**

- Permissions follow least privilege.
- External data is treated as untrusted.
- Sensitive logs are redacted.
- Third-party execution follows runtime isolation.
- Integration operations are auditable.
- Privacy Gateway controls cannot be bypassed.

## **41.7 Reliability**

- Provider failures do not crash the Doku application.
- Long-running operations do not block the UI.
- Offline status is clearly displayed.
- Failed operations are not falsely reported as successful.
- Repeated requests do not create duplicate business operations.

# **42. Proposed UI Decision Register**

The following items are proposals requiring formal review.

They are not automatically approved architectural decisions.

| ID         | Proposed Decision                                           | Rationale                               |
| ---------- | ----------------------------------------------------------- | --------------------------------------- |
| INT-UI-001 | Establish one Integrations & Connected Services Centre      | Unified connection administration       |
| INT-UI-002 | Separate provider definitions from business connections     | Support multiple accounts and scopes    |
| INT-UI-003 | Establish a provider discovery workspace                    | Improve discoverability                 |
| INT-UI-004 | Use a guided connection setup wizard                        | Reduce configuration errors             |
| INT-UI-005 | Provide a unified Connected Services register               | Central visibility                      |
| INT-UI-006 | Provide a dedicated connection details workspace            | Centralise connection management        |
| INT-UI-007 | Separate connection status from connection health           | Avoid misleading operational states     |
| INT-UI-008 | Establish a dedicated API Connections workspace             | Support technical administration        |
| INT-UI-009 | Establish a dedicated Webhooks workspace                    | Manage event-based integrations         |
| INT-UI-010 | Establish a Synchronisation Centre                          | Centralise data exchange monitoring     |
| INT-UI-011 | Provide integration activity and diagnostics                | Improve troubleshooting                 |
| INT-UI-012 | Use secure credential references                            | Protect sensitive credentials           |
| INT-UI-013 | Provide connection-level permission visibility              | Enforce least privilege                 |
| INT-UI-014 | Support provider replacement workflows                      | Reduce provider lock-in                 |
| INT-UI-015 | Integrate AI providers through DIP                          | Preserve AI architecture boundaries     |
| INT-UI-016 | Integrate payment providers through Finance and POS         | Preserve financial authority            |
| INT-UI-017 | Separate local device management from external integrations | Avoid overlapping responsibilities      |
| INT-UI-018 | Support organisation and branch connection scopes           | Enable multi-branch operations          |
| INT-UI-019 | Support local-first integration administration              | Maintain operational visibility offline |
| INT-UI-020 | Require backend validation of all connection actions        | Prevent UI-only security                |
| INT-UI-021 | Integrate security events with Security Centre              | Centralise security oversight           |
| INT-UI-022 | Use the approved Doku Integration Runtime                   | Maintain execution isolation            |
| INT-UI-023 | Keep provider definitions versioned                         | Support compatibility and maintenance   |
| INT-UI-024 | Implement a small, verified initial provider set            | Protect V1 delivery scope               |

# **43. Final Design Position**

The Doku V1 Integrations & Connected Services Centre establishes the controlled connection layer between Doku and the external services required by businesses.

It provides a consistent environment for discovering providers, establishing connections, managing permissions, monitoring health, handling synchronisation and investigating failures.

It must preserve the central Doku architectural principles:

- Doku remains the authoritative environment for its business records.
- External providers receive only explicitly authorised access.
- Businesses retain ownership and portability of their data.
- Credentials are securely managed.
- Third-party execution is isolated.
- Integrations are replaceable wherever practical.
- AI integrations remain governed by DIP and the Privacy Gateway.
- Financial integrations remain governed by Finance and POS services.
- Local device integrations remain governed by System Guardian and Device Manager.
- All sensitive integration operations remain auditable.

The Centre must make Doku extensible without making it dependent on any single external provider.

**The central design principle is simple: Doku should connect to the services a business needs while retaining control over identity, permissions, data, security and business operations.**

**End of Document**