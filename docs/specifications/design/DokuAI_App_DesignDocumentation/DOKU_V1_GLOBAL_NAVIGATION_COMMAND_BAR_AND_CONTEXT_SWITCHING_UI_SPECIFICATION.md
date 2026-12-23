The next document is the **Doku V1 Global Navigation, Command Bar & Context Switching UI Specification**.

This is an important cross-cutting specification because it defines how users move between Doku's business environments, access capabilities, switch organisational contexts and issue commands without navigating through multiple screens.

# **Doku V1 — Global Navigation, Command Bar & Context Switching UI Specification**

**Filename:** `DOKU_V1_GLOBAL_NAVIGATION_COMMAND_BAR_AND_CONTEXT_SWITCHING_UI_SPECIFICATION.md`\
**Product:** Doku\
**Developer:** DokuAI\
**Version:** 1.0\
**Document status:** V1 UI specification

# **1. Purpose and Product Definition**

## **1.1 Purpose**

The Global Navigation, Command Bar & Context Switching system defines the primary interaction framework through which users navigate and control the Doku environment.

Doku contains multiple business centres, specialised workspaces, administrative capabilities, intelligent assistants and configurable components.

Without a consistent navigation system, these capabilities could become disconnected applications that are difficult to understand and operate.

The global navigation system provides a unified way to access the entire Doku environment.

It enables users to:

- Navigate between Doku business centres.
- Open workspaces and components.
- Search for business information and capabilities.
- Execute commands.
- Switch business, branch and department contexts.
- Access recent and favourite destinations.
- Discover available functionality.
- Interact with Doku Intelligence.
- Access notifications and pending actions.
- Control navigation visibility and personalisation.

## **1.2 Product definition**

The Global Navigation System is the persistent navigation and command interface shared across the Doku desktop environment.

It consists of five primary capabilities:

1. **Global Navigation Panel:** Provides structured access to Doku environments and capabilities.
2. **Global Command Bar:** Provides search, commands and conversational interaction.
3. **Context Switcher:** Changes the active business and organisational context.
4. **Quick Access System:** Provides favourites, recent destinations and shortcuts.
5. **Navigation State Manager:** Maintains navigation state across workspaces and application sessions.

## **1.3 Core design principle**

**Users should be able to reach any authorised Doku capability without needing to understand the internal architecture of the platform.**

The navigation experience must remain consistent whether the user operates a small stationery shop or a large multi-branch organisation.

# **2. Relationship With the Doku UI Architecture**

The global navigation system is part of the established Doku desktop application shell.

It integrates with:

| Doku component        | Integration responsibility                           |
| --------------------- | ---------------------------------------------------- |
| Command Centre        | Business overview and primary navigation             |
| Workspace Manager     | Workspace switching and component management         |
| Context System        | Active business and organisational context           |
| Identity Service      | Authenticated user identity                          |
| Authority Service     | Navigation and action permissions                    |
| Organisation Service  | Business, branch and department hierarchy            |
| Component Runtime     | Available component discovery and activation         |
| Configuration Service | Navigation preferences and configuration             |
| Doku Intelligence     | Conversational navigation and command interpretation |
| Notification Centre   | Notifications and pending actions                    |
| Trust Service         | Security and audit records                           |

The navigation interface must not become an independent source of truth for permissions, organisation structures or component availability.

# **3. Global Navigation Architecture**

## **3.1 Navigation shell**

The navigation system should remain accessible throughout the Doku desktop application.

```
┌──────────────────────────────────────────────────────────────────────┐
│ DOKU LOGO   CONTEXT SWITCHER      GLOBAL COMMAND BAR      USER       │
├───────────────┬──────────────────────────────────────────────────────┤
│               │                                                      │
│ GLOBAL        │                                                      │
│ NAVIGATION    │                 MAIN WORKSPACE                       │
│               │                                                      │
│ Command       │                                                      │
│ Centre        │                                                      │
│               │                                                      │
│ Business      │                                                      │
│ Operations    │                                                      │
│               │                                                      │
│ Finance       │                                                      │
│               │                                                      │
│ Inventory     │                                                      │
│               │                                                      │
│ Customers     │                                                      │
│               │                                                      │
│ Creative      │                                                      │
│               │                                                      │
│ Administration│                                                      │
│               │                                                      │
│ Workspaces    │                                                      │
│               │                                                      │
│ Notifications │                                                      │
│               │                                                      │
│ Settings      │                                                      │
│               │                                                      │
└───────────────┴──────────────────────────────────────────────────────┘
```

The layout must follow the existing Doku UI shell specification.

## **3.2 Navigation regions**

| Region              | Responsibility                                 |
| ------------------- | ---------------------------------------------- |
| Doku identity       | Application identity and access to home        |
| Context Switcher    | Active business and organisational location    |
| Global Command Bar  | Search and commands                            |
| Navigation Panel    | Access to business environments and components |
| Main Workspace      | Displays the selected workspace                |
| User Menu           | Account and personal preferences               |
| Notification Access | Pending alerts and activity                    |

