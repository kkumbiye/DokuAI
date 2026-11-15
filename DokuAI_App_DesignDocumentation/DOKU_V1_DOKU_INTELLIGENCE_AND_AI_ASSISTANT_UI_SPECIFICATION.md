Continuing with the next document: **Doku Intelligence and AI Assistant UI Specification**.

This specification defines the intelligence experience users interact with throughout Doku. It establishes how users communicate with Doku, request assistance, delegate work, monitor AI activities and receive intelligent recommendations without needing to understand the underlying AI infrastructure.

It also distinguishes the global Doku Assistant from specialised AI agents, DIP and DAIS.

**Filename:** `DOKU_V1_DOKU_INTELLIGENCE_AND_AI_ASSISTANT_UI_SPECIFICATION.md`

# **DOKU V1 DOKU INTELLIGENCE AND AI ASSISTANT UI SPECIFICATION**

```
# Doku V1 Doku Intelligence and AI Assistant UI Specification

**Product:** Doku
**Company:** DokuAI
**Document:** Doku Intelligence and AI Assistant UI Specification
**Version:** 1.0
**Status:** Proposed UI Specification
**Platform:** Doku V1 Desktop
**Primary UI Framework:** KivyMD
**Backend:** Django + Django REST Framework
**Intelligence Infrastructure:** DokuAI Intelligence Platform (DIP)
**Execution Architecture:** Doku Autonomous Intelligence System (DAIS)

---

# 1. Purpose

Doku Intelligence is the user-facing intelligence
experience across the Doku ecosystem.

It provides a consistent way for users to
communicate with Doku, request assistance,
understand business information, create content,
solve problems and delegate authorised tasks.

Rather than treating AI as a separate application,
Doku integrates intelligence into the entire
operating environment.

Users should be able to interact with Doku through:

- Conversational text.
- Voice interaction.
- Contextual assistance.
- Direct commands.
- AI-assisted workflows.
- Intelligent recommendations.
- Task delegation.
- Specialised AI agents.

Doku Intelligence must make advanced AI
capabilities accessible to ordinary business
users while preserving user control, privacy,
security and accountability.

## 1.1 Primary Objectives

1. Provide a unified Doku Assistant.
2. Support natural-language interaction.
3. Provide contextual assistance within Doku.
4. Support text and voice interaction.
5. Explain business information.
6. Help users navigate Doku.
7. Assist with business operations.
8. Support document and creative production.
9. Coordinate approved AI tasks.
10. Provide visibility into AI execution.
11. Support specialised AI agents.
12. Explain recommendations and decisions.
13. Maintain continuity across permitted interactions.
14. Respect user permissions and business data boundaries.

## 1.2 Core Design Principle

**Doku Intelligence should make the entire Doku
environment easier to understand and operate,
without taking control away from the user.**

## 1.3 Important Distinction

Doku Intelligence is the user-facing intelligence
experience.

It is not the same as:

- DokuAI Intelligence Platform (DIP).
- Doku Autonomous Intelligence System (DAIS).
- Doku Agent Studio.
- Individual business AI agents.
- The underlying AI models.

These systems work together but have different
responsibilities.

---

# 2. Doku Intelligence Architecture

The user-facing intelligence experience must
integrate with the established Doku architecture.

## 2.1 Architecture Relationship

                    USER
                      |
                      v
             DOKU INTELLIGENCE UI
                      |
          +-----------+-----------+
          |                       |
          v                       v
   Global Assistant        Contextual Assistant
          |                       |
          +-----------+-----------+
                      |
                      v
             INTELLIGENCE GATEWAY
                      |
                      v
          DOKU ORCHESTRATION LAYER
                      |
          +-----------+-----------+
          |                       |
          v                       v
         DIP                     DAIS
   Model Intelligence       Task Coordination
          |                       |
          +-----------+-----------+
                      |
                      v
             AUTHORISED DOKU SERVICES
                      |
                      v
             BUSINESS RESULTS

The diagram is conceptual.

DIP provides model and intelligence services.

DAIS coordinates authorised agent and workflow
execution.

Doku Platform Core provides identity, organisation,
authority, data, trust and other foundational
services.

## 2.2 Responsibility Boundaries

### Doku Intelligence UI

Responsible for:

- User interaction.
- Conversational experience.
- Context presentation.
- Assistant responses.
- Task visibility.
- Approval presentation.
- User feedback.

### DIP

Responsible for:

- Model selection.
- Model routing.
- Model execution.
- Intelligence workflows.
- Model evaluation.
- AI resource management.
- Privacy-aware intelligence access.

### DAIS

Responsible for:

- Agent execution coordination.
- Task planning and orchestration.
- Workflow execution.
- Execution state.
- Checkpoints.
- Recovery.
- Delegated work coordination.

### Doku Platform Core

Responsible for:

- User identity.
- Organisation context.
- Authority validation.
- Data access.
- Security.
- Trust.
- Configuration.

### Business Services

Responsible for authoritative business operations.

For example:

- Finance calculates and records financial transactions.
- Inventory maintains stock records.
- POS records sales.
- Customer Centre manages customer information.
- Procurement manages purchasing records.

AI must not replace these authoritative services.

---

# 3. Doku Intelligence Experience

Doku Intelligence should feel like a natural
part of the Doku operating environment.

Users should not need to leave their current
workspace to ask Doku for help.

## 3.1 Global Assistant Access

The Doku Assistant should be accessible
throughout the desktop application.

Primary access points:

1. Global Assistant button.
2. Command Bar.
3. Keyboard shortcut.
4. Contextual Assistant button.
5. Voice interaction control.
6. Selected-content action menu.
7. Notifications and intelligence briefings.

## 3.2 Global Assistant Button

The global Assistant button should remain
accessible within the established Doku shell.

Selecting it opens the Assistant Panel.

The panel should support:

- Conversational interaction.
- Text input.
- Voice input.
- Conversation history.
- Suggested actions.
- Context awareness.
- Task monitoring.
- File attachments where supported.

## 3.3 Assistant Presentation

Users should be able to select how Doku
appears and communicates.

Supported presentation preferences:

- Male voice presentation.
- Female voice presentation.
- Neutral voice presentation.
- Text-only interaction.
- Voice-enabled interaction.
- Preferred language.
- Response style.
- Voice speed.
- Assistant appearance.

These preferences affect presentation only.

They must never change the assistant's
capabilities, permissions or authority.

## 3.4 Assistant Personality

Doku should support configurable communication
styles.

Examples:

- Professional.
- Friendly.
- Concise.
- Detailed.
- Teaching-oriented.
- Business advisory.

The underlying intelligence and security
policies remain unchanged.

---

# 4. Global Doku Assistant Panel

The Global Assistant Panel is the primary
conversational interface.

## 4.1 Default Layout

----------------------------------------------------------------
| DOKU ASSISTANT                         CONVERSATION SETTINGS  |
|--------------------------------------------------------------|
| Conversation History                                         |
|                                                              |
| User: Explain today's business performance.                  |
|                                                              |
| Doku: Your business recorded ...                             |
|                                                              |
| Evidence and Sources                                         |
|                                                              |
| Suggested Actions                                            |
|                                                              |
|--------------------------------------------------------------|
| Context: Finance Centre                                      |
|--------------------------------------------------------------|
| Ask Doku anything...                          [Voice] [Send]  |
----------------------------------------------------------------

The panel should be resizable and detachable
through Workspace Manager.

## 4.2 Main Regions

### Conversation Header

Displays:

- Assistant identity.
- Current conversation.
- Context.
- Model or capability indicator where useful.
- Conversation controls.

### Conversation Area

Displays messages, generated results,
attachments and task information.

### Evidence Area

Provides supporting information when
the response depends on business records
or retrieved information.

### Suggested Actions

Displays relevant actions users may choose
to perform.

### Input Area

Supports text, voice and supported attachments.

## 4.3 Conversation Controls

- New conversation.
- Rename conversation.
- Search conversation.
- Archive conversation.
- Clear current conversation.
- Copy response.
- Provide feedback.
- View supporting evidence.
- Open related Doku workspace.

Conversation retention and deletion must
follow Doku's privacy and data lifecycle
policies.

---

# 5. Conversational Interaction

Doku should support natural conversation
without requiring users to memorise commands.

## 5.1 General Interaction

Users may ask:

- Questions.
- Requests.
- Explanations.
- Instructions.
- Recommendations.
- Comparisons.
- Summaries.
- Planning requests.

Example:

"How much did we sell today?"

Doku should understand the business context,
identify the correct authorised data source
and return a traceable result.

## 5.2 Contextual Conversation

Conversation context may include:

- Current workspace.
- Selected branch.
- Selected customer.
- Selected product.
- Current transaction.
- Selected document.
- Current task.
- Active reporting period.

Context must be explicitly bounded.

The Assistant should not assume that every
record visible in one workspace is automatically
available in another context.

## 5.3 Context Indicator

The interface should show which context
Doku is using.

Examples:

Context: Finance Centre
Branch: Main Branch
Period: Current Month

Or:

Context: Customer Centre
Customer: Selected Customer
Record: Customer Profile

Users should be able to inspect and change
the active context.

## 5.4 Context Confirmation

For sensitive or consequential requests,
Doku should confirm relevant context.

Example:

User:
"Show me the outstanding balance."

Doku:
"Do you mean the selected customer's
outstanding balance?"

The Assistant should avoid acting on
ambiguous context when an incorrect
interpretation could cause harm.

## 5.5 Conversation Continuity

Doku may maintain conversation context
according to user preferences and
organisational policies.

It should distinguish:

- Current conversation context.
- Saved user preferences.
- Approved business knowledge.
- Task execution state.
- Historical records.

Conversation memory must not be treated
as an authoritative accounting or business record.

---

# 6. Command Bar Intelligence

The Doku Command Bar provides fast access
to application navigation and actions.

It should support both direct commands
and natural-language requests.

## 6.1 Command Bar Examples

"Open Finance Centre."

"Find customer John."

"Show today's printing jobs."

"Create a new inventory product."

"Explain why stock is low."

"Prepare a sales report."

## 6.2 Command Classification

Doku should identify whether a request is:

- Navigation.
- Information retrieval.
- Explanation.
- Content creation.
- Record preparation.
- Workflow initiation.
- Task delegation.
- Consequential business action.

## 6.3 Command Preview

Before executing a consequential action,
Doku should display a preview.

The preview should contain:

- Intended action.
- Target record.
- Relevant values.
- Expected outcome.
- Permission status.
- Required approval.

The user should be able to review or cancel.

## 6.4 Direct Navigation

Navigation commands may open a workspace
when the user has access.

Doku must not use navigation as a way
to bypass access restrictions.

---

# 7. Contextual Intelligence

Contextual Intelligence provides assistance
within individual Doku workspaces.

It allows users to work directly with
Doku rather than constantly switching
between the application and a separate
chat interface.

## 7.1 Contextual Assistant Behaviour

The assistant should understand:

- Which workspace is active.
- Which operation is being performed.
- Which record is selected.
- Which actions are available.
- Which permissions apply.

## 7.2 Finance Centre Examples

"Explain this expense."

"Show me overdue customer accounts."

"Why does this report differ from last month?"

"Prepare a cash flow summary."

The Assistant must use authoritative Finance
services for financial calculations.

## 7.3 Inventory Centre Examples

"Which products are nearly out of stock?"

"Explain this stock adjustment."

"Prepare a reorder recommendation."

"Show products with unusual stock movement."

## 7.4 Printing Centre Examples

"Check this document before printing."

"Explain the print settings."

"Estimate the printing cost."

"Why is this job delayed?"

## 7.5 Customer Centre Examples

"Summarise this customer's purchase history."

"Show outstanding customer enquiries."

"Draft a response to this complaint."

Sensitive customer information must remain
within authorised data access boundaries.

## 7.6 Creative Studio Examples

"Improve the layout."

"Make this document more professional."

"Create a business flyer."

"Explain the selected design element."

AI-generated changes must remain reviewable
and editable.

## 7.7 Contextual Assistant Controls

The contextual panel should support:

- Ask about selected content.
- Explain current screen.
- Suggest improvements.
- Prepare an action.
- Open related information.
- Generate a report.
- Create a linked task.

All actions remain subject to permission
and authority validation.

---

# 8. Voice Interaction

Doku should support voice as an additional
interaction method.

Voice must complement, not replace,
text and direct UI interaction.

## 8.1 Voice Controls

- Start listening.
- Stop listening.
- Pause.
- Resume.
- Cancel.
- Replay supported spoken response.
- Select input device.
- Select output device.
- Adjust voice speed.
- Select language.

## 8.2 Voice Interaction Modes

### Push-to-Talk

The user activates voice capture manually.

### Continuous Conversation

Where supported and explicitly enabled,
the user can maintain a voice conversation.

### Voice Dictation

The user speaks and Doku converts speech
into text for review.

### Spoken Response

Doku reads a response aloud.

## 8.3 Voice Interaction Safety

Doku must distinguish between:

- Spoken questions.
- Dictated content.
- Explicit action requests.
- Background speech.

Consequential actions must not be executed
merely because Doku hears a phrase that
resembles a command.

## 8.4 Confirmation

Sensitive operations should require
an explicit confirmation step.

For example:

"You're asking me to prepare a supplier
payment. I can prepare it for review,
but it requires authorised approval."

Voice confirmation must not bypass
required authentication or approval.

## 8.5 Accessibility

Voice interaction must not be mandatory.

Users should be able to perform all
essential supported tasks through
accessible text and direct controls.

---

# 9. Doku Task Delegation

Users should be able to delegate work
to Doku rather than only asking questions.

The interface must distinguish a conversational
response from an actual task execution.

## 9.1 Task Request

Example:

"Prepare a report of this month's sales
and identify the best-selling products."

Doku should interpret the request and
present a task plan.

## 9.2 Task Plan Preview

The preview should contain:

- Task title.
- Description.
- Steps.
- Required data.
- Intended services.
- Expected output.
- Estimated resource requirements where available.
- Permission requirements.
- Approval requirements.

## 9.3 Task Approval

Users may:

- Accept task plan.
- Edit task plan.
- Cancel.
- Request clarification.

Task execution begins only after
the required authorisation is obtained.

## 9.4 Task Centre

Doku Intelligence should provide access
to the central Doku Task Centre.

The Task Centre should show:

- My Tasks.
- Assigned Tasks.
- AI Tasks.
- Running Tasks.
- Awaiting Approval.
- Completed Tasks.
- Failed Tasks.
- Cancelled Tasks.

## 9.5 Task Lifecycle

Received
   |
   v
Interpreting
   |
   v
Planning
   |
   v
Authorising
   |
   v
Queued
   |
   v
Executing
   |
   v
Validating
   |
   +----> Awaiting Approval
   |               |
   |               v
   |          Authorised
   |               |
   +---------------+
   |
   v
Completed

Other states:

- Failed.
- Cancelled.
- Suspended.
- Timed Out.
- Awaiting Dependency.

## 9.6 Task Detail Screen

Each task should display:

- Task ID.
- Requesting user.
- Assigned agent or service.
- Task description.
- Execution plan.
- Current status.
- Start time.
- Completion time.
- Progress.
- Outputs.
- Errors.
- Approval records.
- Related business records.
- Activity history.

## 9.7 Task Cancellation

Users with the necessary authority may
cancel tasks where cancellation is supported.

Cancellation must not be presented as
reversal of completed operations.

If part of a workflow has already completed,
Doku must explain what has and has not
been completed.

---

# 10. AI Execution Visibility

Doku must make AI activity understandable.

Users should never be left wondering
whether Doku is thinking, waiting, executing
or has actually completed a task.

## 10.1 Execution Status

The interface should distinguish:

- Understanding request.
- Preparing plan.
- Checking permissions.
- Waiting for approval.
- Executing task.
- Validating result.
- Waiting for external service.
- Completed.
- Failed.

## 10.2 Execution Timeline

The timeline should show meaningful
execution events.

Example:

10:00 — Request received.
10:00 — Request interpreted.
10:01 — Task plan prepared.
10:01 — Permissions validated.
10:02 — Inventory information retrieved.
10:02 — Report generated.
10:03 — Result validated.
10:03 — Task completed.

These are illustrative timestamps.

The UI must show actual recorded events,
not invented progress.

## 10.3 Execution Evidence

Where relevant, show:

- Data sources used.
- Services accessed.
- Agent identity.
- Model or capability category.
- Workflow version.
- Permission checks.
- Approval records.
- Output files.
- Related transactions.

Sensitive implementation details and
credentials must never be exposed.

## 10.4 Execution Errors

Error messages should explain:

1. What failed.
2. Which stage failed.
3. Whether any changes were completed.
4. Whether retry is safe.
5. What the user can do next.

The system must distinguish an execution
failure from a completed action whose
confirmation message was delayed.

---

# 11. Doku Intelligence Briefings

Doku should provide useful summaries of
important business information.

Briefings should be evidence-based and
relevant to the user's role.

## 11.1 Briefing Types

- Daily Business Briefing.
- Financial Briefing.
- Operations Briefing.
- Inventory Briefing.
- Customer Service Briefing.
- Workforce Briefing.
- Marketing Briefing.
- System Health Briefing.

## 11.2 Briefing Structure

Each briefing should include:

### Summary

A concise explanation of the situation.

### Important Findings

Relevant observations supported by records.

### Risks and Attention

Issues that may require investigation.

### Opportunities

Potential improvements.

### Recommended Actions

Actions the user may consider.

### Evidence

Sources, reporting period and relevant
calculation methods.

## 11.3 Role-Aware Briefings

Business Owner:

- Overall business performance.
- Financial position.
- Operational risks.
- Pending approvals.
- Growth opportunities.

Branch Manager:

- Branch performance.
- Workforce activity.
- Stock concerns.
- Customer service.
- Operational exceptions.

Finance Manager:

- Cash position.
- Receivables.
- Payables.
- Reconciliation.
- Financial reporting.

Employees:

- Assigned tasks.
- Relevant operational information.
- Work instructions.
- Pending actions.

## 11.4 Briefing Accuracy

Doku must identify:

- Missing information.
- Stale information.
- Estimated values.
- Incomplete reporting periods.
- Unavailable data sources.

A briefing must not present an estimate
as a confirmed business result.

---

# 12. Recommendations and Decision Support

Doku Intelligence should help users make
better decisions by presenting evidence,
options and possible consequences.

## 12.1 Recommendation Structure

Each recommendation should include:

- Recommendation title.
- Explanation.
- Supporting evidence.
- Expected benefit.
- Risks.
- Assumptions.
- Uncertainty.
- Suggested next action.

## 12.2 Recommendation Types

- Operational improvement.
- Inventory optimisation.
- Purchasing recommendation.
- Financial planning.
- Customer retention.
- Marketing opportunities.
- Workforce coordination.
- Business growth.

## 12.3 Recommendation Lifecycle

Generated
   |
   v
Presented
   |
   +----> Accepted
   |
   +----> Rejected
   |
   +----> Modified
   |
   +----> Deferred
   |
   v
Outcome Review

Doku should distinguish an accepted
recommendation from an executed action.

## 12.4 Recommendation Feedback

Users may provide feedback:

- Useful.
- Not useful.
- Incorrect.
- Missing information.
- Not applicable.
- Already completed.

Feedback should support evaluation
without automatically granting the model
additional authority.

---

# 13. Doku Document and File Intelligence

Doku Intelligence should assist users
with business documents and files.

## 13.1 Supported Assistance

- Document summarisation.
- Document classification.
- Information extraction.
- OCR assistance.
- File naming recommendations.
- Document comparison.
- Data extraction.
- Report preparation.
- Document generation.

## 13.2 File Review

When a user selects a file, Doku should
provide relevant actions.

Examples:

- Summarise.
- Extract information.
- Identify document type.
- Find important dates.
- Convert into a report.
- Prepare a response.
- Compare with another document.

## 13.3 Source Integrity

Extracted information must preserve
references to the source document.

Where extraction is uncertain, Doku should
show that uncertainty.

## 13.4 Privacy

Files must remain within the authorised
business data environment.

External AI processing must follow
the applicable Privacy Gateway policies
and user permissions.

The Assistant must not silently upload
private business files to an external provider.

---

# 14. Doku Creative Intelligence

Creative Intelligence connects the Assistant
with Doku Creative Studio.

## 14.1 Creative Assistance

- Writing.
- Editing.
- Formatting.
- Graphic design assistance.
- Image generation.
- Image editing.
- Document layout.
- Presentation creation.
- Design review.
- Print preparation.

## 14.2 Creative Modes

### AI Creation Mode

Doku takes the lead in producing
the requested creative output.

### Manual Creative Mode

The user controls the work and asks
Doku for assistance when needed.

## 14.3 Live AI Creation

Where supported, users should be able
to observe AI making genuine changes
inside the editable workspace.

The interface should provide:

- Live activity.
- Action Timeline.
- Pause.
- Resume.
- Stop.
- Undo.
- Redo.
- Accept changes.
- Reject changes.

## 14.4 Creative Output Integrity

AI-generated content should remain
editable wherever the underlying format
supports editing.

The Assistant must not claim that a
non-editable output is a fully editable
source document.

---

# 15. Specialised AI Agents

Doku Intelligence provides the primary
user interaction point for specialised
business agents.

Examples:

- Business Manager Agent.
- Finance Agent.
- Inventory Agent.
- Procurement Agent.
- Customer Service Agent.
- Marketing Agent.
- Creative Agent.
- Operations Agent.
- Administration Agent.
- Device Management Agent.

## 15.1 Agent Invocation

Users may request an agent by:

- Selecting it from an agent directory.
- Mentioning its function in conversation.
- Using a contextual workspace action.
- Delegating an approved task.

## 15.2 Agent Identity

When an agent performs work, the interface
must identify the agent responsible.

It must not present an agent's work as
an employee's independent action.

## 15.3 Agent Handover

Doku may transfer a task to a specialised
agent where appropriate.

The handover should preserve:

- Original request.
- Relevant context.
- Required output.
- Permission boundaries.
- Task reference.
- Accountability.

## 15.4 Multi-Agent Coordination

Where several agents participate in a task,
the interface should show their responsibilities
and execution relationships.

The system must not allow delegated agents
to inherit unrestricted permissions.

---

# 16. Assistant Conversations and History

Conversation history should help users
continue work without losing context.

## 16.1 Conversation Directory

Display:

- Conversation title.
- Last activity.
- Workspace context.
- Conversation owner.
- Status.
- Sharing scope.

## 16.2 Conversation Categories

- Personal.
- Business.
- Department.
- Task-related.
- Creative.
- Research.
- Archived.

## 16.3 Conversation Search

Search should support:

- Keywords.
- Date range.
- Workspace.
- Task reference.
- Conversation category.

Search results must respect user permissions.

## 16.4 Conversation Sharing

Sharing should be controlled.

Possible scopes:

- Private.
- Selected users.
- Department.
- Organisation.

Sharing a conversation must not grant
access to underlying business records
that the recipient cannot otherwise access.

## 16.5 Conversation and Business Records

Conversations are not substitutes for
authoritative business records.

When Doku prepares a financial transaction,
customer update or operational record,
the resulting record must be stored
through the relevant business service.

---

# 17. Doku Intelligence Settings

Users should be able to configure their
intelligence experience.

## 17.1 Assistant Preferences

- Assistant appearance.
- Voice presentation.
- Language.
- Response style.
- Response detail.
- Voice speed.
- Default Assistant Panel behaviour.

## 17.2 Interaction Preferences

- Text.
- Voice.
- Push-to-talk.
- Contextual suggestions.
- Confirmation preferences.
- Notification preferences.

Mandatory security confirmations
cannot be disabled through user preferences.

## 17.3 Context Preferences

- Current workspace context.
- Selected business context.
- Conversation continuity.
- Approved saved preferences.
- Context-sharing controls.

## 17.4 AI Provider Preferences

Where the organisation permits, administrators
may configure approved intelligence providers.

The interface should display:

- Available provider.
- Model capability category.
- Availability.
- Data handling policy.
- Cost or usage information where available.

Ordinary users must not be able to bypass
organisation-level provider restrictions.

## 17.5 Usage Information

Where available, display:

- AI requests.
- Task executions.
- Usage by capability.
- Estimated cost.
- Resource consumption.
- Usage limits.

Estimated usage costs must be distinguished
from final provider billing.

---

# 18. Privacy and Security

Doku Intelligence must follow Doku's
established security and privacy architecture.

## 18.1 Identity

All requests must be associated with
an authenticated identity.

This includes requests originating from
agents and system workflows.

## 18.2 Authority

The Authority Service determines whether
a requested operation is permitted.

The Assistant cannot grant itself authority.

## 18.3 Privacy Gateway

The Privacy Gateway controls information
sent to external intelligence providers.

It must apply the configured business
data policies.

## 18.4 Data Isolation

Business data must remain isolated
between organisations.

Shared intelligence infrastructure must
not result in cross-business data exposure.

## 18.5 Prime Privacy Boundary

Doku Prime must not receive unrestricted
private customer business data.

Only approved technical or operational
telemetry may be transferred under
the established privacy policies.

## 18.6 Sensitive Information

The interface should identify when a request
involves sensitive or restricted information.

Access must be checked by the relevant
authoritative services.

## 18.7 Auditability

Significant AI operations should record:

- Requesting identity.
- Assistant or agent identity.
- Task reference.
- Relevant service.
- Permission decision.
- Approval decision.
- Execution result.
- Timestamp.

Audit records must not expose secrets
or unnecessary sensitive content.

---

# 19. Error and Recovery States

The Assistant must handle failures
in a clear and useful manner.

## 19.1 Model Unavailable

Display:

- Service unavailable.
- Whether local assistance remains available.
- Whether the request can be retried.

## 19.2 Business Service Unavailable

Explain which business service could not
provide the required information.

Do not invent missing results.

## 19.3 Permission Denied

Explain that the user or agent does not
have authority to perform the requested action.

Where appropriate, identify the authorised
approval route.

## 19.4 Context Missing

Ask the user for the minimum clarification
needed to proceed.

## 19.5 Task Failure

Show:

- Failure stage.
- Completed steps.
- Incomplete steps.
- Possible consequences.
- Safe recovery options.

## 19.6 Interrupted Execution

The system should recover from interruptions
using durable task state and checkpoints
where supported.

A resumed task must not duplicate
previously completed operations.

---

# 20. Accessibility and Localisation

Doku Intelligence should support users
with different levels of digital experience.

## 20.1 Accessibility

- Keyboard navigation.
- Screen-reader-compatible controls
  where supported.
- Adjustable text sizes.
- Clear status indicators.
- Accessible colour contrast.
- Text alternatives to voice.
- Clear explanations of technical terms.

## 20.2 Language Support

The architecture should support
multiple interface and interaction languages.

Language availability will depend on
validated model and translation support.

## 20.3 Papua New Guinea Context

The interface should be designed to
accommodate regional language and
communication requirements.

Potential future support includes:

- English.
- Tok Pisin.
- Hiri Motu.
- Additional PNG languages where
  reliable language support is available.

Doku must not claim reliable speech
recognition or translation for a language
until it has been evaluated.

## 20.4 Digital Literacy

The Assistant should explain unfamiliar
business and technical concepts in
plain language.

It should support guided instructions
rather than assuming users are experienced
with business software.

---

# 21. KivyMD Component Architecture

Proposed package structure:

doku_desktop/
    features/
        intelligence/
            __init__.py

            screens/
                assistant_home_screen.py
                conversation_screen.py
                conversation_history_screen.py
                task_centre_screen.py
                task_detail_screen.py
                intelligence_briefing_screen.py
                recommendations_screen.py
                intelligence_settings_screen.py
                usage_screen.py

            components/
                assistant_panel.py
                assistant_header.py
                conversation_message.py
                conversation_input.py
                voice_control.py
                context_indicator.py
                evidence_panel.py
                suggested_action_card.py
                task_plan_preview.py
                task_status_card.py
                execution_timeline.py
                intelligence_briefing_card.py
                recommendation_card.py
                agent_handover_card.py
                source_reference_card.py
                assistant_error_panel.py

            dialogs/
                task_confirmation_dialog.py
                context_confirmation_dialog.py
                permission_explanation_dialog.py
                voice_settings_dialog.py
                conversation_sharing_dialog.py

            services/
                intelligence_api_service.py
                conversation_service.py
                task_service.py
                context_service.py
                voice_service.py
                evidence_service.py

            viewmodels/
                assistant_viewmodel.py
                conversation_viewmodel.py
                task_viewmodel.py
                briefing_viewmodel.py

            models/
                conversation.py
                message.py
                task.py
                task_execution.py
                evidence.py
                recommendation.py
                assistant_context.py

The desktop application must communicate
with Django through authorised APIs.

The UI must not directly access model
provider credentials or business databases.

---

# 22. Proposed Backend API Endpoints

Base paths are illustrative.

## 22.1 Conversations

GET    /api/v1/intelligence/conversations/
POST   /api/v1/intelligence/conversations/
GET    /api/v1/intelligence/conversations/{id}/
PATCH  /api/v1/intelligence/conversations/{id}/
POST   /api/v1/intelligence/conversations/{id}/archive/

## 22.2 Messages

GET    /api/v1/intelligence/conversations/{id}/messages/
POST   /api/v1/intelligence/conversations/{id}/messages/

## 22.3 Assistant Requests

POST   /api/v1/intelligence/requests/
GET    /api/v1/intelligence/requests/{id}/

## 22.4 Context

GET    /api/v1/intelligence/context/
POST   /api/v1/intelligence/context/validate/

## 22.5 Tasks

GET    /api/v1/tasks/
POST   /api/v1/tasks/
GET    /api/v1/tasks/{id}/
POST   /api/v1/tasks/{id}/approve/
POST   /api/v1/tasks/{id}/cancel/
POST   /api/v1/tasks/{id}/retry/

## 22.6 Briefings

GET    /api/v1/intelligence/briefings/
GET    /api/v1/intelligence/briefings/{id}/

## 22.7 Recommendations

GET    /api/v1/intelligence/recommendations/
POST   /api/v1/intelligence/recommendations/{id}/feedback/

## 22.8 Usage

GET    /api/v1/intelligence/usage/
GET    /api/v1/intelligence/usage/summary/

All endpoints are proposed.

They must enforce authentication, organisation
scoping, authority checks, validation, audit
requirements and privacy policies.

Streaming responses may be supported through
an appropriate authenticated transport.

Long-running operations must use durable
task records rather than relying solely
on an open connection.

---

# 23. Offline and Local Intelligence

Doku Intelligence should remain useful
when internet connectivity is unavailable.

## 23.1 Local Assistance

Where configured and technically supported,
local intelligence may provide:

- Navigation assistance.
- Help documentation.
- Cached information retrieval.
- Basic document assistance.
- Local task preparation.
- Access to permitted cached business data.

## 23.2 Offline Indicators

The Assistant should identify whether
it is operating through:

- Local Intelligence.
- Connected Intelligence.
- Limited Offline Mode.
- Unavailable Service.

## 23.3 Offline Limitations

The interface must distinguish between
information that is:

- Current.
- Cached.
- Outdated.
- Incomplete.
- Unavailable.

## 23.4 Synchronisation

Requests created offline may be queued
where supported.

Before execution, the system must
revalidate:

- Identity.
- Permissions.
- Context.
- Data availability.
- Authority.
- Relevant record versions.

Offline operation must never be used
to bypass mandatory approvals.

---

# 24. Performance and Responsiveness

Doku Intelligence should feel responsive
without misleading users.

## 24.1 Response States

The UI should distinguish:

- Request submitted.
- Request accepted.
- Model processing.
- Service retrieval.
- Task execution.
- Result validation.
- Response ready.

## 24.2 Long-Running Tasks

Long-running tasks should move into
the Task Centre.

Users should be able to continue working
while tasks execute.

## 24.3 Streaming

Where supported, text responses may
appear progressively.

Streaming text must not be confused
with completed task execution.

## 24.4 Recovery

The interface should recover gracefully
from lost connections and application
restarts.

Conversation messages and task states
must not be lost merely because the
desktop UI closes.

---

# 25. V1 Scope

The first release should provide a useful
and reliable intelligence experience without
attempting to implement every future AI
capability.

## 25.1 Proposed V1 Capabilities

- Global Doku Assistant.
- Text-based conversations.
- Basic conversation history.
- Context-aware assistance.
- Command Bar natural-language assistance.
- Basic document summarisation.
- Basic writing assistance.
- Basic business information explanations.
- Assistant-generated task plans.
- Human confirmation for task execution.
- Basic Task Centre integration.
- Task execution status.
- Basic execution history.
- Evidence and source references where available.
- Configured external AI provider integration.
- Privacy Gateway enforcement.
- Local assistance where supported.
- Basic Assistant preferences.
- Error and recovery states.

## 25.2 V1 Voice Scope

Voice support should be introduced only
where the required speech services are
available and sufficiently reliable.

A practical first implementation may include:

- Push-to-talk.
- Speech-to-text.
- Text-to-speech.
- User-controlled playback.

Continuous voice conversation can be
introduced later.

## 25.3 V1 AI Execution Boundaries

Doku Intelligence should primarily:

- Answer questions.
- Explain information.
- Prepare drafts.
- Summarise records.
- Generate content.
- Create proposed task plans.
- Request authorised execution.

Consequential financial, administrative
and business actions must follow the
relevant approval and authority rules.

## 25.4 Deferred Capabilities

- Advanced persistent personal intelligence.
- Full multi-agent orchestration interface.
- Continuous voice conversation.
- Advanced real-time voice interaction.
- Advanced multilingual speech support.
- Autonomous cross-department workflows.
- Advanced predictive briefings.
- Extensive personalised intelligence.
- Advanced proactive business management.
- Public intelligence marketplace.
- Complex distributed AI task execution.

The architecture should preserve extension
points for these capabilities.

---

# 26. Acceptance Criteria

Doku Intelligence V1 is acceptable when:

1. Users can open the Global Assistant.
2. Users can submit conversational requests.
3. Conversations are associated with
   authenticated identities.
4. Users can access permitted conversation
   history.
5. The Assistant can identify its active context.
6. Users can inspect and change context.
7. The Assistant respects workspace permissions.
8. Business information comes from authoritative
   Doku services.
9. AI does not invent financial calculations.
10. Consequential actions require authority
    validation.
11. Users can review task plans.
12. Task execution has durable state.
13. Users can inspect task progress.
14. Failed tasks are clearly identified.
15. Completed actions are distinguishable
    from proposed actions.
16. AI recommendations include supporting
    information where available.
17. Users can access evidence and source
    references where applicable.
18. External AI data transfers follow privacy
    policies.
19. The interface identifies offline limitations.
20. Users can continue working while supported
    background tasks execute.
21. The interface supports accessibility
    requirements.
22. The Assistant integrates with Doku's
    established global UI shell.
23. Assistant presentation preferences do
    not change permissions or authority.
24. Agent identities remain distinguishable
    from human identities.
25. Conversation and task records remain
    properly separated.

---

# 27. Proposed Decision Register

The following are proposals for formal review.
They are not automatically approved decisions.

| ID | Proposed Decision |
|---|---|
| INT-001 | Doku Intelligence is the unified user-facing intelligence experience across Doku. |
| INT-002 | The Global Doku Assistant is accessible throughout the Doku application. |
| INT-003 | Contextual assistance is integrated into individual workspaces. |
| INT-004 | Doku supports conversational and direct interaction. |
| INT-005 | Assistant presentation preferences are separate from permissions and capabilities. |
| INT-006 | Conversation context must be visible and controllable. |
| INT-007 | Business calculations must come from authoritative services. |
| INT-008 | AI-generated recommendations must be distinguishable from completed actions. |
| INT-009 | Consequential actions must pass through Authority Service validation. |
| INT-010 | Long-running AI work must use durable task records. |
| INT-011 | Users must be able to inspect task execution status. |
| INT-012 | AI execution failures must be visible and investigable. |
| INT-013 | Evidence and source references should accompany relevant business answers. |
| INT-014 | External intelligence processing must follow Privacy Gateway policies. |
| INT-015 | Agent identities must remain distinct from human identities. |
| INT-016 | Local and cloud intelligence must be distinguishable in the UI. |
| INT-017 | Offline assistance must identify stale or incomplete information. |
| INT-018 | Voice interaction must remain optional. |
| INT-019 | Conversation history must respect privacy and access controls. |
| INT-020 | Doku Intelligence must integrate with DIP and DAIS without replacing their responsibilities. |

---

# 28. Final Design Direction

Doku Intelligence should become the natural
way people interact with the Doku ecosystem.

Users should be able to ask questions,
create documents, understand their business,
solve operational problems and delegate work
without needing to understand the technical
complexity behind those capabilities.

However, Doku must remain transparent.

Users must know when Doku is:

- Answering.
- Analysing.
- Recommending.
- Preparing.
- Waiting for approval.
- Executing.
- Completing.
- Failing.

The central design principle is:

**Intelligence should simplify work, not hide
how work is performed.**

Doku Intelligence is the interface through
which people collaborate with Doku's
intelligence capabilities.

DIP provides the intelligence infrastructure.

DAIS coordinates authorised execution.

Agent Studio manages the AI workforce.

Doku Platform Core maintains identity,
authority, trust and data boundaries.

Together, these systems form the foundation
of the Doku intelligent operating environment.
```

**Next document:** `DOKU_V1_SECURITY_CENTRE_UI_SPECIFICATION.md`

This will define the business-facing Security Centre: security overview, system protection, access monitoring, device and session management, security incidents, audit activity, CCTV/NVR integration foundations, and authorised security administration. It will build on the security architecture already established rather than redesigning it.