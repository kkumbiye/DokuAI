Next is the **Doku V1 Help, Support & Feedback Centre UI Specification**. This will define how users learn Doku, find answers, follow guided instructions, troubleshoot problems, contact support and submit feedback—all within the application.

**Filename:** `DOKU_V1_HELP_SUPPORT_AND_FEEDBACK_CENTRE_UI_SPECIFICATION.md`

````
# Doku V1 — Help, Support & Feedback Centre UI Specification

**Document ID:** DOKU-UI-HSF-001  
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

This document defines the user interface and functional requirements for the Doku V1 Help, Support & Feedback Centre.

The Help, Support & Feedback Centre provides a unified environment where users can:

- Learn how to use Doku.
- Search for help and documentation.
- Access contextual assistance.
- Follow step-by-step tutorials.
- Understand application features.
- Troubleshoot common problems.
- Find answers to frequently asked questions.
- Contact DokuAI support.
- Submit support requests.
- Track support request progress.
- Submit feedback and suggestions.
- Report software defects.
- Access relevant training materials.
- Provide information that helps improve Doku.

The centre must be integrated into the Doku environment rather than functioning as a disconnected external help website.

The intended experience is that a user can ask for help from wherever they are working and receive assistance relevant to their current task, role, permissions and application context.

# 2. Product Objectives

The Help, Support & Feedback Centre has six primary objectives.

## 2.1 Make Doku easy to learn

Users should be able to understand Doku without requiring advanced technical knowledge.

The help environment must explain unfamiliar concepts in straightforward language.

## 2.2 Reduce operational difficulties

Users should be able to resolve common problems without unnecessarily contacting support.

## 2.3 Provide accessible support

When self-service assistance is insufficient, users should have a clear route to DokuAI support.

## 2.4 Improve user confidence

Doku should explain what is happening, why something happened and what the user can do next.

## 2.5 Collect useful feedback

Users should be able to report problems, suggest improvements and share their experience.

## 2.6 Support continuous product improvement

Feedback, support trends and recurring difficulties should help DokuAI identify usability problems, product defects and opportunities for improvement.

---

# 3. Foundational Design Principles

## 3.1 Help should be available everywhere

Users should not have to leave their current workspace to find assistance.

Help access should be available through:

- Global navigation.
- Global Command Bar.
- Doku Assistant.
- Contextual help icons.
- Error messages.
- Relevant empty states.
- Application Settings.
- Component-specific help actions.

## 3.2 Context-aware assistance

Help should consider the user's current context.

For example, a user working in the Printing Centre who opens Help should initially receive printing-related guidance.

Relevant context may include:

- Current application component.
- Current screen.
- Current workflow.
- User role.
- Available permissions.
- Current operation.
- Relevant error state.
- Application version.

Context should improve relevance without exposing information the user is not authorised to access.

## 3.3 Human-readable explanations

Technical information should be translated into understandable explanations.

For example:

Technical message:

`Database connection refused`

User-facing explanation:

"Doku cannot currently communicate with its local database. Some business functions may be unavailable. Check that the local Doku service is running."

Advanced diagnostic details may be available separately.

## 3.4 Self-service before escalation

Where appropriate, Doku should help users resolve straightforward issues before creating support requests.

However, users must always have a clear route to human support.

## 3.5 No false support promises

Doku must accurately communicate:

- Whether support is available.
- Whether a request was submitted successfully.
- Whether a response is expected.
- Whether an issue is being investigated.
- Whether the issue has been resolved.

The interface must not invent response times or claim that a support agent has reviewed a request when this has not happened.

## 3.6 Privacy and data protection

Support requests may contain sensitive business information.

Doku must:

- Explain what information is being submitted.
- Allow users to review diagnostic attachments.
- Avoid automatically attaching unnecessary business records.
- Mask credentials and secrets.
- Respect business data ownership.
- Enforce support access restrictions.
- Record authorised support access where appropriate.

---

# 4. Relationship With Existing Doku Environments

The Help, Support & Feedback Centre integrates with several existing Doku environments.

| Environment | Relationship |
|---|---|
| Doku Assistant | Conversational help and contextual explanations |
| Notification & Activity Centre | Support notifications and task updates |
| Application Settings | Help with configuration and system administration |
| System Guardian | Device and file troubleshooting guidance |
| Security Centre | Security-related help and incident escalation |
| Customer Centre | Customer-facing business assistance remains separate |
| Agent Studio | Future support-oriented AI agents |
| Administration & Workforce Centre | Staff training and internal help |
| Workspace Manager | Help with workspace layouts and component management |
| Creative Studio | Contextual creative and document-production guidance |
| Printing Centre | Printing, scanning and job-management guidance |
| Customer Support & Service Operations | Authoritative support processes and operations |

The Help Centre provides the user interface for help and support. It does not replace the underlying support service architecture.

---

# 5. Main Help Centre Interface

## 5.1 Main screen layout

The Help Centre should provide a simple starting point with prominent search and clear navigation.

Proposed layout:

```text
┌──────────────────────────────────────────────────────────────┐
│ DOKU HELP CENTRE                                              │
│                                                              │
│ How can we help you today?                                   │
│                                                              │
│ [ Search help articles, guides and tutorials............. ] │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ QUICK ACCESS                                                 │
│                                                              │
│ [Getting Started] [How-to Guides] [Troubleshooting]          │
│ [Video Tutorials] [FAQs] [Contact Support]                   │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ LEARN DOKU                                                   │
│                                                              │
│ Getting Started                                              │
│ Learn the Doku interface and essential workflows.            │
│                                                              │
│ Business Operations                                          │
│ Learn how to manage daily business activities.               │
│                                                              │
│ Creative & Printing                                          │
│ Learn document production and printing workflows.           │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ RECOMMENDED FOR YOU                                          │
│                                                              │
│ • Understanding your Doku workspace                          │
│ • Managing products and stock                                │
│ • Creating your first printing job                           │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ NEED MORE HELP?                                              │
│                                                              │
│ [Contact Support] [Report a Problem] [Send Feedback]         │
│                                                              │
└──────────────────────────────────────────────────────────────┘
````

## **5.2 Main screen regions**

1. Help Centre header.
2. Global help search.
3. Quick access navigation.
4. Learning categories.
5. Recommended help content.
6. Recently viewed articles.
7. Contextual assistance.
8. Support access.
9. Feedback access.

## **5.3 Personalised help content**

Recommended content may be influenced by:

- User role.
- Business profile.
- Installed modules.
- User's current workspace.
- Previously viewed articles.
- Available training content.
- Common difficulties in the current workflow.

Personalisation must not restrict access to general documentation.

# **6. Help Search**

Search is the primary discovery mechanism for help content.

## **6.1 Search requirements**

Users should be able to search using:

- Exact words.
- Natural-language questions.
- Feature names.
- Error messages.
- Workflow descriptions.
- Common expressions.

Examples:

- "How do I add a new product?"
- "How can I print a customer's document?"
- "Why is my printer not responding?"
- "How do I create an employee account?"
- "How do I restore a backup?"
- "Where can I view daily sales?"
- "How do I change my password?"

## **6.2 Search result categories**

Search results should be grouped into:

| Category          | Content                             |
| ----------------- | ----------------------------------- |
| Help Articles     | Explanations and reference material |
| How-to Guides     | Step-by-step instructions           |
| Tutorials         | Structured learning activities      |
| Troubleshooting   | Problem-solving instructions        |
| FAQs              | Common questions                    |
| Video Guides      | Video-based learning                |
| Support Resources | Relevant support information        |

## **6.3 Search result presentation**

Each result should display:

- Title.
- Short description.
- Content category.
- Relevant component.
- Estimated reading time where available.
- Last updated date.
- Relevance to the search.

## **6.4 Search suggestions**

While users type, Doku may suggest:

- Relevant topics.
- Common questions.
- Related articles.
- Known troubleshooting procedures.

Suggestions must be based on actual available content.

## **6.5 Search without internet**

The Help Centre should support locally available help content.

Where online resources are unavailable, the interface should distinguish between:

- Available offline content.
- Online-only content.
- Unavailable remote resources.

# **7. Help Content Library**

The Help Content Library organises documentation into understandable categories.

## **7.1 Content categories**

Recommended categories:

### **A. Getting Started**

- Introduction to Doku.
- First-time setup.
- Understanding the Doku interface.
- Navigation and workspaces.
- User accounts and profiles.
- Understanding roles and permissions.
- Finding features.
- Working with Doku Assistant.

### **B. Business Management**

- Business profile configuration.
- Organisation management.
- Branch management.
- Employee management.
- Daily business operations.
- Business administration.
- Business performance.

### **C. Point of Sale**

- Starting a sales session.
- Searching for products.
- Processing a sale.
- Applying discounts.
- Recording payments.
- Printing receipts.
- Handling returns and refunds.
- End-of-day reconciliation.

### **D. Inventory Management**

- Adding products.
- Updating product information.
- Receiving stock.
- Recording stock movements.
- Performing stocktakes.
- Managing suppliers.
- Setting reorder levels.
- Understanding inventory reports.

### **E. Printing Centre**

- Registering a customer.
- Receiving a printing job.
- Uploading files.
- Inspecting documents.
- Calculating print costs.
- Preparing jobs for production.
- Managing print queues.
- Completing and collecting jobs.
- Troubleshooting printers and scanners.

### **F. Finance Centre**

- Understanding the finance dashboard.
- Recording expenses.
- Reviewing sales revenue.
- Managing customer credit.
- Recording supplier payments.
- Reviewing cash balances.
- Understanding financial reports.

### **G. Customer Centre**

- Creating customer records.
- Updating customer details.
- Viewing customer history.
- Managing customer accounts.
- Managing customer feedback.
- Understanding customer communication records.

### **H. Procurement Centre**

- Managing suppliers.
- Creating purchase requests.
- Preparing purchase orders.
- Receiving goods.
- Reviewing supplier invoices.
- Managing outstanding supplier payments.

### **I. Creative Studio**

- Creating a document.
- Designing a poster.
- Using templates.
- Editing images.
- Working with layers and objects.
- Using AI Creation Mode.
- Reviewing AI-generated changes.
- Exporting creative work.

### **J. Marketing Centre**

- Creating marketing content.
- Managing campaigns.
- Setting up business online presence.
- Managing business website content.
- Reviewing marketing performance.

### **K. Administration & Workforce**

- Creating employee accounts.
- Assigning roles.
- Managing responsibilities.
- Managing attendance and schedules.
- Reviewing administrative tasks.

### **L. Security & System Management**

- Understanding Security Centre.
- Reviewing security alerts.
- Managing sessions.
- Registering devices.
- Understanding backups.
- Managing application updates.
- Reviewing system health.

### **M. Doku Intelligence**

- Using Doku Assistant.
- Understanding AI suggestions.
- Managing AI permissions.
- Working with AI-generated content.
- Understanding approval requirements.

### **N. Troubleshooting**

- Login problems.
- Application startup problems.
- Printing failures.
- Scanner problems.
- Synchronisation failures.
- Storage warnings.
- Database connection problems.
- Update failures.
- Missing permissions.
- Common application errors.

## **7.2 Content ownership**

Help articles should have clear ownership.

Potential content owners:

- Product documentation team.
- Engineering.
- Customer support.
- Security administration.
- Business operations.
- Training and education.

Content changes should follow review and publication controls.

# **8. Help Article Viewer**

## **8.1 Article layout**

Each help article should use a consistent structure.

```
┌──────────────────────────────────────────────────────────────┐
│ HELP CENTRE > INVENTORY > PRODUCT MANAGEMENT                  │
│                                                              │
│ How to Add a New Product                                     │
│                                                              │
│ Learn how to create a product record in Doku.                 │
│                                                              │
│ Updated: 15 November 2026                                    │
│ Reading Time: 3 minutes                                      │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ BEFORE YOU BEGIN                                             │
│                                                              │
│ You need permission to create or manage products.             │
│                                                              │
│ STEP 1                                                       │
│                                                              │
│ Open the Inventory Centre.                                   │
│                                                              │
│ STEP 2                                                       │
│                                                              │
│ Select Product Catalogue.                                    │
│                                                              │
│ STEP 3                                                       │
│                                                              │
│ Select Add Product and enter the required information.       │
│                                                              │
│ STEP 4                                                       │
│                                                              │
│ Review the information and save the product.                 │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ RELATED ARTICLES                                             │
│                                                              │
│ • How to receive stock                                       │
│ • How to update product information                          │
│ • Understanding inventory records                            │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ WAS THIS ARTICLE HELPFUL?                                    │
│                                                              │
│ [Yes] [Partly] [No]                                          │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## **8.2 Article structure**