## **3.3 Persistent navigation**

The navigation panel should remain available across supported Doku workspaces.

Users may:

- Expand it.
- Collapse it.
- Resize it within supported limits.
- Pin frequently used destinations.
- Personalise visible shortcuts.
- Restore default navigation.

Navigation personalisation must not alter access permissions.

# **4. Global Navigation Panel**

## **4.1 Purpose**

The Global Navigation Panel provides structured access to Doku's major environments.

It should help users understand where they are and where they can go.

## **4.2 Primary navigation categories**

The proposed navigation categories are:

| Category     | Main destinations                                      |
| ------------ | ------------------------------------------------------ |
| Home         | Command Centre                                         |
| Business     | Operations, POS, Inventory, Procurement, Customers     |
| Finance      | Finance Centre, cash management and financial reports  |
| Creative     | Creative Studio, Printing Centre                       |
| Intelligence | Business Intelligence, Doku Intelligence, Agent Studio |
| Workforce    | Administration and Workforce Centre                    |
| Organisation | Business Profile and Organisation Management           |
| System       | Security Centre, System Guardian and Device Manager    |
| Workspaces   | Workspace Manager and saved workspaces                 |
| Settings     | Application and user preferences                       |

The navigation must only display capabilities that are installed, available and permitted.

## **4.3 Navigation hierarchy**

The navigation structure should support three levels.

```
BUSINESS
│
├── Operations Centre
│
├── Point of Sale
│
├── Inventory Centre
│   ├── Product Catalogue
│   ├── Stock Movements
│   ├── Stocktaking
│   └── Reordering
│
├── Procurement Centre
│
└── Customer Centre
```

The first level identifies the main environment.

The second level identifies a component or destination.

The third level provides access to relevant subareas.

The navigation must not become an excessively deep menu system.

## **4.4 Navigation item design**

Each navigation item should support:

- Icon.
- Display name.
- Optional description.
- Active state.
- Expanded state.
- Favourite state.
- Notification indicator.
- Permission-aware availability.

The selected destination should be visually distinguishable.

## **4.5 Navigation item states**

| State              | Behaviour                                  |
| ------------------ | ------------------------------------------ |
| Available          | Can be opened                              |
| Active             | Currently selected                         |
| Expanded           | Child destinations visible                 |
| Favourite          | Pinned by user                             |
| Unavailable        | Not installed or not available             |
| Restricted         | User lacks permission                      |
| Attention required | Related item has relevant pending activity |

Restricted capabilities should not expose sensitive information through labels or previews.

## **4.6 Navigation grouping**

The navigation panel should support configurable groups.

Examples:

- Daily Operations.
- Business Management.
- Financial Management.
- Creative Production.
- Administration.
- Technical Management.

Groups may be collapsed independently.

## **4.7 Navigation customisation**

Users should be able to:

- Reorder permitted navigation shortcuts.
- Pin favourite destinations.
- Hide optional navigation groups.
- Restore the default arrangement.
- Save personal navigation preferences.

Organisation administrators may provide recommended navigation layouts.

However, personal customisation must not remove mandatory security or system controls.

# **5. Navigation Home and Command Centre Access**

## **5.1 Purpose**

The Command Centre acts as the primary home destination.

Selecting the Doku logo or Home destination should return the user to their configured Command Centre.

## **5.2 Role-aware home**

The initial home destination should reflect the user's authorised role and organisational context.

Examples:

| Role              | Suggested home          |
| ----------------- | ----------------------- |
| Business Owner    | Business Command Centre |
| Branch Manager    | Branch Command Centre   |
| Cashier           | POS Terminal            |
| Stock Controller  | Inventory Operations    |
| Printing Operator | Printing Production     |
| Finance Officer   | Finance Centre          |
| Administrator     | Administration Centre   |

The user may select another permitted home destination.

## **5.3 Home configuration**

The user should be able to configure:

- Default workspace.
- Initial destination.
- Preferred business context.
- Favourite components.
- Quick actions.

Changing the home destination must not change permissions or role assignments.

# **6. Global Command Bar**

## **6.1 Purpose**

The Global Command Bar is the primary search and command entry point for Doku.

It allows users to find information, open capabilities and request actions using natural language or direct commands.

It should reduce the need to navigate through multiple menus.

## **6.2 Command Bar layout**

```
┌───────────────────────────────────────────────────────────────────┐
│                                                                   │
│  [ Search Doku or enter a command...                    ] [AI]    │
│                                                                   │
└───────────────────────────────────────────────────────────────────┘
```

The command bar should be accessible from all supported Doku workspaces.

## **6.3 Command categories**

