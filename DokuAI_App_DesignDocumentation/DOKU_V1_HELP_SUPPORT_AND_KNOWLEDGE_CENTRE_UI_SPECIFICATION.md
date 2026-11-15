Next document: **Doku V1 Help, Support & Knowledge Centre UI Specification**.

This will define how business owners, administrators and employees learn to use Doku, find answers, follow guided tutorials, troubleshoot problems and access technical support.

**Filename:** `DOKU_V1_HELP_SUPPORT_AND_KNOWLEDGE_CENTRE_UI_SPECIFICATION.md`

````
# Doku V1 — Help, Support & Knowledge Centre UI Specification

**Document ID:** DOKU-UI-HSKC-001  
**Product:** Doku  
**Company:** DokuAI  
**Version:** 1.0  
**Status:** Design Specification  
**Target Release:** Doku V1  
**Primary Platform:** Windows Desktop  
**UI Framework:** KivyMD  
**Backend:** Django + Django REST Framework  
**Architecture:** Local-first, API-driven, modular application architecture

---

# 1. Document Purpose

This document defines the user interface, workflows, functional requirements and implementation boundaries for the Doku V1 Help, Support & Knowledge Centre.

The centre provides a unified environment where users can:

- Learn how to use Doku.
- Search for answers.
- Browse help articles.
- Follow interactive tutorials.
- Access role-specific learning materials.
- Understand business workflows.
- Troubleshoot common problems.
- Access contextual help.
- Review frequently asked questions.
- Find technical guidance.
- Submit support requests.
- Track support cases.
- Access approved documentation.
- Review known issues and service notices.
- Learn about new Doku features.
- Access onboarding and training resources.

The centre must make Doku understandable to people with different levels of digital experience.

It must support users who are unfamiliar with business software as well as experienced administrators who need detailed technical information.

The Help, Support & Knowledge Centre is not simply a collection of articles. It is a guided learning and assistance environment integrated throughout Doku.

---

# 2. Product Objectives

## 2.1 Make Doku easy to learn

Users should be able to understand Doku's features without requiring extensive external training.

The system should explain workflows using practical, understandable language.

## 2.2 Reduce operational difficulties

Users should be able to resolve common problems without immediately requiring technical support.

## 2.3 Provide contextual assistance

Help should be available within the business function where the user is working.

For example:

- POS users receive assistance with sales, receipts and refunds.
- Inventory users receive assistance with stock management.
- Printing operators receive assistance with printing jobs and production.
- Finance users receive assistance with financial workflows.
- Administrators receive assistance with users, permissions and configuration.

## 2.4 Support continuous learning

Doku should provide structured learning resources that help users improve their understanding as they become more experienced.

## 2.5 Provide a clear support pathway

When a problem cannot be resolved through available help resources, users should have a clear method of requesting assistance.

## 2.6 Support different levels of technical knowledge

The interface should provide simple explanations by default while making advanced technical information available to authorised users.

---

# 3. Foundational Design Principles

## 3.1 Help must be accessible everywhere

Users should be able to access help from the global navigation system and relevant business components.

## 3.2 Context before generic instructions

Doku should prioritise assistance relevant to the user's current screen, task, role and business context.

## 3.3 Progressive learning

Users should receive information appropriate to their current experience level.

## 3.4 Guided rather than overwhelming

Tutorials should divide complex processes into understandable steps.

## 3.5 User-controlled learning

Users should be able to pause, resume, skip or repeat tutorials where appropriate.

## 3.6 Human support remains important

AI assistance should not replace access to human support when a problem requires human judgement or technical intervention.

## 3.7 Accurate and version-aware information

Help articles must identify which Doku versions and features they apply to.

## 3.8 Privacy and security

Support processes must not expose private business information unnecessarily.

## 3.9 Accessibility and localisation

Help content should support accessible presentation and future localisation into additional languages.

---

# 4. Relationship With Other Doku Environments

The Help, Support & Knowledge Centre integrates with:

| Doku Environment | Relationship |
|---|---|
| Onboarding Centre | First-time learning and setup guidance |
| Doku Intelligence & AI Assistant | Conversational explanations and help |
| Notification & Activity Centre | Support updates and learning reminders |
| User Account & Personal Settings | Learning and accessibility preferences |
| Administration & Workforce Centre | Employee training and role-specific guidance |
| Security Centre | Security guidance and incident reporting |
| System Guardian & Device Manager | Device and technical troubleshooting |
| Backup & Recovery Centre | Backup and recovery documentation |
| Operations Centre | Operational workflow guidance |
| Creative Studio | Creative tutorials and production guidance |
| Printing Centre | Printing and document production help |
| POS Terminal | Sales and transaction assistance |
| Inventory Centre | Inventory and stock management guidance |
| Finance Centre | Financial workflow assistance |
| Procurement Centre | Purchasing and supplier guidance |
| Customer Centre | Customer management guidance |
| Agent Studio | Agent configuration and operational guidance |
| Business Intelligence Centre | Reporting and analytics guidance |
| Doku Trust Service | Protected support and audit references |

---

# 5. Main Centre Overview

## 5.1 Main screen