Recommended fields:

- Article title.
- Summary.
- Category.
- Applicable component.
- Intended audience.
- Prerequisites.
- Instructions.
- Screenshots or illustrations.
- Warnings.
- Related content.
- Version applicability.
- Publication date.
- Last reviewed date.
- Content owner.

## **8.3 Article actions**

Users should be able to:

- Bookmark an article.
- Copy a link.
- Print an article where supported.
- Mark an article as helpful.
- Report an inaccurate article.
- Open related tutorials.
- Ask Doku Assistant to explain it.

## **8.4 Version-aware documentation**

Help articles should identify applicable Doku versions.

Where an article refers to a feature that has changed, Doku should avoid presenting outdated instructions as current.

# **9. Guided Tutorials & Interactive Learning**

Guided tutorials teach users how to complete common tasks.

They should go beyond static documentation.

## **9.1 Tutorial types**

| Type                 | Description                                             |
| -------------------- | ------------------------------------------------------- |
| Guided Walkthrough   | Takes the user through an application workflow          |
| Interactive Tutorial | Allows the user to practise a task                      |
| Demonstration        | Shows how a feature works                               |
| Learning Path        | Organises multiple lessons into a sequence              |
| Quick Tip            | Explains one specific function                          |
| Role-Based Training  | Provides training relevant to a user's responsibilities |

## **9.2 Guided walkthrough**

Example: Adding a product.

```
TUTORIAL: ADD YOUR FIRST PRODUCT

Step 1 of 5

Open the Inventory Centre.

[Show Me]

Step 2 of 5

Open Product Catalogue.

[Continue]

Step 3 of 5

Select Add Product.

[Continue]

Step 4 of 5

Enter the product information.

[Continue]

Step 5 of 5

Review and save your product.

[Finish Tutorial]
```

## **9.3 Interactive tutorial requirements**

Where technically supported, Doku may:

- Highlight the relevant UI control.
- Explain its purpose.
- Wait for the user to complete an action.
- Confirm successful completion.
- Explain incorrect actions.
- Allow the user to pause.
- Allow the user to exit.
- Resume an interrupted tutorial.

Tutorials must not silently execute real business transactions.

## **9.4 Practice environment**

For potentially consequential workflows, Doku should support demonstrations or practice environments where feasible.

Examples:

- Processing a sample sale.
- Creating a demonstration product.
- Preparing a sample printing job.
- Reviewing a simulated report.

Practice activities must be clearly identified as demonstrations.

They must not accidentally create real customer transactions or financial records.

## **9.5 Learning progress**

Where a user participates in a structured learning path, Doku may track:

- Started lessons.
- Completed lessons.
- Incomplete lessons.
- Assessment results.
- Last activity.
- Training progress.

Learning records must follow applicable business privacy and workforce governance policies.

# **10. Role-Based Learning Paths**

Different users need different training.

The Help Centre should support learning paths based on responsibilities.

## **10.1 Business Owner**

Recommended learning:

- Understanding the Doku environment.
- Configuring a business profile.
- Managing employees.
- Understanding business performance.
- Reviewing financial information.
- Managing business permissions.
- Using Doku Intelligence.

## **10.2 Branch Manager**

Recommended learning:

- Branch operations.
- Daily performance.
- Workforce coordination.
- Inventory oversight.
- Sales reporting.
- Task management.
- Branch-level administration.

## **10.3 Cashier**

Recommended learning:

- POS basics.
- Product lookup.
- Processing sales.
- Payments and receipts.
- Customer accounts.
- Returns and refunds.
- End-of-day procedures.

## **10.4 Stock Controller**

Recommended learning:

- Product catalogue.
- Receiving stock.
- Stock movements.
- Stocktakes.
- Reordering.
- Supplier records.
- Inventory reports.

## **10.5 Printing Operator**

Recommended learning:

- Receiving printing jobs.
- Customer file handling.
- Document inspection.
- Print preparation.
- Printer operation.
- Job completion.
- Customer collection.

## **10.6 Administrator**

Recommended learning:

- User management.
- Roles and permissions.
- Organisation configuration.
- Administrative workflows.
- Configuration management.
- Security awareness.

## **10.7 IT Officer**

Recommended learning:

- Installation architecture.
- Local services.
- Device management.
- Application settings.
- Diagnostics.
- Backup and recovery.
- Updates.
- Security administration.

## **10.8 Flexible learning paths**

The learning system must allow administrators to assign additional training where appropriate.

A person may hold multiple roles and therefore require multiple learning paths.

Training access must not grant operational permissions.

# **11. Troubleshooting Centre**

The Troubleshooting Centre helps users diagnose and resolve common issues.

## **11.1 Main troubleshooting interface**

Users should be able to:

- Search for a problem.
- Select a problem category.
- Describe what happened.
- Enter an error message.
- Run approved diagnostic checks.
- Follow recommended steps.
- Escalate unresolved issues to support.