The command system should support the following categories.

### **Navigation commands**

Examples:

- Open Inventory Centre.
- Go to Finance Centre.
- Open Printing Centre.
- Show Command Centre.
- Switch to my saved workspace.

### **Search commands**

Examples:

- Find a product.
- Search for a customer.
- Find a supplier.
- Search printing jobs.
- Find an invoice.

### **Business information commands**

Examples:

- Show today's sales.
- What stock is running low?
- Show outstanding customer balances.
- Display pending printing jobs.

### **Operational commands**

Examples:

- Create a purchase request.
- Start a stocktake.
- Create a printing job.
- Open a customer record.

### **Configuration commands**

Examples:

- Open branch settings.
- Show employee roles.
- Configure printer.
- Open business profile.

### **Intelligence commands**

Examples:

- Explain today's sales performance.
- Analyse stock movement.
- Identify unusual expenses.
- Recommend improvements to printing operations.

The availability of each command depends on implemented capabilities and permissions.

## **6.4 Command Bar interaction**

When the user activates the command bar, Doku should present a contextual command interface.

```
┌───────────────────────────────────────────────────────────────────┐
│ Search Doku or enter a command...                                 │
├───────────────────────────────────────────────────────────────────┤
│ RECENT                                                           │
│   Inventory Centre                                                │
│   Printing Centre                                                 │
│   Customer Search                                                 │
│                                                                   │
│ SUGGESTED COMMANDS                                                │
│   Create a new printing job                                       │
│   Show today's sales                                              │
│   Find a product                                                  │
│                                                                   │
│ SEARCH CATEGORIES                                                 │
│   Business   Customers   Products   Orders   Documents             │
│                                                                   │
└───────────────────────────────────────────────────────────────────┘
```

Results should update as the user types.

## **6.5 Command interpretation**

The Command Bar may use Doku Intelligence to interpret natural-language requests.

The interpretation process should follow the established orchestration architecture:

1. Receive user request.
2. Identify intent.
3. Resolve relevant business context.
4. Identify required data.
5. Check permissions.
6. Prepare a proposed action or query.
7. Execute permitted operations.
8. Validate results.
9. Present the outcome.

The interface must not directly execute arbitrary AI-generated instructions.

## **6.6 Command suggestions**

Suggestions may be based on:

- Current workspace.
- Active business context.
- User role.
- Recent activity.
- Available modules.
- Frequently used commands.
- Current operational state.

Suggestions must not reveal restricted business information.

## **6.7 Command history**

Users should be able to review their recent commands.

The history should distinguish:

- Navigation requests.
- Search requests.
- Read-only information requests.
- Prepared actions.
- Approved actions.
- Failed or cancelled commands.

Sensitive command content should be protected according to privacy and retention policies.

# **7. Command Execution and Approval**

## **7.1 Purpose**

The Command Bar must support both simple navigation and meaningful business operations.

It must distinguish between actions that are safe to execute immediately and actions that require approval.

## **7.2 Command execution classes**

| Class   | Description            | Expected behaviour                  |
| ------- | ---------------------- | ----------------------------------- |
| Class 1 | Navigation             | Open destination                    |
| Class 2 | Read-only search       | Display permitted results           |
| Class 3 | Information query      | Retrieve and explain information    |
| Class 4 | Reversible preparation | Prepare draft or proposed change    |
| Class 5 | Consequential action   | Require appropriate authorisation   |
| Class 6 | Restricted action      | Deny when authority is insufficient |

## **7.3 Example: Navigation**

**User:** Open Inventory Centre.

Expected behaviour:

- Resolve the component.
- Check availability.
- Check access.
- Open the component.

No additional confirmation is necessary for ordinary navigation.

## **7.4 Example: Read-only information**

**User:** Show today's sales.

Expected behaviour:

- Resolve the active business and branch.
- Verify reporting access.
- Retrieve the relevant sales figures.
- Display the information.

## **7.5 Example: Preparing an action**

**User:** Create a purchase order for more A4 paper.

Expected behaviour:

- Identify the relevant product.
- Check available supplier and inventory information.
- Prepare a draft purchase order.
- Present the proposed quantities and costs.
- Request approval before submission where required.

## **7.6 Example: Restricted action**

**User:** Give me administrator permissions.

If the user does not have authority to change their own permissions, Doku must refuse the request and explain the appropriate administrative process.

## **7.7 Approval interface**

When approval is required, the Command Bar should display:

- Proposed action.
- Affected records.
- Business context.
- Estimated financial impact, where applicable.
- Required authority.
- Approval options.
- Cancellation option.

The user must know exactly what will happen before confirming.

# **8. Global Search**

## **8.1 Purpose**

Global Search allows users to locate information across authorised Doku components without manually opening each component.

## **8.2 Searchable categories**

Depending on the installed capabilities:

- Products.
- Services.
- Customers.
- Suppliers.
- Employees.
- Orders.
- Printing jobs.
- Invoices.
- Receipts.
- Documents.
- Inventory records.
- Business locations.
- Organisation units.
- Workspaces.
- Components.

## **8.3 Search result layout**

```
SEARCH RESULTS: A4 PAPER

PRODUCTS
  A4 Copy Paper 80gsm
  A4 Gloss Paper

INVENTORY
  Main Branch Stock
  Current Quantity: 12 packets

SUPPLIERS
  Supplier A
  Supplier B

PURCHASE HISTORY
  Previous purchase records

ACTIONS
  Open product
  View stock movements
  Create purchase request
```

The displayed fields must respect the user's permissions.

## **8.4 Search filters**

Users should be able to filter by:

- Category.
- Business activity.
- Branch.
- Date range.
- Status.
- Record type.
- Relevant module.

## **8.5 Search ranking**

Search results may be prioritised using:

- Exact match.
- Partial match.
- Relevant business context.
- Recent access.
- Record relevance.
- User-selected filters.

Ranking must not override access controls.

## **8.6 Search performance**

Search should provide responsive results without blocking the main UI.

The implementation may use local indexes, service APIs or a dedicated search service depending on the V1 architecture.

## **8.7 Search privacy**

Search must enforce permissions at retrieval time.

A user must not discover confidential records merely because they know a customer's name, invoice number or employee identifier.

# **9. Context Switcher**

## **9.1 Purpose**

The Context Switcher determines which business and organisational context is currently active.

This is essential for organisations with multiple branches, departments, business activities or legal entities.

## **9.2 Context hierarchy**

The context model should support:

```
DOKU ORGANISATION
│
├── LEGAL ENTITY
│
├── BUSINESS ACTIVITY
│
├── REGION
│
├── BRANCH
│
├── DEPARTMENT
│
└── OPERATIONAL LOCATION
```

Not every organisation will use every level.

The Context Switcher must display only relevant levels.

## **9.3 Context Switcher interface**

```
┌──────────────────────────────────────────────────────────────┐
│ ACTIVE CONTEXT                                                │
│                                                              │
│ Organisation: Doku Business                                  │
│ Business: Stationery & Printing                              │
│ Branch: Main Branch                                          │
│ Department: All Departments                                  │
│                                                              │
│ [Change Context]                                              │
└──────────────────────────────────────────────────────────────┘
```

## **9.4 Context selection**

The user may switch between authorised:

- Organisations.
- Legal entities, where supported.
- Business activities.
- Regions.
- Branches.
- Departments.

The available choices depend on organisational membership and permissions.

## **9.5 Context switching workflow**

1. Open Context Switcher.
2. View current context.
3. Select the desired context level.
4. Select an available destination.
5. Validate membership and permissions.
6. Check whether active components can safely change context.
7. Apply the new context.
8. Refresh context-dependent information.
9. Display the active context clearly.

## **9.6 Context change confirmation**

For ordinary navigation and read-only components, context switching should be immediate.

For components containing unsaved changes or active workflows, Doku should:

- Warn the user.
- Offer to save or discard changes where appropriate.
- Preserve resumable work where supported.
- Prevent accidental cross-context operations.

## **9.7 Context persistence**

The user's preferred context may be remembered between sessions.

However, Doku must distinguish between:

- Last active context.
- Preferred default context.
- Current active context.

A stored preference must never bypass current access checks.

# **10. Context Propagation Across Components**

## **10.1 Purpose**

When a user changes context, relevant components must receive the new context through the established Workspace Context System.

## **10.2 Example**

A user switches from Main Branch to Secondary Branch.

Expected behaviour:

- Inventory Centre displays the secondary branch's stock.
- POS Terminal uses the secondary branch's sales context.
- Printing Centre displays relevant jobs for that branch.
- Operations Centre shows its operational activity.
- Branch-level reporting reflects the new selection.

Components that do not support the new context must remain unaffected or clearly indicate their limitation.

## **10.3 Context propagation rules**

- Context must be explicit.
- Components must declare supported context types.
- Context changes must be validated.
- Sensitive data must not cross organisational boundaries.
- Unsaved work must be protected.
- Context updates must be auditable where required.
- Components must not independently invent organisational scope.

## **10.4 Context mismatch**

If a component cannot operate under the selected context, it should explain why.

Example:

> This component is configured for organisation-wide reporting and does not support department-level filtering.

It should not silently display information from a different branch.

# **11. Quick Access and Favourites**

## **11.1 Purpose**

Quick Access provides shortcuts to frequently used Doku destinations.

It reduces repetitive navigation.

## **11.2 Favourite destinations**

Users may favourite:

- Workspaces.
- Business centres.
- Components.
- Frequently used screens.
- Saved reports.
- Specific permitted business records.

## **11.3 Quick Access interface**