```text
┌──────────────────────────────────────────────────────────────┐
│ DOKU HELP, SUPPORT & KNOWLEDGE CENTRE                       │
│                                                              │
│ Learn Doku. Find answers. Get the help you need.            │
│                                                              │
│ [Search Help and Documentation...]                          │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ QUICK ACCESS                                                 │
│                                                              │
│ Getting Started     Tutorials       Troubleshooting          │
│ Knowledge Base     Contact Support  My Support Requests      │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ CONTINUE LEARNING                                            │
│                                                              │
│ Your Learning Progress                                       │
│                                                              │
│ Current Tutorial: Managing Your Inventory                    │
│ Progress: 4 of 7 steps                                       │
│                                                              │
│ [Continue Tutorial]                                          │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ POPULAR HELP TOPICS                                          │
│                                                              │
│ • How to record a sale                                        │
│ • How to receive new stock                                    │
│ • How to create a printing job                                │
│ • How to process a refund                                     │
│ • How to back up business information                         │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ DOKU LEARNING                                                │
│                                                              │
│ Beginner Guides    Feature Tutorials    Advanced Guides      │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ SUPPORT STATUS                                               │
│                                                              │
│ My Open Requests: 1                                          │
│ Latest Support Update: Available                             │
│                                                              │
└──────────────────────────────────────────────────────────────┘
````

The screen should adapt to the user's role, enabled modules, learning progress and support permissions.

## **5.2 Main screen regions**

1. Centre header.
2. Global help search.
3. Quick access shortcuts.
4. Continue learning.
5. Popular help topics.
6. Learning categories.
7. Recent articles.
8. Support request overview.
9. System notices.
10. Recommended learning resources.

# **6. Global Help Search**

Search is one of the most important capabilities.

## **6.1 Search requirements**

Users should be able to search:

- Help articles.
- Tutorials.
- Frequently asked questions.
- Troubleshooting guides.
- Product documentation.
- Feature explanations.
- Training materials.
- Approved technical references.
- Known issues.
- Release notes.

## **6.2 Natural-language search**

Users should not need to know exact technical terminology.

Examples:

- "How do I sell something?"
- "I entered the wrong stock quantity."
- "My printer is not working."
- "How do I find a customer's debt?"
- "How can I recover deleted information?"
- "Why is my backup failing?"
- "How do I give an employee access to POS?"

Doku should interpret the question and identify relevant help resources.

## **6.3 Search results**

Each result should display:

- Article title.
- Short description.
- Content category.
- Applicable Doku version.
- Difficulty level.
- Estimated reading time where available.
- Last review date.
- Content type.

## **6.4 Search filters**

Users should be able to filter by:

- Category.
- Business function.
- User role.
- Content type.
- Experience level.
- Doku version.
- Language.

## **6.5 Search ranking**

Results should consider:

- Relevance to the question.
- Current screen context.
- User role.
- Enabled business modules.
- Article quality.
- Version compatibility.
- Recent content review.

## **6.6 Search fallback**

When no exact answer is found, Doku should:

1. Show related results.
2. Suggest alternative search terms.
3. Offer relevant troubleshooting resources.
4. Offer conversational assistance.
5. Provide a support request pathway.

The system must not invent a help article or pretend that unsupported functionality exists.

# **7. Knowledge Base**

The Knowledge Base is the central collection of approved Doku help content.

## **7.1 Content categories**

Recommended categories:

| Category              | Description                             |
| --------------------- | --------------------------------------- |
| Getting Started       | First-time Doku guidance                |
| Business Management   | General business operations             |
| Sales & POS           | Sales and transaction workflows         |
| Inventory             | Stock and product management            |
| Finance               | Financial management                    |
| Customers             | Customer records and relationships      |
| Procurement           | Supplier and purchasing workflows       |
| Printing              | Printing and production                 |
| Creative Studio       | Document and graphic design             |
| Administration        | Organisation and workforce              |
| Security              | Security and account protection         |
| Devices               | Printers, scanners and external devices |
| Backup & Recovery     | Backup and restoration                  |
| Business Intelligence | Reporting and analytics                 |
| AI & Automation       | Doku Assistant and automation           |
| System Management     | Installation and configuration          |
| Troubleshooting       | Diagnosing and resolving problems       |

Categories should adapt to the business profile and enabled modules.

## **7.2 Article types**

The Knowledge Base should support:

- Step-by-step guides.
- Feature explanations.
- Concept explanations.
- Frequently asked questions.
- Troubleshooting procedures.
- Reference documentation.
- Administrative procedures.
- Security guidance.
- Technical articles.
- Video tutorials where supported.
- Downloadable reference materials.

## **7.3 Article structure**

Recommended article structure:

```
ARTICLE TITLE

Short explanation of the feature or problem.

WHO THIS GUIDE IS FOR

Required role or permission, where applicable.

BEFORE YOU BEGIN

Prerequisites.

STEP-BY-STEP INSTRUCTIONS

1. First step.
2. Second step.
3. Third step.

EXPECTED RESULT

What should happen.

COMMON PROBLEMS

Known issues and solutions.

RELATED ARTICLES

Additional guidance.

VERSION INFORMATION

Applicable Doku versions.

LAST REVIEWED