## **11.2 Troubleshooting categories**

| Category        | Examples                      |
| --------------- | ----------------------------- |
| Application     | Doku will not start           |
| Account         | Unable to sign in             |
| Permissions     | Cannot access a feature       |
| Printing        | Printer not responding        |
| Scanning        | Scanner not detected          |
| Database        | Database unavailable          |
| Storage         | Insufficient disk space       |
| Synchronisation | Changes are not synchronising |
| Backup          | Backup did not complete       |
| Updates         | Update installation failed    |
| Integrations    | External service disconnected |
| Performance     | Application running slowly    |

## **11.3 Troubleshooting workflow**

```
USER REPORTS A PROBLEM
        │
        ▼
IDENTIFY PROBLEM CATEGORY
        │
        ▼
COLLECT USER DESCRIPTION
        │
        ▼
CHECK AVAILABLE CONTEXT
        │
        ▼
RUN AUTHORISED DIAGNOSTICS
        │
        ▼
IDENTIFY POSSIBLE CAUSES
        │
        ▼
PRESENT RECOMMENDED STEPS
        │
        ▼
USER TRIES SOLUTION
        │
        ▼
DID IT WORK?
        │
   ┌────┴────┐
   │         │
  YES        NO
   │         │
   ▼         ▼
RESOLVED   ESCALATE TO
           SUPPORT
```

## **11.4 Guided troubleshooting**

Each troubleshooting procedure should contain:

- Problem description.
- Symptoms.
- Possible causes.
- Diagnostic checks.
- Step-by-step resolution.
- Expected result.
- Escalation conditions.

## **11.5 Diagnostic execution**

Doku may offer approved diagnostic operations.

Examples:

- Check printer connection.
- Check local API connection.
- Check database connectivity.
- Check available storage.
- Check synchronisation state.
- Check required service availability.

Diagnostics must operate within authorised boundaries.

## **11.6 Safety restrictions**

Troubleshooting must not automatically:

- Delete business records.
- Reset databases.
- Remove user accounts.
- Disable security controls.
- Modify protected system files.
- Install unknown software.
- Execute untrusted files.
- Change important business settings without authorisation.

Potentially destructive recovery procedures must require explicit confirmation and appropriate authority.

## **11.7 Troubleshooting outcomes**

Possible outcomes:

- Resolved.
- Partially resolved.
- Not resolved.
- Requires administrator.
- Requires external provider.
- Requires DokuAI support.
- Requires physical intervention.

The interface should record the outcome when the user chooses to provide it.

# **12. Doku Assistant Integration**

Doku Assistant is a primary entry point for conversational help.

## **12.1 Help-related requests**

Examples:

- "How do I use this screen?"
- "Explain this setting."
- "Show me how to create a printing job."
- "Why did this operation fail?"
- "Find instructions for processing a refund."
- "Help me understand this financial report."
- "What does this warning mean?"

## **12.2 Contextual explanation**

When users ask for help from a particular component, Doku Assistant should receive only the context required and authorised for the task.

For example, a user in the POS Terminal asks:

"Why can't I apply this discount?"

The Assistant may explain that the user's current role does not have permission to apply that discount, if that is the actual reason.

It should not reveal confidential approval policies or other users' private information unnecessarily.

## **12.3 Assistant capabilities**

The Assistant may:

- Search approved help content.
- Explain instructions.
- Summarise documentation.
- Recommend troubleshooting procedures.
- Guide users through workflows.
- Open relevant application screens.
- Identify relevant support options.
- Help prepare a support request.

## **12.4 Assistant limitations**

The Assistant must not:

- Invent unsupported product capabilities.
- Claim an issue is fixed without verification.
- Bypass user permissions.
- Perform unauthorised administration.
- Reveal confidential support records.
- Present uncertain diagnoses as established facts.

## **12.5 Escalation from Assistant**

When the Assistant cannot resolve a problem, it should offer a structured support handoff.

The handoff may include:

- User's problem description.
- Relevant component.
- Error information.
- Troubleshooting already attempted.
- Relevant diagnostic results.
- User-approved attachments.

The user must review the information before submission.

# **13. Contact Support**

The Contact Support environment allows users to communicate with DokuAI support.

Actual support availability depends on the support arrangements offered for the user's deployment or service agreement.

## **13.1 Support entry point**

Users should be able to access support from:

- Help Centre.
- Doku Assistant.
- Troubleshooting Centre.
- Error messages.
- Application Settings.
- Notification Centre.

## **13.2 Support channels**

Potential support channels:

- In-application support requests.
- Email support.
- Web-based support portal.
- Telephone support where offered.
- Remote assistance where explicitly authorised.
- Future live chat.

Only channels actually configured and available should be displayed as active.

## **13.3 Support request categories**

| Category                     | Description                                     |
| ---------------------------- | ----------------------------------------------- |
| Technical Problem            | Application or system malfunction               |
| Account Assistance           | Login or account issue                          |
| Configuration Assistance     | Help with application configuration             |
| Business Workflow Assistance | Help completing a Doku workflow                 |
| Printing & Device Assistance | Printer, scanner or peripheral issue            |
| Data & Recovery              | Backup, restoration or data-related issue       |
| Security Concern             | Suspected security problem                      |
| Billing & Subscription       | Subscription or payment issue, where applicable |
| Other                        | General support request                         |

Security incidents should be routed through the appropriate security response process rather than treated as ordinary support tickets.

## **13.4 Support request form**

The support form should collect:

- Request title.
- Problem category.
- Problem description.
- Affected component.
- Impact level.
- Preferred contact method.
- Relevant attachments.
- Diagnostic information, if selected and approved.

The user should be able to submit a partial request where sufficient information exists to begin support.

## **13.5 Impact classification**

Suggested impact levels:

| Level    | Description                                                    |
| -------- | -------------------------------------------------------------- |
| Low      | Minor inconvenience; workaround available                      |
| Normal   | A function is affected but business operations continue        |
| High     | Important business operation is significantly affected         |
| Critical | Major business operation is unavailable or serious risk exists |

Users may select an impact level, but support staff and approved operational rules determine final priority.

## **13.6 Support submission confirmation**

After successful submission, display:

- Support request number.
- Submission time.
- Request category.
- Current status.
- Expected next step, where known.

A request must not be shown as submitted until the backend confirms successful creation.

# **14. Support Request Management**

Users should be able to review their own authorised support requests.

## **14.1 My Support Requests**

Display:

- Request number.
- Title.
- Category.
- Submission date.
- Current status.
- Last update.
- Assigned support team, where available.

## **14.2 Support request statuses**

| Status        | Meaning                                               |
| ------------- | ----------------------------------------------------- |
| Draft         | Request has not been submitted                        |
| Submitted     | Request was successfully received                     |
| Acknowledged  | Support has acknowledged receipt                      |
| In Review     | Support is investigating                              |
| Awaiting User | Additional information is required                    |
| Escalated     | Request has been transferred to another support level |
| In Progress   | Work is underway                                      |
| Resolved      | Support believes the issue is resolved                |
| Closed        | Request is closed                                     |
| Reopened      | User or support has reopened the issue                |

These statuses must reflect the actual support workflow.

## **14.3 Request details**

A support request detail screen should display:

- Request description.
- Status history.
- Support communications.
- Attachments.
- Diagnostic information shared.
- Resolution information.
- User responses.
- Closure information.

## **14.4 Communication**

Where supported, users should be able to:

- Reply to support.
- Provide additional information.
- Attach relevant files.
- Review support responses.
- Confirm whether the problem is resolved.
- Request reopening where permitted.

## **14.5 Closure and satisfaction**

After resolution, the user may provide:

- Confirmation that the issue is resolved.
- A satisfaction rating.
- Additional comments.

The user must not be forced to provide positive feedback to close a request.

# **15. Feedback & Suggestions Centre**

Feedback is a major source of product improvement.

Doku should make it easy for users to communicate what works, what does not work and what they would like improved.

## **15.1 Feedback categories**

| Category               | Purpose                                    |
| ---------------------- | ------------------------------------------ |
| General Feedback       | General experience                         |
| Feature Suggestion     | Request a new capability                   |
| Improvement Idea       | Recommend an improvement                   |
| Usability Problem      | Report difficulty using a feature          |
| Documentation Feedback | Identify unclear or incorrect help content |
| Performance Feedback   | Report slow or inefficient behaviour       |
| Accessibility Feedback | Identify accessibility difficulties        |
| Positive Feedback      | Recognise useful features or experiences   |

Software defects should be routed through the bug-reporting workflow.

## **15.2 Feedback form**

Recommended fields:

- Feedback category.
- Short title.
- Description.
- Relevant component.
- Optional screenshot.
- Optional supporting file.
- Permission to contact the user.
- Submission confirmation.

## **15.3 Feature suggestions**

Users should be able to describe:

- What they want Doku to do.
- Why the capability would help.
- Which business activity it supports.
- How frequently they expect to use it.
- Whether it affects an important workflow.

Doku may help users structure a suggestion conversationally.

## **15.4 Feedback status**

Possible statuses:

- Submitted.
- Received.
- Under Review.
- Accepted for Investigation.
- Planned.
- In Development.
- Released.
- Declined.
- Closed.

These statuses must not imply that every suggestion will be implemented.

## **15.5 Feedback transparency**

Where appropriate, users should receive updates when their feedback:

- Is reviewed.
- Is accepted for further investigation.
- Is scheduled for development.
- Is implemented.
- Is declined.

DokuAI should provide an explanation when a suggestion is declined, where practical.

# **16. Bug Reporting**

Bug reporting is distinct from general feedback.

It must capture enough information for technical investigation without unnecessarily collecting private business information.

## **16.1 Report a problem**

Users should be able to select:

- Report a bug.
- Report an application crash.
- Report unexpected behaviour.
- Report a data-display problem.
- Report an incorrect calculation.
- Report a workflow failure.
- Report a compatibility problem.

## **16.2 Bug report information**

Potential fields:

| Field               | Purpose                       |
| ------------------- | ----------------------------- |
| Summary             | Short problem description     |
| Steps to Reproduce  | What the user did             |
| Expected Result     | What should have happened     |
| Actual Result       | What happened                 |
| Affected Component  | Where the issue occurred      |
| Application Version | Installed Doku version        |
| Operating System    | Relevant platform information |
| Error Reference     | Relevant error identifier     |
| Attachments         | Optional screenshots or logs  |

## **16.3 Diagnostic attachment controls**

Before attaching diagnostics, the user must be able to review:

- Included logs.
- Application information.
- Error details.
- System information.
- Relevant screenshots.
- Any potentially sensitive information.

Credentials, tokens and secrets must be filtered automatically.

Private customer records and financial information must not be included by default.

## **16.4 Duplicate detection**

The backend may identify potentially related reports.

Users may be informed that a similar issue has already been reported.

The interface must not disclose another user's private support request.

# **17. Contextual Help Integration**

Contextual Help is a key part of the Doku user experience.

## **17.1 Contextual help access**

Every major Doku environment should support contextual assistance.

Examples:

| Component            | Contextual help                            |
| -------------------- | ------------------------------------------ |
| POS Terminal         | Processing sales, payments and refunds     |
| Inventory Centre     | Products, stock movements and stocktakes   |
| Printing Centre      | File inspection, print jobs and production |
| Finance Centre       | Financial records and reports              |
| Customer Centre      | Customer records and accounts              |
| Procurement Centre   | Suppliers and purchasing                   |
| Creative Studio      | Documents, graphics and AI creation        |
| Marketing Centre     | Campaigns and online presence              |
| Security Centre      | Security alerts and access management      |
| Application Settings | Configuration and administration           |
| Workspace Manager    | Layouts and multi-monitor usage            |