```
QUICK ACCESS

★ Command Centre
★ POS Terminal
★ Inventory Centre
★ Printing Centre
★ Customer Search

RECENT

  Finance Centre
  Supplier Records
  Stocktaking
  Business Profile
```

## **11.4 Favourite management**

Users should be able to:

- Add favourites.
- Remove favourites.
- Reorder favourites.
- Rename personal shortcuts where appropriate.
- Group favourites.
- Restore defaults.

Favourites should not grant additional permissions.

## **11.5 Recent destinations**

Doku should maintain a list of recent destinations.

The list should:

- Respect user privacy settings.
- Avoid exposing sensitive record details.
- Be scoped to the authenticated user.
- Support clearing where permitted.

# **12. Keyboard Shortcuts and Command Accessibility**

## **12.1 Purpose**

Keyboard shortcuts improve navigation speed for users who work frequently within Doku.

## **12.2 Proposed default shortcuts**

| Shortcut         | Action                                                        |
| ---------------- | ------------------------------------------------------------- |
| Ctrl + K         | Open Global Command Bar                                       |
| Ctrl + Shift + K | Open command history                                          |
| Ctrl + 1         | Open Command Centre                                           |
| Ctrl + 2         | Open primary business workspace                               |
| Ctrl + Shift + B | Toggle navigation panel                                       |
| Ctrl + Shift + W | Open Workspace Manager                                        |
| Ctrl + Shift + N | Open notifications                                            |
| Esc              | Close active overlay or cancel current navigation interaction |

These are proposed defaults and must be checked against operating-system and application conventions.

## **12.3 Shortcut customisation**

Users may configure shortcuts where supported.

Doku should detect conflicts and explain them.

Mandatory system shortcuts must not be overridden.

## **12.4 Accessibility**

The navigation system must support:

- Keyboard-only operation.
- Visible focus indicators.
- Screen-reader-compatible labels.
- Logical focus order.
- Accessible menu expansion.
- High-contrast presentation.
- Scalable interface text.

# **13. Navigation Personalisation**

## **13.1 Purpose**

Different employees use different parts of Doku.

Navigation should reflect their work without creating separate applications.

## **13.2 Personalisation options**

Users may configure:

- Navigation panel width.
- Collapsed or expanded state.
- Favourite destinations.
- Navigation group visibility.
- Quick Access arrangement.
- Default Command Bar behaviour.
- Recent destination visibility.
- Keyboard shortcuts.

## **13.3 Role-based navigation templates**

Doku may provide initial navigation templates for:

- Business Owner.
- Branch Manager.
- Cashier.
- Stock Controller.
- Printing Operator.
- Finance Officer.
- Administrator.
- IT Officer.

Templates provide convenience, not permissions.

## **13.4 Organisation navigation policies**

Administrators may:

- Recommend standard navigation layouts.
- Pin important organisational destinations.
- Provide role-based navigation templates.
- Restrict access to certain components through the Authority Service.

Administrators must not use navigation personalisation as a substitute for actual access control.

# **14. Doku Intelligence Integration**

## **14.1 Purpose**

Doku Intelligence should make the navigation system conversational.

Users should be able to describe what they want to accomplish without knowing the exact component or screen name.

## **14.2 Conversational navigation examples**

**User:** I want to check which products are running low.

**Doku:** I can open Inventory Centre and show products below their reorder levels.

**User:** Open it.

**Doku:** Opening Inventory Centre in your current branch context.

Another example:

**User:** Take me to the printing jobs waiting for collection.

**Doku:** I found the relevant Printing Centre view. Opening the collection queue.

## **14.3 Intent resolution**

Doku should identify whether the request is:

- Navigation.
- Search.
- Information retrieval.
- Explanation.
- Preparation of an action.
- Execution of an action.
- Configuration.

Ambiguous requests should receive a concise clarification.

## **14.4 Conversational context**

The assistant should understand:

- Current workspace.
- Active organisation.
- Active branch.
- User's authorised role.
- Current component.
- Relevant ongoing workflow.

It must not assume that the user has permission to access every record mentioned in a conversation.

## **14.5 Voice commands**

Where supported, the Global Command Bar may accept voice input.

Examples:

- Open Point of Sale.
- Show today's sales.
- Search for a customer.
- Switch to Main Branch.

Voice input must follow the same permission and authority controls as typed commands.

# **15. Navigation and Notification Integration**

## **15.1 Purpose**

The navigation panel should provide access to relevant alerts without becoming a second notification system.

## **15.2 Notification indicators**

Navigation items may display indicators for:

- Pending approvals.
- Unread notifications.
- Operational attention.
- Failed workflows.
- System warnings.

Indicators must be based on information the user is authorised to see.

## **15.3 Example**

