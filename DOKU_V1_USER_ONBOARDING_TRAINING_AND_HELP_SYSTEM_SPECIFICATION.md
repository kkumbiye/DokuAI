
# DOKU V1
# USER ONBOARDING, TRAINING AND HELP SYSTEM SPECIFICATION

Version: 1.0
Status: Baseline Implementation Specification
Company: DokuAI
Product: Doku
Release: V1.0

---

# TABLE OF CONTENTS

1. Introduction
2. Vision and Objectives
3. Design Principles
4. Onboarding Architecture
5. Business Onboarding
6. First-Time Application Setup
7. Business Profile Selection
8. Business Configuration Assistant
9. Initial Data Setup
10. Employee and Organisation Onboarding
11. Role-Based Onboarding
12. Guided Setup Checklists
13. Interactive Product Tours
14. Doku Learning Centre
15. Training Architecture
16. Contextual Help
17. Doku AI Learning Assistant
18. Guided Business Workflows
19. Knowledge Base
20. Training Materials
21. Employee Training and Assessment
22. Business Owner Training
23. Offline Learning
24. Accessibility and Localisation
25. Training Progress and Competency
26. Notifications and Learning Recommendations
27. Help and Support Centre
28. Troubleshooting Assistant
29. Support Escalation
30. Security and Privacy
31. Administration and Content Management
32. Testing and Quality Assurance
33. Acceptance Criteria
34. Implementation Roadmap

---

# 1. INTRODUCTION

Doku is intended for businesses with different levels of technical experience.

Some users may already be comfortable with digital business applications.

Others may primarily use:
- Exercise books.
- Paper receipts.
- Manual stock records.
- Basic spreadsheets.
- Mobile phones.
- Simple point-of-sale systems.

Doku must accommodate both groups.

Its onboarding and training environment should reduce the difficulty of adopting a new business operating system.

## 1.1 Purpose

This specification defines:

1. How a new user starts using Doku.
2. How a business is configured.
3. How employees are introduced to their responsibilities.
4. How users learn individual modules.
5. How contextual help works.
6. How Doku AI assists users.
7. How training progress is managed.
8. How technical and operational support is provided.

## 1.2 Scope

V1 includes:
- First-time application setup.
- Business owner onboarding.
- Business profile selection.
- Basic business configuration.
- User and role setup.
- Guided setup checklists.
- Basic product tours.
- Contextual help.
- Basic learning materials.
- Doku Assistant support.
- Troubleshooting guidance.

Advanced training management and certification capabilities are future enhancements.

---

# 2. VISION AND OBJECTIVES

## 2.1 Vision

Doku should be a self-guiding business environment.

Users should be able to learn the system through direct interaction, guided activities and conversational assistance.

## 2.2 Objectives

### Simplicity

Make the first experience understandable.

### Confidence

Help users understand what actions do before they perform them.

### Independence

Allow businesses to learn and operate without depending on constant external support.

### Productivity

Reduce the time required to train new employees.

### Adaptability

Provide different learning experiences for owners, managers and employees.

### Continuous Learning

Make guidance available throughout the life of the business.

---

# 3. DESIGN PRINCIPLES

## 3.1 Teach While Working

Help should appear in the context of the task.

For example, when a cashier opens the POS terminal for the first time, Doku should explain the important controls.

## 3.2 Progressive Learning

Do not expose every advanced feature during initial onboarding.

Introduce capabilities as users need them.

## 3.3 Role-Based Learning

Training must reflect the user's assigned responsibilities.

## 3.4 User-Controlled Guidance

Users should be able to:
- Start a tutorial.
- Pause a tutorial.
- Resume later.
- Skip optional guidance.
- Repeat a lesson.
- Disable nonessential tips.

## 3.5 Practical Learning

Prioritise realistic business tasks over theoretical software explanations.

## 3.6 Non-Disruptive Assistance

Guidance should not unnecessarily interrupt active business operations.

## 3.7 No False Competency

Completing a tutorial does not automatically establish that an employee is qualified to perform every related business activity.

---

# 4. ONBOARDING ARCHITECTURE