## **17.2 Contextual help panel**

A contextual help panel should provide:

- Current screen explanation.
- Relevant help articles.
- Common tasks.
- Known issues.
- Suggested tutorials.
- Ask Doku Assistant action.
- Contact support action.

## **17.3 Contextual error assistance**

When an error occurs, Doku should provide an appropriate explanation and possible next steps.

Example:

```
PRINT JOB COULD NOT BE COMPLETED

Doku could not communicate with the selected printer.

Possible causes:
• Printer is switched off.
• Printer connection is unavailable.
• The operating system has paused the printer queue.

Suggested action:
Check the printer connection and try again.

[Open Printer Diagnostics]
[View Troubleshooting Guide]
[Contact Support]
```

The suggested causes must be based on available evidence or clearly identified as possibilities.

# **18. Screenshots, Images & Video Tutorials**

Visual learning resources should be supported.

## **18.1 Screenshots**

Help articles may include:

- Application screenshots.
- Annotated screenshots.
- Interface diagrams.
- Workflow illustrations.
- Configuration examples.

Screenshots should be updated when the corresponding interface changes significantly.

## **18.2 Video tutorials**

Potential video content:

- Introduction to Doku.
- Navigating the desktop environment.
- Creating a product.
- Processing a sale.
- Managing inventory.
- Creating a printing job.
- Using Creative Studio.
- Configuring user permissions.
- Performing a backup.

## **18.3 Video interface**

A video tutorial should provide:

- Title.
- Description.
- Duration.
- Applicable Doku version.
- Captions or subtitles where available.
- Transcript where available.
- Related articles.

## **18.4 Offline access**

Where licensing and storage permit, selected learning content may be available offline.

The interface should identify downloadable content and its storage requirements.

# **19. Help Content Administration**

Authorised DokuAI personnel and approved content administrators require tools to manage help resources.

This is primarily a future administrative capability, but V1 should preserve its architectural foundation.

## **19.1 Content management functions**

Potential capabilities:

- Create articles.
- Edit articles.
- Categorise articles.
- Upload screenshots.
- Attach video resources.
- Create tutorials.
- Assign content owners.
- Review content.
- Approve publication.
- Archive outdated content.
- Manage translations.

## **19.2 Content lifecycle**

```
DRAFT
  │
  ▼
IN REVIEW
  │
  ▼
APPROVED
  │
  ▼
PUBLISHED
  │
  ▼
REVIEW REQUIRED
  │
  ▼
UPDATED OR ARCHIVED
```

## **19.3 Content permissions**

Potential roles:

- Help Content Author.
- Help Content Reviewer.
- Help Content Publisher.
- Training Administrator.
- Support Administrator.

Content permissions must be separate from ordinary business administration permissions.

## **19.4 Content versioning**

Each article should maintain:

- Content version.
- Author.
- Reviewer.
- Publication date.
- Change history.
- Applicable product version.

# **20. Support Operations Integration**

The Help Centre must connect to the existing Customer Support and Service Operations architecture.

## **20.1 Support backend responsibilities**

The support backend remains responsible for:

- Ticket creation.
- Ticket assignment.
- Support queues.
- Prioritisation.
- Escalation.
- Communication records.
- Service-level policies.
- Resolution tracking.
- Closure.
- Reporting.

## **20.2 User-facing responsibilities**

The Help Centre is responsible for:

- Request submission.
- Request status visibility.
- User communication.
- Attachment review.
- Feedback submission.
- Support guidance.
- Help content discovery.

## **20.3 Support identity**

Support requests must be associated with an appropriate identity.

This may include:

- User identity.
- Organisation identity.
- Installation identity.
- Relevant branch.
- Application version.

The system should avoid exposing unnecessary identity or installation information.

## **20.4 Business data isolation**

Support personnel must not automatically receive access to all business records simply because a business has submitted a support request.

Support access must be:

- Explicitly authorised.
- Limited to the required information.
- Time-bounded where appropriate.
- Auditable.
- Revocable.

Remote assistance must require explicit user or authorised administrator approval.

# **21. Notifications & Communication**

The Help Centre should integrate with the Notification, Activity Centre and Task Inbox.

Potential notifications:

- Support request received.
- Support request acknowledged.
- Additional information requested.
- Support response received.
- Support request escalated.
- Support request resolved.
- Feedback reviewed.
- Bug report status changed.
- New relevant help content published.
- Assigned training available.

Users should be able to control ordinary notification preferences through Personal Settings, subject to essential operational and security notification policies.

# **22. Offline Behaviour**

Doku should provide meaningful help even without internet connectivity.

## **22.1 Offline capabilities**

Where locally available, users should be able to:

- Search installed help content.
- Read saved articles.
- Follow offline tutorials.
- View local troubleshooting instructions.
- Review previously submitted support requests stored locally.
- Prepare feedback drafts.
- Prepare support request drafts.

## **22.2 Offline restrictions**

The following may require connectivity:

- Submitting support requests.
- Receiving support responses.
- Accessing online videos.
- Downloading new content.
- Accessing hosted support resources.
- Synchronising feedback.
- Checking remote support status.

## **22.3 Offline submission**

When a user prepares a support request offline, Doku should save it as a local draft.

It must clearly state that the request has not yet been submitted.

Once connectivity returns, the user may submit it.

# **23. Privacy, Security & Governance**

The Help Centre handles user information, business context and support communications.

## **23.1 Access control**

Users should only access support requests and feedback records they are authorised to view.

Organisation administrators may receive access to organisation-level support information where policy permits.

## **23.2 Sensitive information**

The system should detect and warn about likely sensitive information in support submissions.

Examples:

- Passwords.
- API keys.
- Access tokens.
- Customer financial details.
- Employee personal information.
- Confidential business documents.