Content review information.
```

Not every article requires every section.

## **7.4 Article presentation**

Articles should support:

- Readable typography.
- Images and diagrams.
- Screenshots.
- Numbered steps.
- Tables.
- Warnings.
- Tips.
- Code examples for technical users.
- Related article links.
- Print-friendly presentation.

## **7.5 Article feedback**

Users should be able to indicate:

- Helpful.
- Not helpful.
- Outdated.
- Incorrect.
- Missing information.

Feedback should be collected without requiring users to disclose sensitive business information.

# **8. Getting Started & Learning Centre**

The Learning Centre provides structured guidance for new and existing users.

## **8.1 Learning paths**

Recommended learning paths:

### **A. New Business Owner**

- Understanding Doku.
- Setting up a business profile.
- Configuring business information.
- Creating products and services.
- Setting up employees.
- Understanding POS.
- Reviewing business performance.
- Managing backups.

### **B. Cashier**

- Signing in.
- Understanding the POS screen.
- Finding products.
- Processing sales.
- Receiving payments.
- Issuing receipts.
- Handling authorised returns.
- Closing a shift.

### **C. Inventory Controller**

- Understanding the inventory dashboard.
- Creating products.
- Receiving stock.
- Adjusting stock.
- Recording damaged goods.
- Performing stocktakes.
- Reviewing reorder alerts.

### **D. Printing Operator**

- Receiving printing jobs.
- Recording customer details.
- Inspecting documents.
- Preparing quotations.
- Managing the production queue.
- Completing jobs.
- Processing collection and payment.

### **E. Finance Administrator**

- Understanding the Finance Centre.
- Recording income and expenses.
- Reviewing cashbook entries.
- Managing receivables.
- Managing payables.
- Reviewing reports.
- Performing reconciliation.

### **F. Business Administrator**

- Managing users.
- Assigning roles.
- Configuring permissions.
- Managing organisation information.
- Reviewing system activity.
- Managing business settings.

## **8.2 Learning path presentation**

Each learning path should display:

- Target role.
- Learning objectives.
- Required modules.
- Number of lessons.
- Estimated duration.
- Progress.
- Completion status.

## **8.3 Learning levels**

Suggested levels:

| Level        | Description                                         |
| ------------ | --------------------------------------------------- |
| Beginner     | Basic understanding and everyday tasks              |
| Intermediate | Regular workflows and operational management        |
| Advanced     | Administration, analysis and advanced configuration |
| Technical    | System administration and technical procedures      |

## **8.4 Learning progress**

Users should be able to:

- Start a learning path.
- Pause learning.
- Resume lessons.
- Repeat completed lessons.
- Review previous lessons.
- Track completion.

Progress should be associated with the appropriate user account.

## **8.5 Learning achievements**

Doku may provide learning completion records.

These should represent completion of Doku training materials, not professional qualifications or formal accreditation unless a recognised certification programme is separately established.

# **9. Interactive Tutorials & Guided Walkthroughs**

Interactive tutorials should teach users directly inside the Doku environment.

## **9.1 Tutorial experience**

A tutorial may highlight:

- A navigation item.
- A button.
- A data-entry field.
- A workflow stage.
- A configuration panel.
- A relevant dashboard.

## **9.2 Tutorial controls**

Users should be able to:

- Start.
- Pause.
- Resume.
- Continue.
- Go back.
- Skip a step.
- Exit.
- Restart.

## **9.3 Example: Recording a sale**

```
TUTORIAL: RECORDING YOUR FIRST SALE

Step 1 of 6

This is the POS Terminal.

The POS Terminal allows you to find products,
record sales and accept payments.

[Next] [Pause] [Exit]
```

The tutorial should then guide the user through the actual POS workflow.

## **9.4 Safe tutorial modes**

Some tutorials should use a demonstration environment rather than live business data.

Examples:

- Processing a sample sale.
- Creating a demonstration product.
- Practising a stock adjustment.
- Learning how to configure employee permissions.

A tutorial must not accidentally create real transactions or change production configuration.

## **9.5 Tutorial completion**

The system should record:

- Tutorial identifier.
- User.
- Completion status.
- Completion time.
- Version.
- Relevant learning path.

## **9.6 Contextual walkthroughs**

Users should be able to launch tutorials from relevant business screens.

For example:

A user in Inventory Centre may see:

"Learn how to receive stock."

This opens the relevant tutorial without requiring the user to navigate away manually.

# **10. Contextual Help**

Contextual help is available within Doku components.

## **10.1 Help access**

Potential access methods:

- Help icon in component title bar.
- Help option in component menu.
- Keyboard shortcut.
- Global command bar.
- Doku Assistant.
- Context menu.

## **10.2 Context information**

The system may use:

- Current component.
- Current screen.
- Current workflow.
- User role.
- Enabled business profile.
- Relevant error state.
- Doku version.

Only necessary context should be supplied to the help service.

## **10.3 Contextual examples**

| Current environment | Suggested help                 |
| ------------------- | ------------------------------ |
| POS Terminal        | How to record a sale           |
| Inventory Centre    | How to receive stock           |
| Finance Centre      | Understanding cashbook entries |
| Printing Centre     | How to inspect a customer file |
| Procurement Centre  | Creating a purchase order      |
| Security Centre     | Reviewing an access incident   |
| Backup Centre       | Verifying a backup             |
| Agent Studio        | Configuring an agent safely    |

## **10.4 Error-specific help**

When an error occurs, the user should have an option to:

- Understand the error.
- View troubleshooting instructions.
- Run a safe diagnostic.
- Contact support.

The help system must not expose restricted diagnostic information to unauthorised users.

# **11. Troubleshooting Centre**

The Troubleshooting Centre provides guided assistance for common operational and technical problems.

## **11.1 Problem categories**

- Login problems.
- Account access.
- Permission errors.
- POS problems.
- Inventory inconsistencies.
- Printing problems.
- Scanner problems.
- Document errors.
- Database availability.
- Backup failures.
- Synchronisation problems.
- Network connectivity.
- Application performance.
- Installation and updates.
- Device compatibility.

## **11.2 Guided troubleshooting workflow**

```
SELECT PROBLEM
      │
      ▼