## 4.1 Main Components

The onboarding and learning environment consists of:

1. First-Run Setup Assistant.
2. Business Onboarding Manager.
3. User Onboarding Manager.
4. Role-Based Learning Manager.
5. Guided Tour Engine.
6. Learning Centre.
7. Contextual Help Engine.
8. Doku AI Learning Assistant.
9. Knowledge Base.
10. Training Progress Manager.
11. Help and Support Centre.

## 4.2 Architecture Overview

Doku Desktop
      |
      v
Onboarding and Learning Interface
      |
      +----------------------------+
      |                            |
      v                            v
Business Onboarding          User Learning
      |                            |
      v                            v
Configuration Manager       Training Manager
      |                            |
      +-------------+--------------+
                    |
                    v
             Contextual Help
                    |
                    v
               Doku Assistant
                    |
                    v
            Knowledge and Support

## 4.3 Architectural Boundaries

The learning system must not grant business permissions.

Completing a lesson cannot automatically authorise a user to access financial information or approve transactions.

Training status and access authority remain separate.

---

# 5. BUSINESS ONBOARDING

## 5.1 Purpose

Business onboarding introduces Doku to a new organisation and prepares the environment for operation.

## 5.2 Initial Experience

When Doku is launched for the first time, the user should see a welcome screen.

The welcome experience should explain:

- What Doku is.
- What it can help the business do.
- How the setup process works.
- What information will be required.

## 5.3 Business Setup Stages

1. Welcome to Doku.
2. Create or register a business workspace.
3. Enter business identity.
4. Select business profile.
5. Configure location and regional settings.
6. Set up the owner account.
7. Configure basic business operations.
8. Set up products and services.
9. Configure employees.
10. Review setup.
11. Activate the business environment.

## 5.4 Save and Resume

Onboarding progress must be saved.

Users must be able to close Doku and continue later without losing completed setup work.

## 5.5 Setup Completion

Doku should display:

- Completed setup tasks.
- Remaining tasks.
- Optional recommendations.
- Features ready for use.

A business should not be forced to configure every future capability before it can begin using essential V1 functions.

---

# 6. FIRST-TIME APPLICATION SETUP

## 6.1 Installation Launch

After installation, Doku performs initial checks.

These may include:

- Application configuration.
- Local backend availability.
- Database initialisation.
- Required storage directories.
- Application version.
- Basic system health.

## 6.2 First-Time Setup Screen

The first-time setup screen should explain that Doku needs a business workspace and an authorised owner account.

## 6.3 Owner Account

The first business owner account must be established securely.

Requirements:
- No universal default password.
- Secure password creation.
- Appropriate password protection.
- Session security.
- Recovery guidance.

## 6.4 Local Installation Identity

The installation receives a unique installation identity.

This identity is separate from the business identity and user identity.

## 6.5 Installation Verification

If setup encounters a problem, Doku should explain the problem in understandable language.

For example:

"Doku could not connect to its local business service. Your business information has not been deleted. Check the service status or open Diagnostics."

---

# 7. BUSINESS PROFILE SELECTION

## 7.1 Purpose

Doku uses Business Profiles to recommend relevant modules and workflows.

## 7.2 Initial Profile Options

V1 should include:

- Stationery and Printing.
- General Retail.
- Trade Store.
- Supermarket.
- Wholesale.
- Hardware and Building Materials.
- Clothing Retail.
- Restaurant.

## 7.3 Profile Behaviour

A selected profile recommends:
- Modules.
- Dashboard layout.
- Business workflows.
- Common product categories.
- Operational settings.
- Learning materials.

## 7.4 Flexible Configuration

Profiles are presets, not rigid restrictions.

A stationery and printing business may also sell groceries or operate a delivery service.

The owner should be able to activate additional capabilities later.

## 7.5 Profile Changes

Changing a Business Profile must not automatically delete existing business records.

Doku should assess the configuration impact and explain any required changes.

---

# 8. BUSINESS CONFIGURATION ASSISTANT

## 8.1 Purpose

The Business Configuration Assistant guides the owner through important operational settings.

## 8.2 Configuration Areas