Automated detection is a protective measure, not a guarantee that every sensitive item will be identified.

## **23.3 Support access controls**

Support personnel must use approved identities and permissions.

Support access to customer installations must be recorded.

## **23.4 Data retention**

Support requests, feedback and diagnostic attachments must follow the applicable privacy and data-retention policies.

## **23.5 Security incidents**

Suspected security incidents should be directed to Security Centre and the relevant security response workflow.

The ordinary feedback form must not be the only route for reporting security incidents.

# **24. Proposed Navigation Structure**

```
HELP & SUPPORT CENTRE
│
├── Overview
│
├── Help Library
│   ├── Getting Started
│   ├── Business Management
│   ├── POS
│   ├── Inventory
│   ├── Printing
│   ├── Finance
│   ├── Customers
│   ├── Procurement
│   ├── Creative Studio
│   ├── Marketing
│   ├── Administration
│   ├── Security & System
│   └── Doku Intelligence
│
├── Tutorials & Learning
│   ├── Guided Tutorials
│   ├── Interactive Learning
│   ├── Role-Based Learning
│   └── Learning Progress
│
├── Troubleshooting
│   ├── Common Problems
│   ├── Diagnostic Assistance
│   └── Troubleshooting History
│
├── Contact Support
│   ├── Create Support Request
│   ├── My Support Requests
│   └── Support Communications
│
├── Feedback
│   ├── Submit Feedback
│   ├── Feature Suggestions
│   └── Feedback History
│
├── Bug Reporting
│   ├── Report a Bug
│   └── My Bug Reports
│
└── Help Preferences
    ├── Learning Preferences
    ├── Help Notifications
    └── Offline Content
```

# **25. KivyMD Implementation Requirements**

## **25.1 UI architecture**

Recommended logical structure:

```
Doku Desktop Application
│
├── Help & Support Centre
│   ├── Help Overview
│   ├── Help Search
│   ├── Article Viewer
│   ├── Tutorial Viewer
│   ├── Troubleshooting Centre
│   ├── Support Request Screens
│   ├── Feedback Screens
│   └── Bug Reporting Screens
│
├── Contextual Help Layer
│   ├── Context Resolver
│   ├── Help Suggestions
│   └── Error Assistance
│
├── Presentation Layer
│   ├── View Models
│   ├── UI State
│   ├── Search Presentation
│   └── Form Validation
│
├── API Client Layer
│   ├── Help Content API
│   ├── Search API
│   ├── Tutorial API
│   ├── Support API
│   ├── Feedback API
│   └── Diagnostics API
│
└── Local Django Backend
    ├── Help Content Service
    ├── Search Service
    ├── Tutorial Service
    ├── Support Integration
    ├── Feedback Service
    ├── Attachment Service
    └── Audit Integration
```

## **25.2 UI responsibilities**

The KivyMD application should:

- Display help content.
- Provide search and navigation.
- Render articles and tutorials.
- Manage local draft state.
- Display support request status.
- Present diagnostic results.
- Validate form input before submission.
- Display backend responses.
- Handle offline states.

It must not independently determine support authority or bypass backend permissions.

## **25.3 Backend responsibilities**

Django services should:

- Manage help content.
- Index and search approved resources.
- Manage tutorials and learning records.
- Create support requests.
- Manage feedback submissions.
- Manage bug reports.
- Validate attachments.
- Enforce access control.
- Manage support request status.
- Record relevant audit events.

## **25.4 API endpoint proposals**

The following endpoints are proposed for planning and must be reconciled with the existing API specification.

```
/api/v1/help/overview/
/api/v1/help/categories/
/api/v1/help/articles/
/api/v1/help/articles/{id}/
/api/v1/help/search/

/api/v1/help/tutorials/
/api/v1/help/tutorials/{id}/
/api/v1/help/learning-progress/

/api/v1/help/troubleshooting/
/api/v1/help/diagnostics/

/api/v1/support/requests/
/api/v1/support/requests/{id}/
/api/v1/support/requests/{id}/messages/
/api/v1/support/requests/{id}/attachments/

/api/v1/feedback/
/api/v1/feedback/{id}/

/api/v1/bug-reports/
/api/v1/bug-reports/{id}/

/api/v1/help/bookmarks/
/api/v1/help/article-feedback/
```

## **25.5 Search architecture**

Search should initially support:

- Article title.
- Article content.
- Category.
- Component.
- Keywords.
- Error identifiers.

A local search index may be used for offline content.

More advanced semantic search can be introduced later.

AI-assisted search must use approved help content and should provide links to the source articles it relies upon.

# **26. Suggested Data Concepts**

The following are logical data concepts, not a final database schema.

| Concept                | Purpose                                  |
| ---------------------- | ---------------------------------------- |
| HelpCategory           | Groups help content                      |
| HelpArticle            | Stores article content and metadata      |
| HelpArticleVersion     | Maintains article history                |
| HelpKeyword            | Supports search                          |
| HelpBookmark           | Stores user bookmarks                    |
| HelpArticleFeedback    | Stores article usefulness feedback       |
| Tutorial               | Defines a learning activity              |
| TutorialStep           | Stores tutorial steps                    |
| LearningProgress       | Records user learning progress           |
| TroubleshootingGuide   | Defines a troubleshooting procedure      |
| TroubleshootingSession | Records a guided troubleshooting session |
| SupportRequest         | Represents a user support request        |
| SupportMessage         | Stores support communications            |
| SupportAttachment      | References approved support attachments  |
| FeedbackSubmission     | Stores user feedback                     |
| BugReport              | Stores reported software defects         |
| HelpContentOwner       | Identifies content ownership             |
| ContentReview          | Stores review and approval information   |

## **26.1 Data rules**

- Support requests must have unique identifiers.
- Attachments must be validated.
- Sensitive credentials must be filtered.
- User access must be enforced.
- Help content must be versioned.
- Published articles must identify applicable versions.
- Feedback must be traceable.
- Support messages must preserve communication history.
- Offline drafts must not be represented as submitted requests.
- Learning records must follow applicable privacy and governance policies.