DESCRIBE WHAT HAPPENED
      │
      ▼
IDENTIFY AFFECTED COMPONENT
      │
      ▼
RUN SAFE DIAGNOSTICS
      │
      ▼
REVIEW POSSIBLE CAUSES
      │
      ▼
FOLLOW RECOMMENDED STEPS
      │
      ▼
CHECK WHETHER RESOLVED
      │
      ├── YES ──> COMPLETE
      │
      └── NO ───> CREATE SUPPORT REQUEST
```

## **11.3 Troubleshooting guides**

Each guide should include:

- Problem description.
- Common causes.
- Required permissions.
- Safe diagnostic steps.
- Recommended solution.
- Expected outcome.
- Escalation instructions.

## **11.4 Safe diagnostics**

Diagnostics should be classified by risk.

| Diagnostic type | Example                           |
| --------------- | --------------------------------- |
| Read-only       | Check printer connection          |
| Low-risk        | Refresh service status            |
| Controlled      | Restart an approved local service |
| High-risk       | Repair or modify business data    |

High-risk operations require explicit authorisation and appropriate safeguards.

## **11.5 Diagnostic restrictions**

The troubleshooting interface must not:

- Expose credentials.
- Delete business data automatically.
- Modify financial records.
- Disable security controls without authority.
- Run arbitrary commands supplied through conversational input.
- Perform destructive repairs without approval.

# **12. Doku Support Centre**

The Support Centre provides a formal way to request assistance.

## **12.1 Support request categories**

- General product assistance.
- Account and access support.
- Installation support.
- Technical problem.
- Bug report.
- Performance issue.
- Data recovery assistance.
- Security concern.
- Feature request.
- Documentation correction.
- Billing or service enquiry where applicable.

## **12.2 Create support request**

The request form should capture:

- Request title.
- Category.
- Description.
- Affected Doku component.
- Severity.
- Relevant operation reference.
- Optional attachment.
- Contact preference.

The interface should use a concise form and avoid requesting information already available through authorised context.

## **12.3 Severity levels**

| Severity | Description                                                      |
| -------- | ---------------------------------------------------------------- |
| Low      | General question or minor inconvenience                          |
| Normal   | Feature or workflow issue with a workaround                      |
| High     | Important business function significantly affected               |
| Critical | Major business operation unavailable or serious security concern |

Severity classification should be based on impact, not simply the user's frustration.

## **12.4 Support request preview**

Before submission, show:

- Request summary.
- Included attachments.
- Included diagnostic information.
- Sensitive information warnings.
- Privacy notice.

## **12.5 Support request submission**

After submission, display:

- Support reference number.
- Submission time.
- Request category.
- Current status.
- Expected next step, if known.

Doku must not invent response-time commitments.

## **12.6 Support request history**

Users should be able to view requests they are authorised to access.

The history should display:

- Reference number.
- Title.
- Category.
- Date submitted.
- Status.
- Last update.
- Assigned support team where applicable.

## **12.7 Support statuses**

| Status        | Meaning                                       |
| ------------- | --------------------------------------------- |
| Draft         | Not submitted                                 |
| Submitted     | Successfully received                         |
| Open          | Awaiting support review                       |
| In Progress   | Support work underway                         |
| Awaiting User | Additional user information required          |
| Escalated     | Referred to another support level             |
| Resolved      | A proposed or completed solution is available |
| Closed        | Request closed                                |
| Reopened      | User or support process reopened the issue    |

## **12.8 Support communication**

The interface should provide a structured conversation history.

Each communication should identify:

- Author.
- Date and time.
- Message.
- Attachments.
- Visibility.

Internal support notes must remain hidden from customers unless explicitly marked for customer visibility.

# **13. Diagnostic Information & Support Bundles**

Technical support may require diagnostic information.

Doku should provide a controlled diagnostic collection mechanism.

## **13.1 Diagnostic categories**

Potential categories:

- Application version.
- Operating system information.
- Enabled modules.
- Relevant service health.
- Error references.
- Recent application logs.
- Device compatibility information.
- Relevant operation identifiers.
- Connection status.

## **13.2 Data minimisation**

Diagnostic bundles must exclude by default:

- Passwords.
- Authentication tokens.
- Encryption keys.
- Private keys.
- Unnecessary customer records.
- Financial transaction contents.
- Unrelated business documents.
- Private employee information.

## **13.3 User review**

Before submission, users should be able to review the diagnostic bundle summary.

The system should explain what will be shared.

## **13.4 Support access**

Support personnel should receive only the information necessary for the request.

Remote access to a business installation must require explicit authorisation and appropriate technical controls.

There must be no hidden remote access or covert support sessions.

# **14. Frequently Asked Questions**

The FAQ section should provide concise answers to common questions.

## **14.1 FAQ categories**

- Getting started.
- Accounts and users.
- POS and sales.
- Inventory.
- Finance.
- Printing.
- Customers.
- Procurement.
- Business administration.
- Security.
- Backups.
- Devices.
- AI features.
- Installation.
- Updates.

## **14.2 FAQ presentation**

Each question should provide:

- Direct answer.
- Relevant instructions.
- Related articles.
- Applicable version.

## **14.3 FAQ quality**

FAQs should be reviewed for:

- Accuracy.
- Relevance.
- Duplicate content.
- Version compatibility.
- User feedback.

AI-generated FAQ suggestions must be reviewed before publication as official guidance.

# **15. Documentation & Reference Library**

This section provides approved documentation for different audiences.

## **15.1 Documentation audiences**

### **Business users**

- Everyday operation guides.
- Workflow references.
- User instructions.
- Business feature explanations.

### **Business administrators**

- Organisation configuration.
- User and role management.
- Business settings.
- Security and backup procedures.

### **Technical administrators**

- Installation guides.
- Diagnostics.
- Deployment.
- Integration configuration.
- System maintenance.

### **Developers**

- Component SDK.
- API references.
- Component development.
- Extension guidelines.
- Integration examples.

Developer documentation may link to the separate Doku Developer Documentation environment where available.

## **15.2 Documentation metadata**

Each document should include:

- Title.
- Document identifier.
- Version.
- Audience.
- Applicable Doku version.
- Publication date.
- Review date.
- Content owner.
- Approval status.

## **15.3 Documentation versioning**

Documentation must be version-aware.

Users should not unknowingly follow instructions for a feature that has changed or been removed in their installed version.

# **16. Known Issues & Service Notices**

The centre should provide an area for known issues and relevant service notices.

## **16.1 Known issue categories**

- Application defects.
- Component-specific issues.
- Device compatibility.
- Performance limitations.
- Integration outages.
- Security advisories.
- Update problems.

## **16.2 Issue presentation**

Each issue should display:

- Title.
- Description.
- Affected version.
- Affected component.
- Severity.
- Known workaround.
- Current status.
- Last updated.

## **16.3 Service notices**

Where applicable, display:

- Planned maintenance.
- Provider outages.
- Known integration disruptions.
- Security maintenance.
- Update availability.

Local-only Doku installations must continue to provide relevant local help even when remote services are unavailable.

## **16.4 Notice accuracy**

Doku must distinguish:

- Confirmed issue.
- Suspected issue.
- Under investigation.
- Resolved issue.

Unverified speculation must not be presented as an official incident.

# **17. What's New & Feature Learning**

The centre should help users discover changes and new capabilities.

## **17.1 What's New section**

Potential content:

- New features.
- Improvements.
- Workflow changes.
- Security improvements.
- Bug fixes.
- New integrations.
- Updated learning materials.

## **17.2 Version compatibility**

What's New content should be matched to the installed Doku version.

## **17.3 Feature walkthroughs**

New features may include guided introductions.

Users should be able to:

- View an introduction.
- Open a tutorial.
- Read documentation.
- Dismiss the introduction.
- Revisit it later.

## **17.4 User control**

Feature announcements must not obstruct critical business workflows.

Users should be able to manage non-essential announcements through their notification preferences.

# **18. Learning Management & Workforce Integration**

Doku should connect learning resources with the Administration & Workforce Centre.

## **18.1 Training assignments**

Authorised managers may assign training materials to employees.

Examples:

- POS training.
- Inventory training.
- Printing procedures.
- Security awareness.
- Customer service.
- Financial workflow training.

## **18.2 Assignment information**

Training assignments may include:

- Employee.
- Learning path.
- Required lessons.
- Due date.
- Assignment authority.
- Completion status.

## **18.3 Completion tracking**

Managers with appropriate authority may view:

- Assigned training.
- Started training.
- Completed training.
- Overdue training.
- Learning progress.

## **18.4 Privacy safeguards**

Training progress must be used transparently and proportionately.

Doku must not silently convert ordinary tutorial activity into employee performance scoring.

## **18.5 Training records**

Where appropriate, the system may retain completion records for operational training.

Retention must follow the business's data governance policy.

# **19. AI-Powered Help & Knowledge Assistance**

Doku Assistant should be integrated with the Knowledge Centre.

## **19.1 AI help capabilities**

Doku Assistant may:

- Explain features.
- Answer questions using approved documentation.
- Summarise help articles.
- Recommend tutorials.
- Explain error messages.
- Guide users through workflows.
- Identify relevant troubleshooting procedures.
- Help prepare support requests.
- Explain technical terminology.

## **19.2 Grounded answers**

Answers should be based on:

- Approved Doku documentation.
- Current feature definitions.
- Supported workflows.
- Applicable version information.
- Authorised contextual information.

## **19.3 Source references**

Where possible, AI answers should identify the supporting article or documentation reference.

Users should be able to open the source directly.

## **19.4 Uncertainty handling**

When the Assistant cannot establish an accurate answer, it should say so and offer a suitable next step.

It must not invent product features, settings or troubleshooting procedures.

## **19.5 AI action boundaries**

The Assistant may guide a user through an operation.

It must not independently perform consequential administrative or business actions merely because the user asked a general help question.

Existing identity, authority, approval and workflow controls remain in force.

## **19.6 Privacy**

The AI help service should receive only the context needed to answer the question.

Private customer business data must not be sent to Doku Prime without an explicitly authorised and privacy-compliant data flow.

# **20. Knowledge Content Management**

The Knowledge Centre requires an administrative content-management environment.

## **20.1 Content management capabilities**

Authorised content administrators should be able to:

- Create articles.
- Edit articles.
- Organise categories.
- Manage tags.
- Attach media.
- Create tutorials.
- Publish FAQs.
- Manage documentation versions.
- Review feedback.
- Retire obsolete content.

## **20.2 Content lifecycle**

Recommended lifecycle:

```
DRAFT
  │
  ▼