### Business Identity

- Business name.
- Trading name.
- Contact information.
- Address.
- Business identifiers where applicable.

### Regional Configuration

- Country.
- Timezone.
- Currency.
- Date format.
- Number format.
- Language.

Country-specific tax and regulatory settings must be verified rather than assumed.

### Operations

- Opening hours.
- Business departments.
- Sales settings.
- Inventory settings.
- Printing services.
- Payment methods supported by the installation.

### Financial Configuration

- Financial year settings.
- Opening balances.
- Cash accounts.
- Basic accounting configuration.

### Organisation

- Employees.
- Roles.
- Departments.
- Approval authority.

## 8.3 Intelligent Recommendations

Doku may recommend settings based on the selected profile.

The user must remain in control of important configuration decisions.

## 8.4 Configuration Review

Before activation, present a summary of the selected settings.

---

# 9. INITIAL DATA SETUP

## 9.1 Purpose

Businesses need some information before daily operations can begin.

## 9.2 Setup Options

Doku should provide three initial paths:

### Start Fresh

Create a new catalogue and business records.

### Import Existing Data

Use the Data Import Centre.

### Configure Gradually

Begin with essential records and add more information over time.

## 9.3 Product Setup

Guide users through:
- Product names.
- Categories.
- Prices.
- Units.
- Stock quantities.

## 9.4 Service Setup

For a printing business, guide users through services such as:
- Black-and-white printing.
- Colour printing.
- Photocopying.
- Scanning.
- Document preparation.
- Other configured services.

## 9.5 Opening Balances

Financial and inventory opening balances must follow the controls in the Data Import, Export and Migration Specification.

Doku must not invent opening figures.

---

# 10. EMPLOYEE AND ORGANISATION ONBOARDING

## 10.1 Purpose

Introduce employees into the Doku organisation.

## 10.2 Employee Setup

An authorised administrator can:

1. Create an employee profile.
2. Assign an account.
3. Select a role.
4. Assign a department or branch.
5. Configure permissions.
6. Assign training recommendations.

## 10.3 Multiple Roles

A person may hold multiple roles.

Training should reflect the responsibilities associated with the person's assigned roles.

## 10.4 Account Activation

Employees must securely activate their accounts.

The system should not distribute shared passwords.

## 10.5 Employee Introduction

On first login, display:
- Their assigned role.
- Their primary dashboard.
- Their main responsibilities.
- Available training.
- Relevant help resources.

---

# 11. ROLE-BASED ONBOARDING

## 11.1 Business Owner

Training areas:
- Command Centre.
- Business configuration.
- POS overview.
- Inventory.
- Finance.
- Reports.
- Employees and permissions.
- Business performance.

## 11.2 Branch Manager

Training areas:
- Daily operations.
- Staff coordination.
- Sales monitoring.
- Stock management.
- Operational reports.
- Approvals within assigned authority.

## 11.3 Cashier

Training areas:
- POS terminal.
- Product lookup.
- Sales processing.
- Payment recording.
- Receipt generation.
- Cash sessions.
- Returns and refunds within assigned permissions.

## 11.4 Stock Controller

Training areas:
- Product catalogue.
- Stock receiving.
- Stock adjustments.
- Stocktake.
- Stock movements.
- Reorder alerts.

## 11.5 Printing Operator

Training areas:
- Printing job queue.
- Job details.
- Production status.
- Customer requirements.
- Document handling.
- Job completion.

## 11.6 Administrative Assistant

Training areas:
- Customer records.
- Supplier records.
- Business documents.
- Administrative tasks.
- Basic reporting.

## 11.7 IT Officer

Training areas:
- Installation health.
- Device management.
- Printer and scanner configuration.
- Backups.
- Diagnostics.
- User access administration where authorised.

## 11.8 Role Changes

When a user's role changes, Doku should update the recommended learning path.

It must not automatically expand permissions simply because new training is assigned.

---

# 12. GUIDED SETUP CHECKLISTS

## 12.1 Purpose

Checklists help businesses complete important setup tasks.

## 12.2 Business Setup Checklist

Example:

[ ] Business profile configured.
[ ] Business information entered.
[ ] Owner account secured.
[ ] Regional settings configured.
[ ] Products and services added.
[ ] Suppliers registered.
[ ] Customers added where needed.
[ ] Opening stock recorded.
[ ] Employees created.
[ ] Permissions reviewed.
[ ] Backup location configured.

## 12.3 Module Checklists

Individual modules may have their own checklists.

Examples:
- POS readiness.
- Inventory readiness.
- Finance readiness.
- Printing readiness.

## 12.4 Checklist Behaviour

Users should be able to:
- Complete tasks.
- Reopen instructions.
- View outstanding tasks.
- Assign eligible tasks to authorised employees.

## 12.5 Mandatory Requirements

Some tasks may be required before a particular business operation is enabled.

Doku must explain why a task is required.

---

# 13. INTERACTIVE PRODUCT TOURS

## 13.1 Purpose

Product tours introduce interface components and workflows.

## 13.2 Tour Types

- Application tour.
- Command Centre tour.
- Workspace tour.
- Module tour.
- Workflow tour.
- Feature-specific tour.

## 13.3 Tour Behaviour

Tours may:
- Highlight interface elements.
- Explain controls.
- Demonstrate navigation.
- Display example information.
- Guide the user through a safe sample activity.

## 13.4 User Controls

Provide:
- Next.
- Previous.
- Skip.
- Pause.
- Exit.
- Restart.

## 13.5 Safety

Tutorials must not create real sales, payments, stock adjustments or financial entries unless the user intentionally starts a real operation.

Use clearly identified demonstration data for demonstrations.

## 13.6 Tour Completion

Store completion status.

Users may repeat tours at any time.

---

# 14. DOKU LEARNING CENTRE

## 14.1 Purpose

Provide a central location for learning resources.

## 14.2 Main Sections

1. Getting Started.
2. Business Management.
3. Sales and POS.
4. Inventory.
5. Finance.
6. Customers and Suppliers.
7. Printing Operations.
8. Creative Studio.
9. Administration.
10. System Management.
11. Security and Data Protection.
12. Troubleshooting.

## 14.3 Learning Formats

- Written guides.
- Illustrated instructions.
- Short videos where available.
- Interactive tutorials.
- Practical exercises.
- Frequently asked questions.

## 14.4 Search

Users should be able to search using ordinary language.

Examples:
- "How do I add a new product?"
- "How do I record a customer payment?"
- "How do I print a receipt?"
- "How do I restore a backup?"

## 14.5 Recommendations

The Learning Centre may recommend material based on:
- Current module.
- User role.
- Onboarding progress.
- Common operational tasks.

Recommendations must remain optional unless a specific workflow has a legitimate mandatory requirement.

---

# 15. TRAINING ARCHITECTURE

## 15.1 Training Structure

Training should be organised into:

Learning Path
    |
    v
Course
    |
    v
Module
    |
    v
Lesson
    |
    v
Practical Exercise
    |
    v
Completion Record

## 15.2 Learning Paths

Examples:

- New Business Owner.
- Cashier.
- Stock Controller.
- Printing Operator.
- Branch Manager.
- System Administrator.

## 15.3 Lesson Types

- Introduction.
- Explanation.
- Demonstration.
- Guided practice.
- Knowledge check.
- Practical assessment.

## 15.4 Training Content Versioning

Training material must identify the Doku version it applies to.

When interface changes make an instruction outdated, the content should be reviewed.

---

# 16. CONTEXTUAL HELP

## 16.1 Purpose

Contextual help provides assistance within the current screen.

## 16.2 Examples

On the POS screen:
- Product search explanation.
- Payment guidance.
- Receipt instructions.

On the Inventory screen:
- Stock movement explanation.
- Stock adjustment guidance.
- Stocktake instructions.

On the Finance screen:
- Cashbook guidance.
- Expense explanation.
- Financial report definitions.

## 16.3 Help Controls

Provide:
- Help icon.
- Explanation panel.
- Related guide.
- Ask Doku option.

## 16.4 Context Awareness