```
BUSINESS

  Operations Centre       ●
  Inventory Centre        3
  Printing Centre         5

FINANCE

  Finance Centre          2

ADMINISTRATION

  Workforce Centre        1
```

The indicator meaning must be clear and distinguishable.

A simple count must not imply severity.

## **15.4 Navigation to notifications**

Selecting an indicator should open the relevant notification or task view.

The navigation system must not duplicate the underlying notification record.

# **16. Multi-Workspace and Multi-Monitor Navigation**

## **16.1 Purpose**

Doku supports detachable components and multiple workspaces.

The navigation system must operate consistently across these environments.

## **16.2 Workspace navigation**

Users should be able to:

- Switch workspaces.
- Open a component in the current workspace.
- Open a component in a new workspace.
- Restore a saved workspace.
- Open recent workspaces.
- Return to the previous workspace.

## **16.3 Detached windows**

When a component is detached, it should retain its association with the Doku application.

Navigation must continue to work without creating duplicate component identities or conflicting state.

## **16.4 Context consistency**

Detached components must display their active context.

If a global context change affects a detached component, the user should receive a clear indication.

Where a detached component is intentionally operating under a separate supported context, it must display that context explicitly.

## **16.5 Navigation state**

Workspace Manager owns workspace state.

The navigation system should coordinate with it rather than creating an independent workspace-management mechanism.

# **17. Error Handling and Recovery**

## **17.1 General requirements**

Navigation errors must be understandable and recoverable.

## **17.2 Common scenarios**

| Scenario                            | Expected behaviour                                                |
| ----------------------------------- | ----------------------------------------------------------------- |
| Component unavailable               | Explain that it is not installed or available                     |
| Permission denied                   | Explain access restriction without exposing protected information |
| Invalid command                     | Offer relevant command suggestions                                |
| Ambiguous command                   | Ask a concise clarification                                       |
| Context unavailable                 | Explain why the selected context cannot be used                   |
| Unsaved changes                     | Offer save or discard options where appropriate                   |
| Search service unavailable          | Use supported local search or explain limitation                  |
| Component fails to open             | Preserve current workspace and report failure                     |
| Detached window closes unexpectedly | Offer recovery where supported                                    |
| User session expires                | Require authentication before sensitive actions                   |

## **17.3 Recovery requirements**

- Navigation failures must not corrupt workspace state.
- Context switching must not silently change data scope.
- Command failures must not claim successful execution.
- Search results must not be displayed from an unauthorised context.
- Pending commands must be recoverable or safely cancelled.

# **18. Performance Requirements**

The navigation system must feel responsive during normal business operation.

Requirements:

- Navigation panel opens and closes without unnecessary delays.
- Command Bar appears immediately when requested.
- Search results load progressively.
- Navigation state is restored efficiently.
- Component discovery does not block the main interface.
- Context changes do not unnecessarily reload unrelated components.
- Large navigation trees should be loaded and displayed efficiently.

Search and navigation must not block critical POS or business operations.

# **19. Technical Integration Requirements**

## **19.1 Architectural ownership**

The navigation interface is a desktop presentation capability.

It must use the existing Doku Platform APIs and services.

It must not independently own:

- User identities.
- Permissions.
- Organisation hierarchy.
- Business records.
- Component availability.
- Workspace persistence.
- Notification records.

## **19.2 Suggested application structure**

```
doku/
│
├── desktop/
│   └── shell/
│       ├── navigation/
│       │   ├── navigation_panel.py
│       │   ├── navigation_tree.py
│       │   ├── navigation_item.py
│       │   ├── navigation_state.py
│       │   └── navigation_preferences.py
│       │
│       ├── command_bar/
│       │   ├── command_bar.py
│       │   ├── command_input.py
│       │   ├── command_results.py
│       │   ├── command_history.py
│       │   ├── command_router.py
│       │   └── command_confirmation.py
│       │
│       ├── context/
│       │   ├── context_switcher.py
│       │   ├── context_selector.py
│       │   ├── context_state.py
│       │   └── context_validation.py
│       │
│       ├── quick_access/
│       │   ├── favourites.py
│       │   ├── recent_destinations.py
│       │   └── shortcuts.py
│       │
│       └── services/
│           ├── navigation_service.py
│           ├── search_service.py
│           ├── command_service.py
│           ├── context_service.py
│           └── permission_service.py
```

This is a proposed interface organisation and must be reconciled with the existing Doku V1 project structure specification.

## **19.3 Service responsibilities**

| Service               | Responsibility                            |
| --------------------- | ----------------------------------------- |
| Navigation Service    | Resolves permitted destinations           |
| Identity Service      | Identifies the authenticated user         |
| Authority Service     | Validates access and action authority     |
| Organisation Service  | Provides organisational context           |
| Component Runtime     | Provides available component information  |
| Workspace Manager     | Manages workspace destinations            |
| Search Service        | Searches authorised records               |
| Command Orchestrator  | Interprets and coordinates commands       |
| Configuration Service | Stores navigation preferences             |
| Notification Service  | Supplies relevant notification indicators |