UNDER REVIEW
  │
  ▼
APPROVED
  │
  ▼
PUBLISHED
  │
  ▼
REVIEW DUE
  │
  ├──> UPDATED
  │
  └──> RETIRED
```

## **20.3 Approval controls**

Official guidance should require appropriate review before publication.

Technical, security and recovery instructions should receive additional review from appropriately qualified personnel.

## **20.4 Content ownership**

Each article should have an identifiable content owner.

The owner is responsible for reviewing accuracy and version compatibility.

## **20.5 Content analytics**

Authorised administrators may review:

- Article views.
- Search terms.
- Search failures.
- Article usefulness feedback.
- Tutorial completion.
- Frequently reported problems.
- Content review status.

Analytics must be designed with privacy safeguards.

# **21. Notifications & Activity Integration**

The centre should integrate with Doku notifications.

Potential events:

- Support request submitted.
- Support request updated.
- Support team requested more information.
- Support request resolved.
- Assigned training available.
- Training due.
- Training completed.
- New security guidance published.
- Important documentation updated.
- Relevant service notice published.

Users should be able to manage non-critical learning notifications.

Critical security notices should follow the Security Centre's notification policy.

# **22. Offline Behaviour**

Doku must provide useful help when internet access is unavailable.

## **22.1 Offline capabilities**

Where content has been installed or cached:

- Search local help articles.
- Read approved documentation.
- Access downloaded tutorials.
- View troubleshooting guides.
- Review previously downloaded reference materials.
- Continue supported offline learning.

## **22.2 Online-dependent capabilities**

The following may require connectivity:

- Remote support request submission.
- Remote support communication.
- Online documentation updates.
- Remote video content.
- External provider status.
- Cloud-hosted knowledge content.

## **22.3 Offline support requests**

Users may be able to prepare a support request while offline.

The request should remain clearly marked as a local draft until successfully submitted.

## **22.4 Content synchronisation**

The system should manage:

- Content versions.
- Download status.
- Update timestamps.
- Offline availability.
- Retired content.
- Synchronisation failures.

Outdated technical or security instructions should be clearly identified.

# **23. Security & Permissions**

## **23.1 User permissions**

Access should distinguish:

- View help.
- Access technical documentation.
- Create support requests.
- View personal support requests.
- View organisation support requests.
- Assign training.
- View training records.
- Manage knowledge content.
- Publish official documentation.
- Manage support operations.

## **23.2 Support case visibility**

Support cases should follow organisation and user access boundaries.

A user should not automatically see another employee's support requests.

## **23.3 Content administration**

Only authorised content administrators should publish or modify official guidance.

## **23.4 Security-sensitive documentation**

Some documentation may require elevated permissions.

Examples:

- Security administration.
- Encryption key recovery.
- Advanced installation repair.
- Organisation-level recovery procedures.

The system should not expose privileged technical procedures to users who lack the appropriate authority.

## **23.5 Audit**

Important events should be recorded:

- Support request creation.
- Support request access where sensitive.
- Support case assignment.
- Support case status change.
- Training assignment.
- Training administration.
- Knowledge article publication.
- Article retirement.
- Administrative content changes.

# **24. UI Component Design**

The centre should use the Doku V1 shared design system.

## **24.1 Main components**

| Component                  | Purpose                        |
| -------------------------- | ------------------------------ |
| Help Search                | Searches help content          |
| Knowledge Category Browser | Browses help categories        |
| Article Viewer             | Displays documentation         |
| Related Articles Panel     | Recommends relevant content    |
| Learning Path Browser      | Displays training paths        |
| Learning Progress Panel    | Displays learning status       |
| Tutorial Player            | Runs guided walkthroughs       |
| Contextual Help Panel      | Displays screen-specific help  |
| Troubleshooting Wizard     | Guides problem diagnosis       |
| FAQ Browser                | Displays common questions      |
| Support Request Form       | Creates support cases          |
| Support Case Viewer        | Displays request details       |
| Support Conversation Panel | Displays support messages      |
| Diagnostic Review Panel    | Reviews diagnostic information |
| Known Issues Panel         | Displays documented issues     |
| Service Notices Panel      | Displays service announcements |
| What's New Panel           | Displays feature updates       |
| Knowledge Content Editor   | Manages official content       |
| Training Assignment Panel  | Assigns learning materials     |

## **24.2 Workspace behaviour**

The Knowledge Centre should support:

- Docked view.
- Floating view.
- Detached view.
- Resizable panels.
- Multiple monitors.
- Saved workspace layouts.

Users should be able to read an article alongside the business component it explains.

## **24.3 Reading experience**

The article viewer should support:

- Adjustable text size.
- Comfortable line length.
- Clear headings.
- Table of contents.
- Search within article.
- Keyboard navigation.
- Print-friendly layout.

# **25. KivyMD Implementation Requirements**

## **25.1 Architectural separation**

The KivyMD application provides the user interface.

The Django backend remains authoritative for:

- Content management.
- Publication workflows.
- Support cases.
- Learning records.
- Permissions.
- Version compatibility.
- Search services.
- Audit records.

## **25.2 Suggested architecture**

```
Doku Desktop Application
│
├── Help, Support & Knowledge Centre
│   ├── Help Overview
│   ├── Global Help Search
│   ├── Knowledge Base
│   ├── Article Viewer
│   ├── Learning Centre
│   ├── Learning Paths
│   ├── Interactive Tutorials
│   ├── Contextual Help
│   ├── Troubleshooting
│   ├── FAQ
│   ├── Support Centre
│   ├── Support Requests
│   ├── Diagnostic Review
│   ├── Known Issues
│   ├── What's New
│   └── Content Administration
│
├── Presentation Layer
│   ├── View Models
│   ├── Search State
│   ├── Article State
│   ├── Tutorial State
│   ├── Learning State
│   └── Support Case State
│
├── API Client Layer
│   ├── Knowledge API Client
│   ├── Search API Client
│   ├── Learning API Client
│   ├── Tutorial API Client
│   ├── Support API Client
│   ├── Diagnostics API Client
│   └── Content Management API Client
│
└── Local Django Backend
    ├── Knowledge Service
    ├── Search Service
    ├── Learning Service
    ├── Tutorial Service
    ├── Support Case Service
    ├── Diagnostic Collection Service
    ├── Content Management Service
    ├── Authority Integration
    └── Audit Integration