Contextual help may use:
- Current screen.
- Current module.
- User role.
- Selected workflow.
- Relevant non-sensitive application state.

## 16.5 Privacy

Contextual assistance must not expose information that the current user is not authorised to access.

---

# 17. DOKU AI LEARNING ASSISTANT

## 17.1 Purpose

Doku AI should act as an intelligent guide.

It should help users understand how to operate Doku and complete supported business tasks.

## 17.2 Example Questions

- "How do I register a new customer?"
- "Show me how to receive stock."
- "Why is this sale awaiting approval?"
- "Where can I find today's sales report?"
- "Explain what this stock adjustment means."

## 17.3 Assistance Modes

### Explain Mode

Explains features and concepts.

### Guide Mode

Provides step-by-step instructions.

### Demonstration Mode

Shows a safe demonstration using sample data.

### Assisted Action Mode

Prepares a supported operation for user review.

### Troubleshooting Mode

Helps diagnose problems.

## 17.4 Action Boundaries

Doku AI must distinguish between explaining an action and executing it.

For consequential operations:
- Check permissions.
- Check authority.
- Present the proposed action.
- Obtain required approval.
- Execute through authorised business services.
- Report the actual result.

## 17.5 AI Accuracy

The assistant must not invent:
- Business figures.
- Product information.
- Financial balances.
- User permissions.
- System status.
- Completed actions.

If information is unavailable, it should say so.

## 17.6 Model Failure

If AI assistance is unavailable, ordinary help documents and guides must remain accessible.

## 17.7 Privacy

Only authorised context may be supplied to AI services.

Private business information must not be sent to Doku Prime without explicit authorisation under an approved data-transfer design.

---

# 18. GUIDED BUSINESS WORKFLOWS

## 18.1 Purpose

Some users learn best by performing actual tasks with guidance.

Doku should support guided workflows.

## 18.2 Example: First Sale

1. Open POS.
2. Search for a product.
3. Add the product to the sale.
4. Review the quantity.
5. Confirm the total.
6. Select an available payment method.
7. Complete the sale.
8. Generate the receipt.

## 18.3 Example: Receive Stock

1. Open Inventory.
2. Select Stock Receiving.
3. Select a supplier.
4. Enter received products.
5. Confirm quantities.
6. Review costs.
7. Save the receiving record.
8. Review updated stock.

## 18.4 Example: Printing Job

1. Open Printing Operations.
2. Register a new job.
3. Select the customer.
4. Record job requirements.
5. Prepare a quotation.
6. Confirm customer approval.
7. Send the job to production.
8. Complete quality checks.
9. Mark the job ready.
10. Record collection and payment.

## 18.5 Guided Workflow Controls

Users should be able to:
- Follow instructions.
- View progress.
- Return to previous steps.
- Request explanations.
- Exit safely.

## 18.6 Real Business Data

When a guided workflow uses real business data, all normal business permissions and validation rules apply.

---

# 19. KNOWLEDGE BASE

## 19.1 Purpose

The Knowledge Base stores official Doku documentation and support information.

## 19.2 Content Categories

- Product documentation.
- User guides.
- Administrator guides.
- Troubleshooting articles.
- Release notes.
- Known issues.
- Security guidance.
- Technical documentation.

## 19.3 Content Ownership

DokuAI controls official product documentation.

Businesses may also maintain their own internal operating procedures.

## 19.4 Business Knowledge

A business may create internal guidance such as:
- Cash-handling procedures.
- Stock receiving instructions.
- Printing procedures.
- Customer service standards.
- Opening and closing checklists.

Business-specific material must remain under the business's control.

## 19.5 Knowledge Search

Search should distinguish:
- Official Doku documentation.
- Business-created documentation.
- AI-generated suggestions.

---

# 20. TRAINING MATERIALS

## 20.1 Written Guides

Step-by-step instructions with clear language.

## 20.2 Visual Guides

Screenshots and annotated interface explanations.

## 20.3 Video Guides

Short demonstrations for common activities.

## 20.4 Interactive Lessons

Lessons that allow users to practise safely.

## 20.5 Quick Reference Guides

Short reference material for frequent operations.

