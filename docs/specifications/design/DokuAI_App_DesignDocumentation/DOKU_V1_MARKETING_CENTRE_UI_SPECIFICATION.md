Continuing with the **Doku V1 Marketing Centre UI Specification**.

This specification establishes Marketing Centre as a native part of Doku, connecting business online presence, website management, creative production, campaign management and marketing intelligence.

A key architectural principle is that Doku handles the technical complexity while business owners retain control over their content, brand identity, advertising expenditure and publication decisions.

**Proposed filename:** `DOKU_V1_MARKETING_CENTRE_UI_SPECIFICATION.md`

# **DOKU V1 MARKETING CENTRE UI SPECIFICATION**

```
# Doku V1 Marketing Centre UI Specification

**Product:** Doku
**Company:** DokuAI
**Document:** Marketing Centre UI Specification
**Version:** 1.0
**Status:** Proposed UI Specification
**Platform:** Doku V1 Desktop
**Primary UI Framework:** KivyMD
**Backend:** Django + Django REST Framework
**Architecture:** Doku V1 Modular Monolith

---

# 1. Purpose

Doku Marketing Centre is the unified marketing
management environment within Doku.

Its purpose is to help businesses establish,
manage and improve their market presence without
requiring business owners to become marketing
or technical specialists.

Marketing Centre combines:

1. Marketing Intelligence.
2. Business Online Presence.
3. Doku Presence Studio.
4. Marketing Content Management.
5. Campaign Management.
6. Customer Engagement.
7. Marketing Analytics.
8. Marketing Automation.
9. Marketing Performance Reporting.

It should serve small businesses that have never
established an online presence as well as larger
organisations managing multiple branches,
products, brands and campaigns.

## 1.1 Business Examples

A stationery and printing business should be able to:

- Create its business website.
- Publish its business information.
- Display stationery products.
- Promote printing services.
- Publish promotional flyers.
- Announce special offers.
- Manage campaigns.
- Monitor customer enquiries.
- Understand which marketing activities generate
  customer interest.
- Review marketing performance.

A restaurant should be able to:

- Publish its menu.
- Promote special meals.
- Advertise events.
- Display opening hours.
- Publish photographs.
- Receive enquiries and orders through supported
  integrations.

A hardware store should be able to:

- Display product categories.
- Promote building materials.
- Publish special offers.
- Manage product-related campaigns.
- Connect marketing content to inventory.

The same Marketing Centre should support these
different business profiles through configuration
rather than separate applications.

---

# 2. Core Design Principles

## 2.1 Marketing Is a Native Doku Capability

Marketing must be integrated into Doku rather than
treated as an unrelated external service.

It should connect with:

- Creative Studio.
- Customer Centre.
- Inventory Centre.
- POS Terminal.
- Finance Centre.
- Business Intelligence Centre.
- Order Management.
- Business Profile.
- Doku Intelligence Platform.

## 2.2 Business Owner Control

The business owner retains control over:

- Business identity.
- Brand presentation.
- Website content.
- Product descriptions.
- Published offers.
- Campaign objectives.
- Marketing budgets.
- Advertising expenditure.
- Publication approval.
- External marketing accounts.

Doku may recommend and prepare actions, but
authority remains governed by Doku Authority.

## 2.3 Doku Handles Technical Complexity

Doku should manage technical website operations
where the selected hosting arrangement supports it.

Examples:

- Website creation.
- Website publishing.
- Hosting configuration.
- Website updates.
- Domain connection guidance.
- Website availability monitoring.
- Technical maintenance.
- Backup management.
- Security configuration.
- Website performance monitoring.

The owner should not need to understand web servers,
deployment pipelines or website frameworks.

## 2.4 Optional Online Presence

Businesses must be able to use Doku without
publishing a website.

Online presence is an optional capability.

A business may begin with internal marketing
planning and activate online presence later.

## 2.5 Ownership and Portability

Businesses retain ownership and control of their
business content and approved assets.

They should be able to export:

- Website content.
- Business profile information.
- Product catalogue data.
- Images.
- Documents.
- Campaign records.
- Customer engagement records subject to privacy
  and retention rules.

Domain ownership and hosting arrangements must
remain transparent.

---

# 3. Marketing Centre Global UI Architecture

Marketing Centre uses the established Doku global
interface shell.

Its primary interface regions are:

1. Marketing Navigation.
2. Marketing Command Bar.
3. Marketing Overview.
4. Marketing Workspace.
5. Marketing Intelligence Panel.
6. Activity and Notification Panel.

## 3.1 Default Layout

----------------------------------------------------------------
| DOKU GLOBAL NAVIGATION                                        |
|--------------------------------------------------------------|
| Marketing Centre | Business Context | Search | Notifications |
|--------------------------------------------------------------|
| Marketing       | Main Marketing Workspace    | Intelligence  |
| Navigation      |                              | Panel         |
|                 |                              |               |
| Overview        | Marketing Overview           | Opportunities |
| Online Presence |                              | Recommendations|
| Website         | Campaigns                    | Performance   |
| Campaigns       |                              | Alerts        |
| Content         |                              |               |
| Customers       |                              |               |
| Analytics       |                              |               |
| Settings        |                              |               |
|--------------------------------------------------------------|
| MARKETING ACTIVITY / TASKS / APPROVALS                        |
----------------------------------------------------------------

The workspace should adapt to the selected section.

Users may detach supported panels and move them
through Doku Workspace Manager.

---

# 4. Marketing Navigation

The navigation panel provides access to the main
marketing functions.

Marketing Centre
|
|-- Overview
|
|-- Marketing Intelligence
|
|-- Online Presence
|   |-- Business Profile
|   |-- Presence Studio
|   |-- Website Manager
|   |-- Product Catalogue
|   |-- Website Analytics
|
|-- Campaigns
|   |-- Campaign Overview
|   |-- Campaign Planner
|   |-- Active Campaigns
|   |-- Campaign Calendar
|   |-- Campaign Reports
|
|-- Content
|   |-- Content Library
|   |-- Content Calendar
|   |-- Creative Projects
|   |-- Published Content
|
|-- Customer Engagement
|
|-- Marketing Analytics
|
|-- Marketing Automation
|
|-- Brand and Marketing Settings

Navigation items should respect business profile,
installed capabilities and user permissions.

---

# 5. Marketing Command Bar

The Marketing Command Bar provides frequently
used marketing controls.

## 5.1 Controls

- Business or brand selector.
- Branch selector.
- Marketing period selector.
- Search.
- Create campaign.
- Create content.
- Open Presence Studio.
- Notifications.
- Pending approvals.
- Doku Marketing Assistant.

## 5.2 Context Selection

Marketing context may include:

- Organisation.
- Business.
- Brand.
- Branch.
- Campaign.
- Marketing channel.

A campaign may be organisation-wide or restricted
to selected branches.

The interface must clearly identify the active
context before users publish or change content.

---

# 6. Marketing Overview

Marketing Overview provides a summary of the
business's marketing activities.

## 6.1 Overview Dashboard

The dashboard should display:

### Business Presence

- Website status.
- Online presence status.
- Published content.
- Website enquiries.
- Product catalogue status.

### Campaign Performance

- Active campaigns.
- Scheduled campaigns.
- Completed campaigns.
- Campaign expenditure.
- Available budget.
- Campaign results.

### Customer Engagement

- New enquiries.
- Customer responses.
- Website interactions.
- Campaign responses.
- Customer engagement trends.

### Marketing Attention

- Campaigns awaiting approval.
- Content awaiting review.
- Website issues.
- Campaign budget warnings.
- Expired promotions.
- Unanswered enquiries.

## 6.2 Dashboard Perspectives

The dashboard should provide three perspectives.

### Overview

A general summary of marketing activities.

### Performance

A detailed view of marketing results.

### Attention

Issues requiring investigation or action.

## 6.3 Role-Based Overview

Different roles should see different information.

Business Owner:
- Overall marketing performance.
- Budget.
- Campaign approvals.
- Business presence.
- Strategic recommendations.

Marketing Manager:
- Campaigns.
- Content.
- Publishing schedules.
- Customer engagement.
- Performance reports.

Marketing Assistant:
- Assigned content tasks.
- Campaign preparation.
- Drafts.
- Customer engagement tasks.

Branch Manager:
- Branch-specific campaigns.
- Local marketing activity.
- Branch customer engagement.

Permissions must be enforced by backend services.

---

# 7. Business Online Presence

Business Online Presence is the collection of
digital identity and public-facing business
information managed through Doku.

It is not limited to a website.

## 7.1 Online Presence Components

- Business profile.
- Website.
- Product and service catalogue.
- Business contact information.
- Business location information.
- Opening hours.
- Brand identity.
- Public announcements.
- Marketing content.
- Customer enquiry channels.

## 7.2 Business Profile Manager

The Business Profile Manager allows authorised
users to manage public business information.

Information may include:

- Business name.
- Business description.
- Business logo.
- Business category.
- Contact details.
- Address or service area.
- Opening hours.
- Products and services.
- Photographs.
- Social links where supported.
- Public announcements.

The business profile should draw from the
authoritative Doku Business Profile where possible.

Public-facing information may be edited separately
without changing legal or accounting records.

## 7.3 Multiple Business Profiles

An organisation may have:

- One main business profile.
- Multiple brand profiles.
- Branch-specific public profiles.
- Product-specific profiles.

The organisation structure determines which
profiles a user may manage.

## 7.4 Publication Review

Changes to public business information may require
review or approval.

The system should distinguish:

- Draft information.
- Approved information.
- Published information.
- Archived information.

---

# 8. Doku Presence Studio

Presence Studio is the guided environment for
creating and managing a business website.

It should make website creation accessible to
business owners without requiring programming
knowledge.

## 8.1 Core Capabilities

- Website creation.
- Website templates.
- Website structure.
- Page creation.
- Page editing.
- Business information.
- Product catalogue display.
- Service descriptions.
- Image management.
- Contact information.
- Enquiry forms.
- Website preview.
- Website publishing.
- Website version history.
- Website backup.
- Domain management.
- Hosting management.

## 8.2 Presence Studio Interface

----------------------------------------------------------------
| PRESENCE STUDIO | Save | Preview | Publish | Settings          |
|--------------------------------------------------------------|
| Website       | Website Page Preview          | Properties     |
| Navigation    |                                |                |
|               |                                | Page Settings  |
| Pages         |          WEBSITE               | Layout         |
| Home          |          PREVIEW               | Typography     |
| About         |                                | Colours        |
| Products      |                                | Spacing        |
| Services      |                                |                |
| Contact       |                                |                |
|               |                                |                |
|--------------------------------------------------------------|
| Website Assets / Components / Page Structure                  |
|--------------------------------------------------------------|
| DOKU WEBSITE ASSISTANT                                       |
----------------------------------------------------------------

## 8.3 Website Creation Wizard

The wizard guides the user through website creation.

### Step 1: Business Information

Collect or select:

- Business name.
- Business description.
- Business category.
- Business contact details.
- Location or service area.
- Business logo.

Doku should reuse verified information from
the Business Profile where authorised.

### Step 2: Website Objective

Examples:

- Business information.
- Product catalogue.
- Service promotion.
- Customer enquiries.
- Marketing and brand awareness.
- Online ordering where supported.
- E-commerce where enabled.

### Step 3: Website Structure

Doku recommends suitable pages.

Example:

Home
|
|-- About
|
|-- Products
|
|-- Services
|
|-- Gallery
|
|-- Contact
|
|-- Enquiry Form

The user can add, remove or rename pages.

### Step 4: Design Selection

Users select:

- Website template.
- Colour scheme.
- Typography.
- Layout style.
- Brand profile.

### Step 5: Content Preparation

Users may provide their own content or ask
Doku to draft it.

AI-generated content must remain editable.

### Step 6: Preview

The user reviews:

- Desktop layout.
- Tablet layout.
- Mobile layout.

### Step 7: Publishing Preparation

Doku checks:

- Missing information.
- Broken links.
- Missing images.
- Page titles.
- Contact details.
- Mobile layout.
- Basic accessibility issues.
- Required publishing configuration.

### Step 8: Approval and Publication

The website is published only after the required
authority and user approval are satisfied.

## 8.4 Website Page Manager

Users should be able to:

- Create pages.
- Rename pages.
- Duplicate pages.
- Delete pages.
- Rearrange navigation.
- Edit page content.
- Preview pages.
- Publish approved changes.

## 8.5 Website Components

Presence Studio should provide reusable components:

- Header.
- Navigation.
- Hero section.
- Text section.
- Image section.
- Image gallery.
- Product grid.
- Service cards.
- Contact details.
- Contact form.
- Business hours.
- Map or location section where supported.
- Footer.
- Promotional banner.

The website engine should manage responsive
behaviour and component compatibility.

## 8.6 Website Preview

The user must be able to preview the website
before publication.

Preview modes:

- Desktop.
- Tablet.
- Mobile.

Preview must not accidentally publish changes.

---

# 9. Website Hosting and Domain Manager

The Website Manager provides a unified interface
for website deployment and technical operations.

## 9.1 Hosting Options

The architecture should support:

1. DokuAI-managed hosting.
2. Compatible external hosting.
3. Business-controlled hosting.
4. Future self-hosted deployments.

The actual options depend on available provider
integrations.

## 9.2 Hosting Dashboard

Information may include:

- Hosting provider.
- Website deployment status.
- Website availability.
- Storage usage.
- Bandwidth usage where available.
- Backup status.
- SSL/TLS status.
- Last deployment.
- Last successful backup.

## 9.3 Domain Manager

Functions:

- Connect domain.
- Configure DNS guidance.
- Verify domain ownership.
- Monitor domain status.
- Manage domain renewal information.
- Display certificate status.
- Provide connection troubleshooting.

Domain registration and renewal must be transparent.

Doku should not imply that a domain is owned by
the business merely because it is connected to
a website.

## 9.4 Website Deployment

Proposed lifecycle:

Draft
  |
  v
Review
  |
  v
Approved
  |
  v
Deployment Prepared
  |
  v
Deploying
  |
  v
Verification
  |
  v
Published

If deployment fails, Doku should retain the previous
working website where the hosting architecture
supports rollback.

## 9.5 Website Maintenance

The system should support:

- Website backups.
- Version history.
- Restore.
- Security monitoring.
- Availability checks.
- Deployment history.
- Error notifications.

Website technical operations must not silently
change business content.

---

# 10. Product and Service Catalogue Publishing

Marketing Centre should provide a public-facing
catalogue using authorised product and service
information from Doku.

## 10.1 Catalogue Information

- Product name.
- Description.
- Images.
- Category.
- Product features.
- Public price where approved.
- Availability information where supported.
- Contact or enquiry action.

## 10.2 Inventory Integration

The catalogue should obtain product information
from Inventory Centre.

The system must distinguish:

- Public catalogue visibility.
- Internal stock availability.
- Actual sellable stock.
- Reserved stock.
- Discontinued products.

The public catalogue must not expose private
inventory or supplier information.

## 10.3 Pricing

Public prices should use approved pricing rules.

The catalogue must not expose:

- Internal purchase cost.
- Supplier quotations.
- Internal margins.
- Private customer pricing.
- Restricted wholesale terms.

Where different customer pricing applies, the
catalogue must use the appropriate public price
or an authorised enquiry process.

## 10.4 Service Catalogue

Services may include:

- Printing.
- Photocopying.
- Scanning.
- Graphic design.
- Document preparation.
- Delivery.
- Repair services.
- Other business services.

The business controls which services are publicly
displayed.

---

# 11. Marketing Content Management

The Content Centre manages content used in
marketing activities.

## 11.1 Content Types

- Text.
- Images.
- Graphics.
- Flyers.
- Posters.
- Videos where supported.
- Product announcements.
- Promotional content.
- Website pages.
- News and updates.
- Email content where supported.

## 11.2 Content Library

The library should support:

- Drafts.
- Approved content.
- Published content.
- Archived content.
- Reusable content.
- Campaign-linked content.

## 11.3 Content Details

Each content record should contain:

- Content ID.
- Title.
- Content type.
- Description.
- Owner.
- Author.
- Associated brand.
- Associated campaign.
- Created date.
- Modified date.
- Publication status.
- Asset references.
- Approval history.

## 11.4 Creative Studio Integration

Users should be able to create marketing content
directly in Creative Studio.

Example:

1. Open a campaign.
2. Create a promotional flyer.
3. Open Creative Studio.
4. Design the flyer.
5. Save the creative project.
6. Submit the content for review.
7. Approve it.
8. Attach it to the campaign.
9. Publish through an authorised channel.

Creative Studio remains responsible for creative
editing.

Marketing Centre remains responsible for
campaign context and publication workflow.

---

# 12. Content Calendar

The Content Calendar provides a visual schedule
of planned marketing content.

## 12.1 Calendar Views

- Monthly.
- Weekly.
- Daily.
- List.

## 12.2 Calendar Entries

Each entry may contain:

- Content title.
- Content type.
- Campaign.
- Brand.
- Channel.
- Scheduled date.
- Responsible user.
- Approval status.
- Publication status.

## 12.3 Calendar Actions

Users may:

- Create content.
- Schedule content.
- Reschedule content.
- Assign content tasks.
- Review pending content.
- Open linked creative projects.

A calendar entry is not evidence that content
has actually been published.

Publication status must come from the relevant
publishing integration or verified website deployment.

---

# 13. Campaign Management

Campaign Management provides the tools for
planning, preparing, executing and evaluating
marketing campaigns.

## 13.1 Campaign Types

- Product promotion.
- Service promotion.
- Seasonal promotion.
- New product launch.
- Brand awareness.
- Customer retention.
- Customer acquisition.
- Event promotion.
- Branch promotion.
- Community engagement.
- Website traffic campaign.

## 13.2 Campaign Overview

The Campaign Overview should display:

- Campaign name.
- Campaign objective.
- Campaign status.
- Start and end dates.
- Budget.
- Actual expenditure.
- Responsible manager.
- Associated products or services.
- Target audience.
- Selected channels.

## 13.3 Campaign Creation Wizard

### Step 1: Campaign Objective

The user defines what the campaign should achieve.

Examples:

- Promote a new service.
- Increase awareness.
- Announce a special offer.
- Generate customer enquiries.
- Promote a seasonal product.

### Step 2: Target Audience

The user may define an audience using authorised
customer segments and marketing criteria.

Examples:

- Existing customers.
- Wholesale customers.
- Local customers.
- New customers.
- Customers interested in selected services.

Customer data use must follow privacy settings
and applicable consent requirements.

### Step 3: Products and Services

Users select relevant products or services.

Marketing Centre may retrieve information from
Inventory and the Service Catalogue.

### Step 4: Marketing Channels

Possible channels:

- Business website.
- Email integrations.
- Social media integrations.
- Printed promotional materials.
- Other approved external channels.

Unavailable integrations must not appear as
operational publishing capabilities.

### Step 5: Budget

The campaign may include:

- Planned budget.
- Approved budget.
- Actual expenditure.
- Remaining budget.

Advertising expenditure requires the appropriate
financial authority.

### Step 6: Content

Users prepare:

- Campaign description.
- Images.
- Flyers.
- Posters.
- Product information.
- Website content.
- Other campaign assets.

### Step 7: Schedule

Users configure:

- Campaign start.
- Campaign end.
- Content schedule.
- Publication schedule.

### Step 8: Review and Approval

The campaign is submitted to the appropriate
reviewer or authority.

### Step 9: Activation

Activation requires the appropriate approval.

## 13.4 Campaign Lifecycle

Draft
  |
  v
Planning
  |
  v
Content Preparation
  |
  v
Awaiting Approval
  |
  v
Approved
  |
  v
Scheduled
  |
  v
Active
  |
  v
Completed
  |
  v
Evaluated
  |
  v
Archived

Campaigns may also be:

- Paused.
- Cancelled.
- Rejected.

## 13.5 Campaign Monitoring

Campaign monitoring should display:

- Campaign status.
- Scheduled activities.
- Published content.
- Budget consumption.
- Available performance data.
- Issues.
- Pending approvals.

Doku should clearly label unavailable or estimated
performance figures.

---

# 14. Customer Engagement

Customer Engagement connects marketing activities
with the Customer Centre.

## 14.1 Engagement Sources

Where supported:

- Website enquiries.
- Contact forms.
- Email.
- Campaign responses.
- Customer feedback.
- Social media integrations.
- Other connected communication channels.

## 14.2 Engagement Inbox

The interface should provide:

- New enquiries.
- Unassigned enquiries.
- Assigned enquiries.
- Awaiting response.
- Responded.
- Closed.

## 14.3 Enquiry Information

An enquiry may contain:

- Enquiry ID.
- Customer identity where provided.
- Contact information.
- Enquiry source.
- Message.
- Related campaign.
- Related product or service.
- Assigned employee.
- Status.
- Response history.

## 14.4 Assignment

Enquiries may be assigned to authorised employees.

Assignments should create linked operational
tasks where appropriate.

## 14.5 Customer Privacy

Marketing Centre must not automatically treat
every customer contact as consent for promotional
communications.

Communication permissions and preferences
must be respected.

---

# 15. Marketing Intelligence

Marketing Intelligence is the analytical and
recommendation capability within Marketing Centre.

It helps businesses understand their market
presence and make better marketing decisions.

## 15.1 Intelligence Capabilities

- Marketing performance analysis.
- Campaign analysis.
- Content performance analysis.
- Customer engagement analysis.
- Product promotion recommendations.
- Marketing opportunity identification.
- Campaign budget analysis.
- Seasonal trend analysis.
- Marketing risk detection.
- Marketing planning assistance.

## 15.2 Marketing Intelligence Dashboard

The dashboard should display:

- Marketing performance trends.
- Campaign comparisons.
- Content engagement.
- Website activity.
- Customer enquiry trends.
- Product promotion performance.
- Marketing expenditure.

## 15.3 Evidence-Based Recommendations

Doku may recommend:

- Promoting a product with sufficient stock.
- Creating a seasonal campaign.
- Updating outdated website information.
- Improving product descriptions.
- Creating a flyer for a popular service.
- Reviewing an underperforming campaign.

Recommendations must identify the evidence
supporting them.

## 15.4 Inventory-Aware Marketing

Marketing Intelligence should consider inventory
information before recommending product promotions.

For example:

If a product has very low stock, Doku should
warn the user before recommending a large
promotional campaign.

The recommendation must account for:

- Available stock.
- Reserved stock.
- Replenishment status.
- Expected demand.
- Product profitability where authorised.

Marketing Intelligence must not independently
change inventory quantities or prices.

## 15.5 Finance-Aware Marketing

Where authorised, the system may analyse:

- Campaign expenditure.
- Budget utilisation.
- Sales associated with campaigns.
- Marketing cost trends.
- Campaign profitability estimates.

Attribution must be clearly explained.

Doku must not claim that a campaign caused
additional sales when the available evidence
only establishes correlation or association.

## 15.6 Intelligence Confidence

Recommendations should communicate:

- Evidence source.
- Analysis period.
- Data completeness.
- Assumptions.
- Confidence or uncertainty.
- Recommended next action.

---

# 16. Doku Marketing Assistant

The Marketing Assistant is the conversational
interface for marketing-related tasks.

It should understand the current marketing context.

## 16.1 Example Requests

- Create a marketing plan for my stationery shop.
- Help promote our printing services.
- Prepare a flyer for our new products.
- Review this campaign.
- Suggest products we should promote.
- Analyse our website performance.
- Improve our business description.
- Plan a Christmas promotion.
- Identify marketing opportunities.
- Explain why our campaign is performing poorly.

## 16.2 Assistant Capabilities

The assistant may:

- Explain marketing data.
- Draft campaign plans.
- Prepare content.
- Recommend audiences.
- Suggest marketing channels.
- Generate creative briefs.
- Create linked tasks.
- Prepare campaign drafts.
- Analyse results.
- Recommend improvements.

## 16.3 Authority Boundaries

The assistant must not independently:

- Spend advertising money.
- Publish unapproved campaigns.
- Change approved budgets.
- Change public prices.
- Make unsupported business claims.
- Send unsolicited promotional communications.
- Modify customer consent.
- Change domain ownership.
- Transfer website ownership.

Consequential actions require the appropriate
Doku Authority checks and approval.

---

# 17. Marketing Automation

Marketing Automation provides configurable
automation for repetitive marketing tasks.

## 17.1 Possible Automations

- Remind users to update website information.
- Notify users about campaign deadlines.
- Create draft content from approved templates.
- Alert users about expiring promotions.
- Generate scheduled performance reports.
- Notify employees of new enquiries.
- Identify outdated product information.
- Recommend campaign reviews.

## 17.2 Automation Configuration

Each automation should define:

- Name.
- Purpose.
- Trigger.
- Conditions.
- Actions.
- Owner.
- Permission requirements.
- Approval requirements.
- Status.
- Execution history.

## 17.3 Autonomy Boundaries

Automation should be configurable by action type.

Examples:

- Observe.
- Recommend.
- Prepare.
- Execute with approval.
- Execute within an explicitly authorised policy.

The business owner controls permitted autonomy
subject to mandatory Doku security controls.

---

# 18. Marketing Reports

The Reports workspace provides marketing
performance information.

## 18.1 Standard Reports

- Marketing Overview.
- Campaign Performance.
- Campaign Expenditure.
- Website Activity.
- Customer Enquiries.
- Content Performance.
- Product Promotion.
- Marketing Activity.
- Branch Marketing Comparison.

## 18.2 Report Filters

- Date range.
- Campaign.
- Brand.
- Branch.
- Channel.
- Product.
- Service.
- Customer segment.

## 18.3 Export

Reports may support:

- PDF.
- CSV.
- Spreadsheet formats where implemented.

Reports must identify their reporting period,
data source and limitations.

---

# 19. Integration with Other Doku Centres

Marketing Centre participates in the wider Doku
service architecture.

## 19.1 Creative Studio

Responsibilities:

- Creative production.
- Document creation.
- Graphic design.
- Image editing.
- Creative asset management.

Marketing Centre manages campaign context,
content scheduling and publication.

## 19.2 Customer Centre

Responsibilities:

- Customer profiles.
- Contact information.
- Customer preferences.
- Customer communication history.
- Customer segments.

Marketing Centre uses only authorised customer
information for marketing activities.

## 19.3 Inventory Centre

Responsibilities:

- Product information.
- Service information.
- Stock availability.
- Product categories.
- Approved public pricing.

## 19.4 Finance Centre

Responsibilities:

- Marketing expenditure.
- Campaign budgets.
- Advertising invoices.
- Financial reporting.
- Campaign-related financial analysis.

## 19.5 Business Intelligence Centre

Responsibilities:

- Cross-business analysis.
- Performance dashboards.
- Predictive analysis.
- Business opportunities.
- Strategic reporting.

Marketing Centre provides marketing-specific
data and context.

## 19.6 Printing Centre

Responsibilities:

- Promotional print jobs.
- Flyers.
- Posters.
- Brochures.
- Business cards.
- Printed campaign materials.

## 19.7 Operations Centre

Responsibilities:

- Marketing-related tasks.
- Campaign production tasks.
- Employee assignments.
- Approval workflows.
- Operational coordination.

Marketing Centre owns marketing campaign
records; Operations Centre coordinates shared
operational tasks.

---

# 20. Roles and Permissions

Access should follow Doku Identity, Organisation
and Authority services.

## 20.1 Proposed Roles

Business Owner:
- Full marketing oversight.
- Budget authority subject to configured limits.
- Website publication authority.
- Campaign approval.

Marketing Manager:
- Campaign management.
- Content coordination.
- Marketing reporting.
- Assigned publication actions.

Marketing Assistant:
- Content preparation.
- Draft creation.
- Enquiry handling.
- Assigned tasks.

Branch Manager:
- Branch marketing.
- Branch content.
- Local campaigns within authority.

Content Creator:
- Creative production.
- Asset preparation.
- Content editing.

Viewer:
- Read-only access to permitted marketing data.

These are proposed role templates, not fixed
system roles.

## 20.2 Permission Separation

The system must distinguish:

- View marketing information.
- Create marketing content.
- Edit content.
- Approve content.
- Publish content.
- Manage campaigns.
- Approve campaign budgets.
- Manage website.
- Connect external services.
- View customer engagement data.

A user may hold several roles.

---

# 21. Notifications and Activity

Marketing Centre should provide notifications
for important marketing events.

Examples:

- Campaign awaiting approval.
- Website deployment completed.
- Website deployment failed.
- New customer enquiry.
- Campaign budget warning.
- Content publication scheduled.
- Domain verification required.
- Website backup failed.
- Campaign completed.
- Marketing report available.

Activity history should record relevant changes,
including author, timestamp and affected record.

---

# 22. Proposed Backend API Specification

The following endpoints are conceptual.

## 22.1 Marketing Overview

GET /api/v1/marketing/overview/

GET /api/v1/marketing/metrics/

## 22.2 Business Presence

GET /api/v1/marketing/presence/

POST /api/v1/marketing/presence/

PATCH /api/v1/marketing/presence/{presence_id}/

## 22.3 Websites

GET /api/v1/marketing/websites/

POST /api/v1/marketing/websites/

GET /api/v1/marketing/websites/{website_id}/

PATCH /api/v1/marketing/websites/{website_id}/

POST /api/v1/marketing/websites/{website_id}/preview/

POST /api/v1/marketing/websites/{website_id}/publish/

GET /api/v1/marketing/websites/{website_id}/deployments/

## 22.4 Website Pages

GET /api/v1/marketing/websites/{website_id}/pages/

POST /api/v1/marketing/websites/{website_id}/pages/

PATCH /api/v1/marketing/pages/{page_id}/

DELETE /api/v1/marketing/pages/{page_id}/

## 22.5 Campaigns

GET /api/v1/marketing/campaigns/

POST /api/v1/marketing/campaigns/

GET /api/v1/marketing/campaigns/{campaign_id}/

PATCH /api/v1/marketing/campaigns/{campaign_id}/

POST /api/v1/marketing/campaigns/{campaign_id}/submit-review/

POST /api/v1/marketing/campaigns/{campaign_id}/activate/

POST /api/v1/marketing/campaigns/{campaign_id}/pause/

POST /api/v1/marketing/campaigns/{campaign_id}/complete/

## 22.6 Content

GET /api/v1/marketing/content/

POST /api/v1/marketing/content/

GET /api/v1/marketing/content/{content_id}/

PATCH /api/v1/marketing/content/{content_id}/

POST /api/v1/marketing/content/{content_id}/submit-review/

POST /api/v1/marketing/content/{content_id}/schedule/

## 22.7 Customer Engagement

GET /api/v1/marketing/enquiries/

GET /api/v1/marketing/enquiries/{enquiry_id}/

POST /api/v1/marketing/enquiries/{enquiry_id}/assign/

POST /api/v1/marketing/enquiries/{enquiry_id}/respond/

## 22.8 Marketing Intelligence

GET /api/v1/marketing/intelligence/overview/

GET /api/v1/marketing/intelligence/recommendations/

POST /api/v1/marketing/intelligence/analyse/

## 22.9 Reports

GET /api/v1/marketing/reports/

POST /api/v1/marketing/reports/generate/

All mutations require backend permission checks,
audit records and appropriate idempotency controls.

External publishing operations must use
provider-specific integration services.

---

# 23. KivyMD Component Architecture

Suggested package structure:

doku/
└── components/
    └── marketing_centre/
        ├── __init__.py
        ├── manifest.json
        ├── component.py
        │
        ├── navigation/
        │   └── marketing_navigation.py
        │
        ├── command_bar/
        │   └── marketing_command_bar.py
        │
        ├── overview/
        │   ├── marketing_overview.py
        │   ├── presence_summary.py
        │   ├── campaign_summary.py
        │   └── marketing_attention.py
        │
        ├── presence/
        │   ├── business_profile_manager.py
        │   ├── presence_studio.py
        │   ├── website_manager.py
        │   ├── website_builder.py
        │   ├── website_page_manager.py
        │   ├── website_preview.py
        │   ├── domain_manager.py
        │   └── hosting_manager.py
        │
        ├── catalogue/
        │   ├── public_catalogue.py
        │   ├── product_publisher.py
        │   └── service_publisher.py
        │
        ├── campaigns/
        │   ├── campaign_manager.py
        │   ├── campaign_wizard.py
        │   ├── campaign_details.py
        │   ├── campaign_calendar.py
        │   ├── campaign_budget.py
        │   └── campaign_performance.py
        │
        ├── content/
        │   ├── content_library.py
        │   ├── content_manager.py
        │   ├── content_calendar.py
        │   └── publication_manager.py
        │
        ├── engagement/
        │   ├── engagement_inbox.py
        │   ├── enquiry_details.py
        │   └── engagement_assignment.py
        │
        ├── intelligence/
        │   ├── marketing_intelligence.py
        │   ├── recommendation_panel.py
        │   └── marketing_analysis.py
        │
        ├── assistant/
        │   ├── marketing_assistant.py
        │   └── marketing_task_planner.py
        │
        ├── automation/
        │   ├── automation_manager.py
        │   └── automation_history.py
        │
        ├── reports/
        │   ├── marketing_reports.py
        │   └── report_builder.py
        │
        ├── services/
        │   ├── marketing_api.py
        │   ├── campaign_service.py
        │   ├── website_service.py
        │   ├── content_service.py
        │   └── engagement_service.py
        │
        └── tests/
            ├── test_campaigns.py
            ├── test_website_management.py
            ├── test_content_management.py
            ├── test_publication.py
            ├── test_permissions.py
            └── test_marketing_integrations.py

The KivyMD component must communicate with
authoritative backend services through approved
Doku APIs.

Website rendering and hosting are separate
technical responsibilities from desktop UI rendering.

---

# 24. Offline and Synchronisation Behaviour

Marketing Centre should distinguish local marketing
work from externally published activities.

## 24.1 Offline Capabilities

Where supported:

- View cached marketing information.
- Draft campaign plans.
- Prepare content.
- Edit local creative assets.
- Review saved reports.
- Create pending marketing tasks.

## 24.2 Operations Requiring Connectivity

Depending on hosting and providers:

- Website deployment.
- Domain verification.
- External publishing.
- External campaign activation.
- Remote analytics retrieval.
- External customer communications.

## 24.3 Pending Actions

Offline actions must be clearly marked as pending.

Doku must never show a website or campaign as
published merely because a local draft was saved.

## 24.4 Synchronisation

Synchronisation should preserve:

- Campaign versions.
- Content versions.
- Website versions.
- Publication history.
- Approval history.
- Enquiry records.

Conflicts require explicit resolution where
automatic reconciliation is unsafe.

---

# 25. Security, Privacy and Data Governance

Marketing Centre must follow the Doku security
and privacy architecture.

Requirements:

- Organisation-level data isolation.
- Branch-level access controls.
- Permission-controlled website management.
- Secure external integration credentials.
- Auditable publication actions.
- Customer consent management.
- Privacy-controlled analytics.
- Secure domain and hosting management.
- Controlled content export.
- Approved AI data transfers.

## 25.1 Customer Communications

Marketing Centre must respect customer communication
preferences and applicable consent requirements.

A customer enquiry does not automatically grant
permission for unrelated promotional messaging.

## 25.2 External Integrations

External integrations must:

- Use approved credentials.
- Support secure token storage.
- Enforce least privilege.
- Record connection status.
- Support disconnection.
- Handle revoked credentials.
- Avoid exposing private business data.

## 25.3 Website Security

Website hosting and deployment must support
appropriate security controls.

Examples:

- HTTPS.
- Secure administrative access.
- Backup protection.
- Access logging.
- Software maintenance.
- Vulnerability management.

The exact controls depend on the selected hosting
architecture and provider.

---

# 26. V1 Implementation Scope

Marketing Centre V1 should establish the foundation
for integrated business marketing.

## 26.1 Included in V1

1. Marketing Centre overview.
2. Basic business public profile management.
3. Basic marketing content library.
4. Campaign creation and management.
5. Campaign scheduling.
6. Campaign approval workflow.
7. Basic campaign budget records.
8. Creative Studio integration.
9. Basic product and service catalogue publishing
   where the website capability is available.
10. Marketing Assistant.
11. Basic marketing reports.
12. Website creation foundation.
13. Website templates.
14. Website preview.
15. Controlled website publishing through an
    implemented hosting provider.
16. Basic customer enquiry management.
17. Role-based access.
18. Marketing activity history.
19. Offline draft preparation.

## 26.2 Deferred Beyond Initial V1

- Full multi-channel advertising automation.
- Advanced social media publishing integrations.
- Advanced attribution modelling.
- Sophisticated marketing segmentation.
- Automated advertising bidding.
- Advanced email marketing.
- Full e-commerce platform.
- Advanced marketing marketplace.
- Large-scale marketing agent teams.
- Advanced multi-brand campaign automation.

## 26.3 Deployment Dependency

Website publishing requires an implemented
hosting and deployment service.

The desktop Marketing Centre must not claim
to provide live hosting before that service exists.

---

# 27. Acceptance Criteria

Marketing Centre V1 is acceptable when:

1. Users can access Marketing Centre through
   the Doku global shell.
2. Users can view marketing overview information.
3. Users can manage basic public business information.
4. Users can create marketing content records.
5. Users can create and manage campaigns.
6. Campaign approval is permission-controlled.
7. Users can schedule campaign activities.
8. Users can link Creative Studio projects.
9. Users can manage basic website information.
10. Website preview is available.
11. Website publishing reports actual deployment
    results.
12. Product and service catalogue information
    respects Inventory and pricing permissions.
13. Customer enquiries can be viewed and assigned.
14. Marketing Assistant uses authorised context.
15. Marketing reports identify their data sources.
16. External integrations use controlled credentials.
17. Customer communication preferences are respected.
18. Offline draft actions are clearly distinguished
    from completed external operations.
19. Important marketing activities are auditable.
20. The interface adapts to business roles and
    organisation structure.

---

# 28. Proposed UI and Architecture Decisions

These are proposals for formal review.

| ID | Proposed Decision |
|---|---|
| MUI-001 | Marketing Centre is a native Doku business capability. |
| MUI-002 | Marketing Centre manages business online presence. |
| MUI-003 | Doku Presence Studio is the guided website creation and management environment. |
| MUI-004 | Online presence remains optional for businesses. |
| MUI-005 | Businesses retain ownership and portability of website content and approved assets. |
| MUI-006 | Doku handles technical website operations through configured hosting services. |
| MUI-007 | Business owners retain control over content and publication decisions. |
| MUI-008 | Marketing Centre integrates with Creative Studio. |
| MUI-009 | Campaign management is a native Doku capability. |
| MUI-010 | Campaign expenditure requires configured financial authority. |
| MUI-011 | Marketing Intelligence uses authorised business data. |
| MUI-012 | Customer engagement respects communication permissions and consent. |
| MUI-013 | Product catalogue publishing integrates with Inventory Centre. |
| MUI-014 | Marketing tasks integrate with Operations Centre. |
| MUI-015 | Website hosting providers remain replaceable through integration contracts. |
| MUI-016 | Website publishing must report verified deployment status. |
| MUI-017 | Marketing automation follows Doku Authority and autonomy controls. |
| MUI-018 | Marketing analytics must distinguish evidence, estimates and attribution assumptions. |
| MUI-019 | Marketing panels support Doku Workspace Manager operations. |
| MUI-020 | Advanced advertising automation is deferred beyond initial V1. |

---

# 29. Final Design Position

Doku Marketing Centre should make marketing a
manageable part of everyday business operations.

A business owner should be able to establish
an online presence, publish business information,
create promotional materials, organise campaigns
and understand marketing performance without
needing to become a web developer or marketing
technician.

The most important design principle is the division
of responsibility:

- The business owns its identity and content.
- The business controls its marketing decisions.
- Doku provides the tools, intelligence and
  technical infrastructure.
- Doku Authority governs consequential actions.
- External providers supply optional services
  through controlled integrations.

**The defining principle:**

Doku Marketing Centre should help businesses
become visible, communicate with customers,
promote their products and services, and make
better marketing decisions while retaining control
of their own business identity and reputation.
```

## **Next document**

`DOKU_V1_CUSTOMER_CENTRE_UI_SPECIFICATION.md`

This will define customer profiles, customer relationships, customer history, enquiries, customer accounts, credit management interfaces, loyalty foundations, customer service and integration with POS, Orders, Marketing, Finance and Operations.