```

## **25.3 API endpoint proposals**

These endpoint groups are proposed and must be reconciled with the existing Doku V1 API specification.

```
/api/v1/help/search/
/api/v1/help/categories/
/api/v1/help/articles/
/api/v1/help/articles/{id}/
/api/v1/help/articles/{id}/feedback/

/api/v1/learning/paths/
/api/v1/learning/paths/{id}/
/api/v1/learning/progress/
/api/v1/learning/assignments/
/api/v1/learning/completions/

/api/v1/tutorials/
/api/v1/tutorials/{id}/
/api/v1/tutorial-progress/

/api/v1/troubleshooting/
/api/v1/troubleshooting/{id}/
/api/v1/diagnostics/
/api/v1/diagnostics/{id}/

/api/v1/support/requests/
/api/v1/support/requests/{id}/
/api/v1/support/requests/{id}/messages/
/api/v1/support/requests/{id}/attachments/

/api/v1/help/known-issues/
/api/v1/help/service-notices/
/api/v1/help/whats-new/

/api/v1/knowledge-admin/articles/
/api/v1/knowledge-admin/articles/{id}/
/api/v1/knowledge-admin/articles/{id}/review/
/api/v1/knowledge-admin/articles/{id}/publish/
```

These are planning proposals, not approved API contracts.

## **25.4 Background operations**

Potential background operations include:

- Knowledge content synchronisation.
- Search indexing.
- Tutorial media downloads.
- Diagnostic bundle preparation.
- Support attachment processing.
- Learning progress synchronisation.

The UI should display persistent operation status where relevant.

# **26. Suggested Data Concepts**

These are logical concepts, not a final database schema.

| Concept            | Purpose                                    |
| ------------------ | ------------------------------------------ |
| KnowledgeArticle   | Represents an approved help article        |
| KnowledgeCategory  | Organises help content                     |
| KnowledgeTag       | Supports content discovery                 |
| KnowledgeVersion   | Tracks article revisions                   |
| ArticleFeedback    | Records usefulness feedback                |
| LearningPath       | Defines structured training                |
| LearningLesson     | Represents an individual lesson            |
| LearningProgress   | Tracks user learning                       |
| LearningAssignment | Records assigned training                  |
| Tutorial           | Defines an interactive walkthrough         |
| TutorialStep       | Defines a tutorial step                    |
| TutorialProgress   | Tracks tutorial completion                 |
| SupportRequest     | Represents a support case                  |
| SupportMessage     | Records case communication                 |
| SupportAttachment  | References support files                   |
| DiagnosticBundle   | Represents approved diagnostic information |
| KnownIssue         | Records documented product issues          |
| ServiceNotice      | Represents a service announcement          |
| ContentReview      | Records content review and approval        |
| SupportAssignment  | Records support ownership                  |

## **26.1 Data integrity requirements**

- Published articles must have a version.
- Article revisions must be traceable.
- Learning progress must identify the relevant content version.
- Support requests must have unique references.
- Support messages must preserve their author and timestamp.
- Attachments must follow security scanning and access controls.
- Diagnostic bundles must have defined data scope.
- Content publication must be auditable.

# **27. Performance & Reliability**

## **27.1 Search performance**

Search should return useful results quickly.

The implementation should support:

- Indexed content.
- Search result pagination.
- Relevant filtering.
- Local search.
- Incremental index updates.

## **27.2 Content performance**

Large articles and media should load efficiently.

Images and videos should not unnecessarily block the main interface.

## **27.3 Tutorial reliability**

Tutorial progress should survive application restarts where supported.

Tutorials should detect when the relevant UI component or feature is unavailable.

## **27.4 Support reliability**

Support requests should not be reported as submitted until the backend confirms successful submission.

Drafts should remain recoverable when submission fails.

## **27.5 Error handling**

The centre should provide clear messages when:

- Search is unavailable.
- Content cannot be downloaded.
- An article is incompatible with the installed version.
- A tutorial cannot start.
- A support request cannot be submitted.
- An attachment fails processing.

# **28. Accessibility & Localisation**

The centre must follow Doku's accessibility and localisation specifications.

Requirements include:

- Keyboard navigation.
- Screen-reader-compatible controls.
- Adjustable text size.
- Clear heading hierarchy.
- High-contrast support.
- Accessible diagrams and images.
- Captions or transcripts for supported videos.
- Localised dates and times.
- Plain-language explanations.

## **28.1 Future localisation**

The content architecture should support:

- English.
- Tok Pisin.
- Additional languages as Doku expands.

Translations should be versioned and reviewed.

Machine-generated translations must not automatically replace approved official guidance without appropriate review.

# **29. V1 Scope Definition**

V1 should focus on a useful offline-capable help environment and a basic support pathway.

## **29.1 V1 required capabilities**

| Capability                       | Priority |
| -------------------------------- | -------- |
| Help Centre overview             | Required |
| Help search                      | Required |
| Knowledge Base                   | Required |
| Article viewer                   | Required |
| Getting Started guides           | Required |
| Role-specific basic guides       | Required |
| Contextual help access           | Required |
| Frequently Asked Questions       | Required |
| Basic troubleshooting            | Required |
| Offline help content             | Required |
| Doku version-aware content       | Required |
| Support request creation         | Required |
| Support request history          | Required |
| Support request status           | Required |
| Basic diagnostic review          | Required |
| Security and privacy controls    | Required |
| Knowledge content administration | Required |
| Content versioning               | Required |
| Basic learning progress          | Required |

## **29.2 V1 basic capabilities**

| Capability                      | Priority |
| ------------------------------- | -------- |
| Interactive tutorials           | Basic    |
| Learning paths                  | Basic    |
| Training assignments            | Basic    |
| Known issues                    | Basic    |
| What's New                      | Basic    |
| Support attachments             | Basic    |
| Diagnostic bundle generation    | Basic    |
| Article feedback                | Basic    |
| Related article recommendations | Basic    |

## **29.3 Deferred capabilities**

- Advanced video-based learning platform.
- Formal Doku certification programme.
- Advanced support agent console.
- Automated remote support sessions.
- AI-generated personalised training programmes.
- Advanced multilingual content generation.
- External developer knowledge marketplace.
- Public community forum.
- Advanced support analytics.

The V1 architecture should preserve integration points for these capabilities without delaying the initial release.

# **30. Acceptance Criteria**

## **30.1 Help and search**

- Users can access the Help Centre.
- Users can search approved help content.
- Search results identify relevant articles.
- Users can browse help categories.
- Articles display applicable version information.
- Users can access contextual help.

## **30.2 Learning**

- Users can access getting-started materials.
- Users can view role-specific guides.
- Basic learning progress is recorded.
- Users can resume supported learning paths.
- Tutorials do not unintentionally modify live business records.

## **30.3 Troubleshooting**

- Users can find common troubleshooting guides.
- Diagnostics are permission-controlled.
- Destructive operations are not performed without approval.
- Troubleshooting results can be reviewed.
- Unresolved problems can be escalated.

## **30.4 Support**

- Users can create support requests.
- Requests receive unique references.
- Users can review their authorised requests.
- Support status is visible.
- Support communication is recorded.
- Drafts survive supported submission failures.

## **30.5 Security and privacy**

- Support access follows organisation permissions.
- Diagnostic bundles exclude secrets.
- Users can review information before submission.
- Official documentation publication is controlled.
- Sensitive technical documentation is permission-controlled.
- Important content and support actions are auditable.

## **30.6 Offline behaviour**

- Cached help content is accessible offline.
- Offline support requests remain clearly marked as drafts.
- Content synchronisation status is visible.
- Version compatibility warnings are displayed.

# **31. Proposed Design Decisions Register**

The following decisions are proposals introduced by this specification.

| ID       | Proposed decision                             | Recommendation       |
| -------- | --------------------------------------------- | -------------------- |
| HSKC-001 | Dedicated Help, Support & Knowledge Centre    | Adopt                |
| HSKC-002 | Global help search                            | Adopt                |
| HSKC-003 | Contextual help throughout Doku               | Adopt                |
| HSKC-004 | Role-specific learning paths                  | Adopt                |
| HSKC-005 | Interactive guided tutorials                  | Adopt                |
| HSKC-006 | Dedicated troubleshooting environment         | Adopt                |
| HSKC-007 | Integrated support request management         | Adopt                |
| HSKC-008 | Controlled diagnostic bundles                 | Adopt                |
| HSKC-009 | Version-aware documentation                   | Adopt                |
| HSKC-010 | Offline help content                          | Adopt                |
| HSKC-011 | Knowledge content review and approval         | Adopt                |
| HSKC-012 | Learning progress tracking                    | Adopt                |
| HSKC-013 | Workforce training integration                | Adopt                |
| HSKC-014 | Known issues and service notices              | Adopt                |
| HSKC-015 | AI-assisted knowledge search                  | Adopt                |
| HSKC-016 | AI answers grounded in approved documentation | Adopt                |
| HSKC-017 | Support privacy and data minimisation         | Adopt                |
| HSKC-018 | Public community support forum                | Future consideration |
| HSKC-019 | Formal Doku certification                     | Future consideration |
| HSKC-020 | Advanced remote support environment           | Future consideration |

# **32. Final Design Position**

The Help, Support & Knowledge Centre is an essential part of making Doku accessible to businesses and their employees.

Doku should not assume that every user understands software, accounting, inventory management, printing workflows or system administration.

Instead, Doku should help users learn while they work.

The centre brings together:

- Help documentation.
- Knowledge search.
- Guided tutorials.
- Role-specific learning.
- Troubleshooting.
- Support requests.
- Diagnostic assistance.
- Product documentation.
- Known issues.
- Service notices.
- AI-assisted explanations.

It should provide a consistent assistance experience across the entire Doku environment.

The most important design principles are:

1. Help should be available wherever users need it.
2. Instructions should be understandable and practical.
3. Learning should be integrated into everyday workflows.
4. Troubleshooting should be safe and transparent.
5. Human support should remain accessible.
6. Documentation should remain accurate and version-aware.
7. Private business information must remain protected.
8. Users should be able to learn at their own pace.

**Final design principle: Doku should not merely provide tools for running a business; it should help people understand how to use those tools confidently and effectively.**

**End of Document**

```
```