Examples:
- POS quick guide.
- Stock receiving guide.
- Printing operator guide.
- Daily closing guide.

## 20.6 Local Business Examples

Training should use realistic examples.

For the initial stationery and printing profile, examples may include:
- Selling exercise books.
- Receiving printer paper.
- Recording photocopy jobs.
- Printing customer documents.
- Reconciling daily sales.

---

# 21. EMPLOYEE TRAINING AND ASSESSMENT

## 21.1 Purpose

Help employees understand their assigned responsibilities.

## 21.2 Training Assignment

Managers may assign learning paths according to organisational policy.

## 21.3 Knowledge Checks

Lessons may include questions to confirm understanding.

## 21.4 Practical Exercises

Examples:
- Register a sample sale.
- Add a sample product.
- Receive demonstration stock.
- Create a demonstration printing job.

## 21.5 Assessment Results

Record:
- Assigned training.
- Completion.
- Assessment result.
- Completion date.
- Training content version.

## 21.6 Competency

Training completion is evidence of participation, not an automatic guarantee of workplace competency.

Business managers remain responsible for determining whether employees are ready for operational duties.

## 21.7 No Automatic Permission Changes

Training results must not automatically grant financial, administrative or approval permissions.

---

# 22. BUSINESS OWNER TRAINING

## 22.1 Purpose

Owners should understand how to operate and supervise their business through Doku.

## 22.2 Training Areas

### Business Overview

Understanding the Command Centre.

### Daily Operations

Monitoring sales, inventory and printing work.

### Financial Management

Understanding cash flow, expenses, receivables and reports.

### Workforce Management

Creating employees and assigning roles.

### Business Intelligence

Understanding reports, trends and alerts.

### Security

Managing permissions, backups and business data.

### Growth

Understanding business performance and future expansion capabilities.

## 22.3 Owner Learning Path

Doku should recommend a practical sequence rather than presenting every topic at once.

---

# 23. OFFLINE LEARNING

## 23.1 Purpose

Doku is designed for local-first operation.

Learning materials should remain available even when internet connectivity is unavailable.

## 23.2 Offline Resources

V1 should support locally stored:
- Help articles.
- Basic guides.
- Setup instructions.
- Troubleshooting documentation.

## 23.3 Online Resources

Optional online content may include:
- Updated tutorials.
- Videos.
- New feature guides.
- External support resources.

## 23.4 AI Availability

Cloud-based AI assistance may be unavailable offline.

Local assistance may be available only where an appropriate local model has been installed and configured.

## 23.5 Clear Status

Doku must distinguish offline learning resources from services that require connectivity.

---

# 24. ACCESSIBILITY AND LOCALISATION

## 24.1 Language

The learning system should support multiple languages as the product develops.

## 24.2 Plain Language

Use simple explanations and avoid unnecessary technical terminology.

## 24.3 Visual Guidance

Use icons, diagrams and examples where they improve understanding.

## 24.4 Accessibility

Support:
- Adjustable text size.
- Keyboard navigation.
- Readable contrast.
- Screen-reader compatibility where supported.
- Clear interaction states.

## 24.5 Regional Adaptation

Examples and terminology should be adaptable to local business practices.

For Papua New Guinea deployments, Doku should consider appropriate local terminology, currencies, date formats and business examples.

Actual legal, tax and regulatory guidance must be verified independently.

---

# 25. TRAINING PROGRESS AND COMPETENCY

## 25.1 Training Records

Maintain records of:
- Assigned learning paths.
- Started lessons.
- Completed lessons.
- Assessment attempts.
- Completion dates.

## 25.2 User Dashboard

Users may view their own training progress.

## 25.3 Manager Dashboard

Authorised managers may view relevant employee training progress.

## 25.4 Privacy

Training progress must not become covert employee surveillance.

Collect only information needed for legitimate training administration.

## 25.5 Retention

Training records should follow business retention policies and applicable legal requirements.

---

# 26. NOTIFICATIONS AND LEARNING RECOMMENDATIONS

## 26.1 Purpose

Notify users about relevant learning opportunities.

## 26.2 Examples