# **27. V1 Scope**

The first release should prioritise useful self-service assistance and a reliable support submission process.

## **27.1 V1 required capabilities**

| Capability                      | Priority                                    |
| ------------------------------- | ------------------------------------------- |
| Help Centre overview            | Required                                    |
| Help navigation                 | Required                                    |
| Searchable help articles        | Required                                    |
| Basic article viewer            | Required                                    |
| Getting Started documentation   | Required                                    |
| Component-specific help         | Required                                    |
| Basic troubleshooting guides    | Required                                    |
| Contextual help access          | Required                                    |
| Doku Assistant help integration | Basic                                       |
| Contact Support                 | Required                                    |
| Support request submission      | Required                                    |
| My Support Requests             | Required where backend support is available |
| Feedback submission             | Required                                    |
| Basic bug reporting             | Required                                    |
| Attachment review               | Required                                    |
| Offline help content            | Basic                                       |
| Offline support drafts          | Basic                                       |
| Article usefulness feedback     | Required                                    |

## **27.2 V1 deferred capabilities**

- Advanced interactive tutorial engine.
- Full learning management system.
- Training assessments and certification.
- Advanced semantic search.
- AI-generated tutorial creation.
- Public community support forum.
- Live chat.
- Remote desktop assistance.
- Automated support-agent orchestration.
- Advanced feedback analytics.
- Public feature-request voting.
- Full multilingual content management.
- Automated troubleshooting remediation.

These capabilities should remain possible within the broader architecture without becoming V1 development blockers.

# **28. Acceptance Criteria**

## **28.1 Help discovery**

- Users can open the Help Centre from global navigation.
- Users can search available help content.
- Search results are relevant to the search.
- Help articles display correctly.
- Users can access component-specific help.
- Users can open related documentation.

## **28.2 Learning**

- Getting Started content is available.
- Common business workflows have documented instructions.
- Users can access role-relevant guidance.
- Tutorials clearly identify required permissions.
- Demonstration activities cannot accidentally create real transactions.

## **28.3 Troubleshooting**

- Users can search for common problems.
- Troubleshooting instructions are understandable.
- Diagnostic actions are authorised.
- Destructive operations are protected.
- Unresolved problems can be escalated.

## **28.4 Support**

- Users can create support requests.
- Successful submission generates a request identifier.
- Unsubmitted drafts are clearly identified.
- Users can review authorised support requests.
- Support request status is accurate.
- Attachments are validated.
- Sensitive information is protected.

## **28.5 Feedback**

- Users can submit feedback.
- Users can submit feature suggestions.
- Users can report software defects.
- Feedback categories are clear.
- Submission status is accurately displayed.

## **28.6 Privacy and security**

- Support requests enforce access permissions.
- Business information is not automatically exposed to support personnel.
- Diagnostic attachments are reviewable.
- Secrets are filtered.
- Support access is auditable.
- Security incidents have a dedicated escalation path.

## **28.7 Offline operation**

- Locally available help remains accessible offline.
- Offline support drafts can be saved.
- The interface distinguishes drafts from submitted requests.
- Online-only resources are identified.

# **29. Proposed Design Decisions Register**

The following are proposals introduced by this specification.

| ID      | Proposed decision                             | Recommendation                              |
| ------- | --------------------------------------------- | ------------------------------------------- |
| HSF-001 | Unified Help, Support & Feedback Centre       | Adopt                                       |
| HSF-002 | Global help search                            | Adopt                                       |
| HSF-003 | Contextual help across major components       | Adopt                                       |
| HSF-004 | Structured help content library               | Adopt                                       |
| HSF-005 | Role-based learning paths                     | Adopt                                       |
| HSF-006 | Guided tutorials                              | Adopt, with advanced functionality deferred |
| HSF-007 | Integrated troubleshooting environment        | Adopt                                       |
| HSF-008 | Conversational Doku Assistant integration     | Adopt                                       |
| HSF-009 | In-application support request submission     | Adopt                                       |
| HSF-010 | Support request tracking                      | Adopt                                       |
| HSF-011 | Separate feedback and bug-reporting workflows | Adopt                                       |
| HSF-012 | User-reviewed diagnostic attachments          | Adopt                                       |
| HSF-013 | Offline help content                          | Adopt                                       |
| HSF-014 | Offline support drafts                        | Adopt                                       |
| HSF-015 | Version-aware help articles                   | Adopt                                       |
| HSF-016 | Help content review and publication workflow  | Adopt                                       |
| HSF-017 | Advanced learning management system           | Future expansion                            |
| HSF-018 | Live support chat                             | Future expansion                            |
| HSF-019 | Public community support forum                | Future expansion                            |
| HSF-020 | Advanced AI-assisted troubleshooting          | Future expansion                            |

# **30. Final Design Position**

The Help, Support & Feedback Centre should make Doku easier to understand, easier to operate and easier to improve.

It should be a natural part of the Doku environment rather than an external destination users only visit when something goes wrong.

The centre connects learning, documentation, contextual assistance, troubleshooting, support and feedback into one coherent experience.

Its most important responsibilities are:

1. Help users understand Doku.
2. Teach users how to complete tasks.
3. Help users resolve common problems.
4. Provide a reliable route to human support.
5. Capture useful product feedback.
6. Protect business information during support operations.
7. Help DokuAI continuously improve the product.

The Doku Assistant should make help conversational and accessible, while the Help Centre provides structured, verified information.

Support services should provide accountable human assistance when self-service guidance is insufficient.

Feedback should create a meaningful connection between Doku users and DokuAI's product improvement process.

**The final design principle is simple: users should never feel abandoned when they encounter a problem in Doku. They should always have a clear way to understand what happened, discover what to do next and obtain assistance when necessary.**

**End of Document**