## **19.4 Context data model**

A conceptual active context may contain:

```
active_context = {    "organisation_id": None,    "legal_entity_id": None,    "business_activity_id": None,    "region_id": None,    "branch_id": None,    "department_id": None,    "operational_location_id": None,}
```

This is an illustrative structure, not a final database or API contract.

Context fields must be optional where the organisation does not use the corresponding organisational level.

## **19.5 Command processing**

The command interface should use the established Doku Intelligence orchestration architecture.

The Global Command Bar must not bypass:

- Request interpretation.
- Context validation.
- Permission checks.
- Approval workflows.
- Result validation.
- Audit requirements.

## **19.6 API requirements**

The interface requires supported API operations for:

- Retrieving navigation configuration.
- Listing available destinations.
- Resolving component destinations.
- Searching authorised business records.
- Retrieving organisational contexts.
- Validating context changes.
- Retrieving recent destinations.
- Saving favourites.
- Resolving commands.
- Preparing actions.
- Requesting approvals.
- Executing authorised operations.

# **20. Security and Privacy Requirements**

Mandatory requirements:

1. Navigation visibility must respect permissions.
2. Hidden navigation items must not be treated as the security boundary.
3. Every destination must enforce backend access controls.
4. Search results must be permission-filtered.
5. Context switching must validate organisational membership.
6. Commands must be authorised before execution.
7. AI-generated commands must not bypass the Authority Service.
8. Sensitive command history must be protected.
9. Personal navigation preferences must not grant additional authority.
10. Detached components must retain authenticated identity and permissions.
11. Organisation context must not leak across business boundaries.
12. Navigation and command execution must be auditable where appropriate.
13. Credentials and sensitive command content must not be exposed in logs.
14. Expired sessions must not continue executing sensitive commands.

# **21. V1 Screen Inventory**

| ID      | Screen                      | Priority |
| ------- | --------------------------- | -------- |
| NAV-001 | Global Navigation Panel     | P0       |
| NAV-002 | Navigation Group Expansion  | P0       |
| NAV-003 | Navigation Personalisation  | P1       |
| NAV-004 | Quick Access                | P0       |
| NAV-005 | Recent Destinations         | P1       |
| NAV-006 | Global Command Bar          | P0       |
| NAV-007 | Command Suggestions         | P0       |
| NAV-008 | Command Results             | P0       |
| NAV-009 | Command History             | P1       |
| NAV-010 | Command Confirmation        | P0       |
| NAV-011 | Global Search               | P0       |
| NAV-012 | Search Results              | P0       |
| NAV-013 | Context Switcher            | P0       |
| NAV-014 | Context Selection           | P0       |
| NAV-015 | Context Change Confirmation | P0       |
| NAV-016 | Keyboard Shortcut Settings  | P2       |
| NAV-017 | Navigation Preferences      | P1       |

Priority definitions:

- **P0:** Required for initial V1 navigation.
- **P1:** Important enhancement.
- **P2:** Future enhancement.

# **22. V1 Implementation Scope**

## **22.1 Included in initial V1**

The initial V1 implementation should support:

- Persistent global navigation panel.
- Access to implemented business centres.
- Role-aware navigation.
- Active destination highlighting.
- Expandable navigation groups.
- Global Command Bar.
- Basic navigation commands.
- Basic natural-language navigation where AI integration is available.
- Search across supported business records.
- Organisation and branch context selection where implemented.
- Context-aware component navigation.
- Quick Access favourites.
- Recent destinations.
- Basic keyboard shortcuts.
- Command execution permission checks.
- Basic command confirmation.
- Workspace Manager integration.
- Notification indicators.

## **22.2 Deferred capabilities**

The following should be designed for but are not required for the initial V1 release:

- Advanced semantic enterprise search.
- Cross-organisation search.
- Complex voice-command navigation.
- Advanced personalised command prediction.
- Sophisticated command macros.
- Custom command marketplace.
- Complex cross-entity context switching.
- Advanced navigation analytics.
- Advanced shortcut customisation.
- AI-generated navigation layouts.
- Complex command automation.

## **22.3 Initial V1 pilot experience**

For the initial stationery and printing business, the expected navigation structure is:

```
DOKU
│
├── Command Centre
│
├── BUSINESS
│   ├── POS Terminal
│   ├── Inventory Centre
│   ├── Printing Centre
│   ├── Procurement Centre
│   ├── Customer Centre
│   └── Operations Centre
│
├── FINANCE
│   └── Finance Centre
│
├── CREATIVE
│   └── Creative Studio
│
├── INTELLIGENCE
│   └── Doku Intelligence
│
├── ADMINISTRATION
│   └── Administration Centre
│
├── SYSTEM
│   └── System Guardian
│
├── WORKSPACES
│   └── Workspace Manager
│
└── SETTINGS
```