- New employee onboarding.
- Assigned training.
- Updated feature instructions.
- Incomplete business setup.
- Important security guidance.

## 26.3 Recommendation Logic

Recommendations may consider:
- Role.
- Active modules.
- Recent user activity.
- Onboarding stage.
- Software version.

## 26.4 Notification Controls

Users should be able to manage nonessential learning notifications.

Operational and security alerts must remain governed by their respective policies.

---

# 27. HELP AND SUPPORT CENTRE

## 27.1 Purpose

Provide one location for obtaining assistance.

## 27.2 Main Areas

- Search Help.
- Browse Documentation.
- Learning Centre.
- Ask Doku.
- Troubleshooting.
- Diagnostics.
- Support Contact.
- Release Notes.

## 27.3 Support Categories

- Application problems.
- Installation problems.
- Printing problems.
- Scanner problems.
- Database problems.
- Backup and recovery.
- Account access.
- Business workflow questions.

## 27.4 Support Information

When contacting support, users may generate a diagnostic report.

The report must be reviewed for sensitive information before it is shared.

---

# 28. TROUBLESHOOTING ASSISTANT

## 28.1 Purpose

Help users identify and resolve common problems.

## 28.2 Troubleshooting Process

Identify Problem
      |
      v
Collect Relevant Diagnostics
      |
      v
Check Known Causes
      |
      v
Suggest Safe Actions
      |
      v
User Reviews Action
      |
      v
Execute or Escalate
      |
      v
Verify Result

## 28.3 Examples

### Printer Not Responding

Check:
- Printer connection.
- Operating system printer status.
- Print queue.
- Selected printer.
- Driver availability.

### Doku Cannot Open

Check:
- Application status.
- Local backend status.
- Database availability.
- Relevant diagnostic logs.

### Import Failed

Check:
- File format.
- Required fields.
- Validation errors.
- Import permissions.

## 28.4 Safe Troubleshooting

Doku must not recommend destructive actions without explaining the consequences.

It must not delete business data to resolve an ordinary application error.

## 28.5 Evidence-Based Diagnosis

Distinguish confirmed findings from possible causes.

---

# 29. SUPPORT ESCALATION

## 29.1 Purpose

Some problems cannot be resolved through self-service assistance.

## 29.2 Escalation Options

Depending on the available support arrangements:
- Business administrator.
- Local IT support.
- DokuAI support.
- Approved service provider.

## 29.3 Support Package

A user may prepare a support package containing:
- Doku version.
- Operating environment.
- Error reference.
- Relevant diagnostic information.
- Steps to reproduce the issue.

## 29.4 Privacy Review

Before sharing a support package, the user must be able to review its contents.

Exclude unnecessary:
- Customer records.
- Financial records.
- Passwords.
- Authentication tokens.
- Private business documents.

## 29.5 Support Case Tracking

Future support services may provide case identifiers, status updates and resolution history.

---

# 30. SECURITY AND PRIVACY

## 30.1 Access Control

Learning content must respect the user's access permissions.

## 30.2 Business Isolation

One business must not access another business's private learning or operational information.

## 30.3 AI Privacy

AI assistance must follow the Doku privacy architecture.

## 30.4 Training Data

Business records must not automatically become AI training material.

## 30.5 Support Privacy

Diagnostic information must be minimised and reviewed before external sharing.

## 30.6 Administrative Controls

Only authorised administrators may manage organisation-wide training assignments and internal knowledge content.

---

# 31. ADMINISTRATION AND CONTENT MANAGEMENT

## 31.1 Purpose

DokuAI needs a controlled way to create and maintain official learning material.

## 31.2 Content Management

The system should support:
- Article creation.
- Lesson creation.
- Guided tour definitions.
- Role-based learning paths.
- Version management.
- Publication.
- Retirement of outdated content.

## 31.3 Content Versioning

Every official learning resource should identify:
- Content identifier.
- Version.
- Supported Doku versions.
- Publication date.
- Review status.

## 31.4 Business-Specific Content

Businesses may create internal knowledge resources according to their permissions.

## 31.5 Content Review