The Global Command Bar should provide quick access to the most frequently used destinations and business information.

# **23. Acceptance Criteria**

## **23.1 Navigation**

- Users can access permitted Doku destinations through the navigation panel.
- Navigation remains consistent across supported workspaces.
- Active destinations are clearly identified.
- Navigation visibility follows the user's permissions.
- Personalisation does not grant additional authority.

## **23.2 Command Bar**

- Users can open the Command Bar from supported application areas.
- Basic navigation commands work.
- Supported natural-language commands are interpreted correctly.
- Ambiguous requests are clarified.
- Unavailable commands are reported accurately.
- Command execution follows the established authority architecture.

## **23.3 Search**

- Users can search supported business records.
- Results are filtered by permissions.
- Search filters are available where appropriate.
- Search results open the correct destination.
- Search does not expose unauthorised records.

## **23.4 Context switching**

- Users can view their active context.
- Users can switch between authorised contexts.
- Context changes propagate to supported components.
- Unsaved work is protected.
- Context mismatches are clearly reported.
- Context changes do not bypass organisational permissions.

## **23.5 Quick Access**

- Users can save favourites.
- Favourites can be reordered.
- Recent destinations are displayed.
- Favourites and recent destinations do not grant permissions.

## **23.6 Workspace integration**

- Navigation works with Workspace Manager.
- Detached components retain appropriate context.
- Workspace state is not corrupted by navigation.
- Users can return to their previous workspace where supported.

## **23.7 Security**

- Commands cannot bypass permissions.
- Sensitive operations require appropriate approval.
- Search and navigation respect organisational boundaries.
- Command history follows privacy requirements.
- Failed operations do not claim success.

# **24. Proposed UI Decision Register**

The following are proposed decisions for review, not automatically approved architectural decisions.

| ID         | Proposed decision                                           | Reason                                                    |
| ---------- | ----------------------------------------------------------- | --------------------------------------------------------- |
| NAV-UI-001 | Provide one persistent global navigation panel              | Creates a consistent navigation experience                |
| NAV-UI-002 | Provide one global Command Bar                              | Reduces navigation complexity                             |
| NAV-UI-003 | Support structured and conversational commands              | Accommodates different user preferences                   |
| NAV-UI-004 | Use role-aware navigation templates                         | Improves relevance                                        |
| NAV-UI-005 | Keep navigation separate from permissions                   | Prevents visual access from becoming a security mechanism |
| NAV-UI-006 | Support a three-level navigation hierarchy                  | Balances discoverability and simplicity                   |
| NAV-UI-007 | Provide global search across authorised records             | Reduces repetitive navigation                             |
| NAV-UI-008 | Provide an explicit Context Switcher                        | Prevents organisational context ambiguity                 |
| NAV-UI-009 | Use Workspace Context System for context propagation        | Maintains architectural consistency                       |
| NAV-UI-010 | Support favourites and recent destinations                  | Improves navigation speed                                 |
| NAV-UI-011 | Support role-specific home destinations                     | Provides relevant entry points                            |
| NAV-UI-012 | Use the established orchestration architecture for commands | Prevents direct uncontrolled AI execution                 |
| NAV-UI-013 | Classify commands by risk and execution requirements        | Establishes safe command behaviour                        |
| NAV-UI-014 | Require approval for consequential commands                 | Preserves human authority                                 |
| NAV-UI-015 | Support context-aware command interpretation                | Improves command accuracy                                 |
| NAV-UI-016 | Integrate navigation indicators with Notification Centre    | Avoids duplicate notification systems                     |
| NAV-UI-017 | Support keyboard shortcuts                                  | Improves accessibility and efficiency                     |
| NAV-UI-018 | Support detached component navigation                       | Preserves multi-monitor workflows                         |
| NAV-UI-019 | Maintain navigation preferences per user                    | Supports personalisation                                  |
| NAV-UI-020 | Keep the navigation architecture component-independent      | Supports future Doku expansion                            |
| NAV-UI-021 | Make navigation configuration extensible                    | Supports future capabilities                              |
| NAV-UI-022 | Preserve command and navigation audit requirements          | Supports accountability                                   |

# **25. Final Design Position**

The Global Navigation, Command Bar & Context Switching system is the primary interaction infrastructure of Doku.

It connects all business centres, workspaces, components and intelligence capabilities through a consistent user experience.

The Global Navigation Panel provides structure.

The Global Command Bar provides direct access and conversational control.

The Context Switcher ensures that users operate within the correct business and organisational environment.

Together, these capabilities should make Doku feel like one connected operating environment rather than a collection of separate applications.

**The guiding principle is: One interface. One navigation system. One connected Doku environment.**

**End of document.**