Official documentation must be reviewed when significant product changes occur.

---

# 32. TESTING AND QUALITY ASSURANCE

## 32.1 Onboarding Tests

Verify:
- First-run setup.
- Owner account creation.
- Business profile selection.
- Configuration.
- Save and resume.
- Activation.

## 32.2 Training Tests

Verify:
- Learning path assignment.
- Lesson completion.
- Progress tracking.
- Role-based recommendations.
- Content version compatibility.

## 32.3 Contextual Help Tests

Verify:
- Correct help content.
- Correct screen context.
- Permission enforcement.
- Offline access.

## 32.4 AI Assistance Tests

Verify:
- Correct explanations.
- Safe action proposals.
- Permission checks.
- Accurate system information.
- Appropriate failure handling.

## 32.5 Accessibility Tests

Verify:
- Text scaling.
- Keyboard navigation.
- Readability.
- Clear status indicators.

## 32.6 Privacy Tests

Verify that:
- Restricted users cannot access unauthorised help context.
- Diagnostic exports exclude secrets.
- Business knowledge remains isolated.

---

# 33. ACCEPTANCE CRITERIA

The V1 onboarding and learning system is acceptable when:

## Onboarding

- A new installation can be configured.
- An owner account can be established.
- A business profile can be selected.
- Setup progress is saved.
- Users can resume setup.

## Learning

- Basic learning resources are available.
- Product tours can be started and skipped.
- Contextual help is available.
- Role-based learning paths can be assigned.

## Assistance

- Doku Assistant can explain supported features.
- Troubleshooting guidance is available.
- AI failure does not disable ordinary help.

## Administration

- Training content can be versioned.
- Training progress can be recorded.
- Managers can access authorised training information.

## Security

- Training does not grant permissions.
- Help respects access controls.
- Sensitive business information is protected.

## Offline

- Essential help documentation remains available offline.

---

# 34. IMPLEMENTATION ROADMAP

## PHASE 1 — FIRST-RUN ONBOARDING

Implement:
- Welcome screen.
- Owner account creation.
- Business identity.
- Business profile selection.
- Regional settings.
- Save and resume.

Deliverable:
Functional first-run onboarding.

## PHASE 2 — BUSINESS SETUP

Implement:
- Configuration assistant.
- Product and service setup.
- Basic employee setup.
- Setup checklists.
- Activation summary.

Deliverable:
Guided business configuration.

## PHASE 3 — HELP SYSTEM

Implement:
- Help Centre.
- Search.
- Contextual help.
- Basic documentation.
- Offline help resources.

Deliverable:
Self-service help environment.

## PHASE 4 — GUIDED LEARNING

Implement:
- Product tours.
- Role-based learning paths.
- Interactive lessons.
- Training progress.

Deliverable:
Basic training environment.

## PHASE 5 — DOKU AI ASSISTANCE

Implement:
- Explain Mode.
- Guide Mode.
- Contextual assistance.
- Troubleshooting guidance.
- Permission-aware action preparation.

Deliverable:
Doku AI Learning Assistant.

## PHASE 6 — ADVANCED LEARNING

Future capabilities:
- Video learning library.
- Advanced assessments.
- Business-specific training.
- Training analytics.
- Advanced knowledge management.
- Multi-language learning resources.
- Organisational training programmes.

Deliverable:
Expanded Doku Learning Environment.

---

# FINAL PRODUCT PRINCIPLES

1. Doku must be approachable for users with limited technical experience.
2. Onboarding must guide rather than overwhelm.
3. Learning should happen naturally during work.
4. Training must adapt to user responsibilities.
5. Users must control optional guidance.
6. Doku AI must explain and assist without inventing facts.
7. Training completion must never automatically grant business permissions.
8. Essential learning resources should work offline.
9. Business-specific knowledge must remain under business control.
10. Doku must support continuous learning as the business grows.

The goal is not simply to teach people how to use software.

The goal is to help people become confident in operating and managing their businesses through Doku.

END OF DOCUMENT

DOKUAI
DOKU V1 USER ONBOARDING, TRAINING AND HELP SYSTEM SPECIFICATION
