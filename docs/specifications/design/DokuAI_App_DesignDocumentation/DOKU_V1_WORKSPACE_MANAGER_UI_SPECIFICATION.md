# **Doku V1 — Workspace Manager UI Specification**

**Filename:** `DOKU_V1_WORKSPACE_MANAGER_UI_SPECIFICATION.md`\
**Document status:** V1 UI specification\
**Product:** Doku\
**Developer:** DokuAI\
**Version:** 1.0

# **1. Purpose and Product Definition**

## **1.1 Purpose**

Workspace Manager defines how users arrange, organise, navigate and control the Doku desktop environment.

Doku is intended to be more than a conventional business application containing fixed pages and menus. It is a configurable working environment in which business functions, tools, information panels and AI assistants can be arranged according to the user's needs.

Workspace Manager provides the underlying visual and interactive environment that makes this possible.

It allows users to:

- Open multiple Doku components simultaneously.
- Arrange components within a workspace.
- Dock, float, resize, minimise and maximise components.
- Detach components into independent windows.
- Move components between monitors.
- Create personalised workspace layouts.
- Save and restore workspace arrangements.
- Switch between different work modes.
- Share approved workspace profiles.
- Use AI commands to arrange and manage workspaces.
- Maintain consistent workspaces across supported computers.

## **1.2 Product definition**

Workspace Manager is the central workspace composition and window-management environment for Doku.

It coordinates the presentation and arrangement of Doku components without taking ownership of their underlying business functionality.

For example:

- Inventory Centre owns inventory operations.
- Finance Centre owns financial operations.
- Creative Studio owns creative production.
- System Guardian owns device and file management.
- Workspace Manager determines how their components appear together.

Workspace Manager is therefore a foundational desktop capability, not another business-management division.

## **1.3 Core design principle**

**Users should be able to arrange Doku around the way they work, rather than having to adapt their work to a fixed application layout.**

# **2. Relationship with the Doku Platform**

Workspace Manager operates within the established Doku architecture.

It uses:

- Doku Global Interface Shell.
- Doku Component Runtime.
- Doku Workspace API.
- Doku Component SDK.
- Doku Identity Service.
- Doku Authority Service.
- Doku Configuration Service.
- Doku Data Service.
- Doku Deployment Service.
- Doku Notification Service.
- Doku Intelligence Platform.

It must not independently implement component permissions, business data storage, authentication or component lifecycle management.

## **2.1 Workspace architecture**

\
&#x20;                DOKU DESKTOP APPLICATION\
&#x20;                          │\
&#x20;                          ▼\
&#x20;                GLOBAL INTERFACE SHELL\
&#x20;                          │\
&#x20;                          ▼\
&#x20;                   WORKSPACE MANAGER\
&#x20;                          │\
&#x20;         ┌────────────────┼────────────────┐\
&#x20;         │                │                │\
&#x20;         ▼                ▼                ▼\
&#x20;    Layout Engine    Window Manager   Workspace Profiles\
&#x20;         │                │                │\
&#x20;         ▼                ▼                ▼\
&#x20;    Docking System   Monitor Manager   Session Manager\
&#x20;         │                │                │\
&#x20;         └────────────────┼────────────────┘\
&#x20;                          │\
&#x20;                          ▼\
&#x20;                   DOKU WORKSPACE API\
&#x20;                          │\
&#x20;                          ▼\
&#x20;                 DOKU COMPONENT RUNTIME\
&#x20;                          │\
&#x20;         ┌────────────────┼────────────────┐\
&#x20;         ▼                ▼                ▼\
&#x20;     Finance          Inventory        Creative Studio\
&#x20;         │                │                │\
&#x20;         ▼                ▼                ▼\
&#x20;      Printing        Operations       System Guardian\


The diagram represents logical responsibilities, not a requirement that each function run as an independent process.

# **3. Workspace Concepts and Terminology**

Workspace Manager must maintain clear distinctions between its main concepts.

## **3.1 Workspace**

A Workspace is a working environment containing an arrangement of components.

Examples:

- Business Management Workspace.
- Document Production Workspace.
- Graphic Design Workspace.
- Finance Workspace.
- POS Workspace.
- Technical Monitoring Workspace.

A workspace defines which components are present and how they are arranged.

## **3.2 Workspace Profile**

A Workspace Profile is a saved configuration that can be used to create or restore a workspace.

It may contain:

- Workspace name.
- Layout structure.
- Component identities.
- Component positions.
- Component sizes.
- Docking relationships.
- Monitor placement preferences.
- Visibility settings.
- Approved context configuration.
- Optional session restoration information.

A profile does not contain the user's business permissions.

Sharing a workspace profile must never grant access to information or functions that the recipient is not already authorised to use.

## **3.3 Component**

A Component is an independently identifiable Doku interface element.

Examples:

- Inventory Catalogue.
- Customer Details.
- Sales Overview.
- Finance Dashboard.
- File Explorer.
- Document Preview.
- AI Assistant.
- Notification Panel.

Components are provided by Doku divisions or approved extensions.

A component declares its supported display and layout behaviours through the Component SDK.

## **3.4 Window**

A Window is a visible operating-system or Doku-managed presentation container holding one or more components.

A window can be:

- Docked.
- Floating.
- Detached.
- Minimized.
- Maximized.
- Resized.
- Restored.

A detached window may operate independently of the primary Doku window while remaining under Workspace Manager's control.

## **3.5 Workspace Session**

A Workspace Session represents the currently active working state.

It may include:

- Open workspaces.
- Visible components.
- Active component.
- Window positions.
- Current layout.
- Temporary panel visibility.
- Supported restoration state.

A session is not necessarily a permanent profile. Users may make temporary changes without modifying their saved profile.

# **4. Global Workspace Interface**

Workspace Manager integrates with the Doku Global Interface Shell.

The shell remains consistent across Doku divisions.

## **4.1 Global interface layout**

\
┌──────────────────────────────────────────────────────────────────────────┐\
│ DOKU  [Business Context] [Workspace ▼] [Command Bar] [Notifications]     │\
├─────────────┬────────────────────────────────────────────────────────────┤\
│             │ WORKSPACE TOOLBAR                                           │\
│ GLOBAL      │ [Layout] [Add Component] [Arrange] [Save] [More]            │\
│ NAVIGATION  ├────────────────────────────────────────────────────────────┤\
│             │                                                            │\
│ Command     │                                                            │\
│ Centre      │                                                            │\
│             │                                                            │\
│ POS         │                ACTIVE WORKSPACE                             │\
│             │                                                            │\
│ Inventory   │  ┌──────────────────────┬─────────────────────────────┐     │\
│             │  │                      │                             │     │\
│ Printing    │  │ Component A          │ Component B                 │     │\
│             │  │                      │                             │     │\
│ Finance     │  │                      │                             │     │\
│             │  ├──────────────────────┴─────────────────────────────┤     │\
│ Creative    │  │                                                   │     │\
│             │  │ Component C                                       │     │\
│ Operations  │  │                                                   │     │\
│             │  └───────────────────────────────────────────────────┘     │\
│             │                                                            │\
├─────────────┴────────────────────────────────────────────────────────────┤\
│ STATUS / ACTIVITY / BACKGROUND OPERATIONS                                │\
└──────────────────────────────────────────────────────────────────────────┘\


## **4.2 Global workspace controls**

The workspace toolbar contains:

- Workspace selector.
- Layout selector.
- Add Component.
- Arrange Components.
- Save Workspace.
- Restore Workspace.
- Display Settings.
- Workspace History.
- Workspace Settings.

The toolbar should adapt to the current workspace and user permissions.

## **4.3 Workspace selector**

The selector allows users to:

- View active workspace.
- Switch workspaces.
- Create a workspace.
- Open a saved profile.
- Rename a workspace.
- Duplicate a workspace.
- Close a workspace.
- Manage workspace profiles.

The selector should show recently used workspaces and pinned favourites.

# **5. Workspace Layout Engine**

## **5.1 Purpose**

The Layout Engine determines how components are arranged within a workspace.

It must support both structured arrangements and flexible layouts.

Users should not be restricted to a single fixed interface arrangement.

## **5.2 Supported layout types**

Doku V1 defines six foundational layout types.

[Main Tab — meaGUI  documentation](https://images.openai.com/static-rsc-4/F5fou_07e8zrZ4_WvunMxvqmHLnBnS1adR2WCnaLlYRbdF8-NKwyWBgl-tAwN7u5v0YIvARypnw1eMKtydWAeApnDNROT9AHbpf35WrHXN7UsIZT3YpC0jWHCUn6Uw2xzy0CINv-EsDsBhe7tCBZ1YJDLU_aj6pqV2w6Si8SaS8?purpose=inline)

**1. Split Layout**

Divides the workspace into two or more resizable regions.

[react-mosaic-component examples - CodeSandbox](https://images.openai.com/static-rsc-4/aFpqKrN8qNQ0rfGY6ZN9W4jdXkxy5Hrsu2oeherUPfcMuqq2JOjUwKh_jP_x0kdF-4e8SaTw1S3Q-jKTzhNX8JkbAPuoVqv28Vo4XStIJd0Jv8SZS8_Vdp8DamkEEdetJ-u9c_fs_fncADw-Fb82kOaLLhRhn0tdHdhceON5aj8?purpose=inline)

**2. Grid Layout**

Arranges components in rows and columns.

[Tour | Workona](https://images.openai.com/static-rsc-4/JK_JpA2s51p_ZBm9cjaL1fwI67lABM2hFsW-8jffCPikOe2JzgUJWgjFpHs3mkilAlKLbNgkhi-lkIriKELFuj4_tjpw2SSvZa1ts5PgvY5Y0Xww9aKKHQOdk5WEMnzjC5LKNVHHKnevmT_d9UV1Ec7Lba7Udj4Jp7FooiDLy6g?purpose=inline)

**3. Tabbed Layout**

Groups components behind selectable tabs.

[evl | SAGE3 Alpha Version Available - Users: Please Help Test and Provide Feedback](https://images.openai.com/static-rsc-4/AGfBy7013cxSdIJUvJF7NYOnrakTQU3Wi2nYAReJTUfTOxz9o_-GxuSEJI8JngME1dsURrRwMBjUMs2Aj8hUvkF0df5gsrRGVgi4CHESoYp8sxDtdZINYNarqDh_8rKSri4BsQaB26MKunPzdMbEFyFDy6xWSM7JLVsBkjr4TJ8?purpose=inline)

**4. Freeform Layout**

Allows independent positioning and sizing.

[MongoDB Split Panel Views for Data Exploration](https://images.openai.com/static-rsc-4/15tSQOVWQaG6_KjRuvnlH5acoS3wvy-f9VpnHFi0LVUd3104XuxuOvjNBcSYE9mKMqcSMEXoBBtpWhzURQlYry3YC6m7qNP6PqmvnOaQkmhAmzx-yvFYi6jBZS8C47rtd8o7YrRfaZ3d8pfDupn9NnPOuJzHDJBReuCkFteSrx0?purpose=inline)

**5. Nested Layout**

Combines multiple layout structures.

[デスクトップアプリケーションのUIパターン - ウインドウ編（公開版） / UI Patterns of Desktop Applications - Window Layouts - Speaker Deck](https://images.openai.com/static-rsc-4/qB-3wkjkCyyz5RZCsNg6sNGc7fwzMSDzhhQzpRhQpQer7rrIaGo6MhU2BzGnL-s-QxKj0NvjnThgBn9wNtaNOtMbZhbe3N6W9MoQYl_zMggF5ulAPN8DbqnlD4_zW8aOa4MvuFqiDxQI6WWXsCxDW7w-fqg_2RFWzChIc2Nd46A?purpose=inline)

**6. Docked Layout**

Anchors components to defined workspace regions.

These layouts may be combined where supported.

## **5.3 Split Layout**

Split Layout divides available workspace space between components.

Supported arrangements:

- Vertical split.
- Horizontal split.
- Multiple regions.
- Nested splits.

Users can adjust the relative sizes of regions using draggable dividers.

## **5.4 Grid Layout**

Grid Layout positions components in a structured grid.

Users can:

- Add grid regions.
- Resize regions.
- Rearrange components.
- Span components across multiple cells.
- Change the number of rows and columns.

Grid layouts should adapt to available screen space.

## **5.5 Tabbed Layout**

Tabbed Layout groups related components.

Examples:

- Customer Details.
- Customer Orders.
- Customer Account History.

Users can switch between tabs without permanently closing components.

The system should clearly distinguish between:

- A tab representing a component.
- A tab representing a document or record within a component.

## **5.6 Freeform Layout**

Freeform Layout provides flexible component positioning.

Users can:

- Move components.
- Resize components.
- Overlap floating components.
- Bring a component to the foreground.
- Minimise or maximise components.
- Place components in preferred positions.

Freeform is particularly useful for users working across large monitors.

## **5.7 Nested Layout**

Nested Layout allows one workspace region to contain another layout.

For example:

- Main workspace split into left and right.
- Left side contains a tabbed component group.
- Right side contains a vertical split.
- Bottom region contains a notification or activity panel.

This creates complex layouts without requiring every component to operate as a separate window.

## **5.8 Docked Layout**

Docked Layout anchors components to designated regions.

Possible docking positions:

- Left.
- Right.
- Top.
- Bottom.
- Centre.
- Floating.

Docking relationships must remain predictable and reversible.

# **6. Component Window Management**

## **6.1 Purpose**

Component Window Management controls how individual Doku components appear and behave within the desktop environment.

It provides the interaction model that allows users to move naturally between business functions without repeatedly opening and closing entire application screens.

## **6.2 Supported window states**

Every compatible component should support the relevant subset of these states:

| State     | Behaviour                                       |
| --------- | ----------------------------------------------- |
| Docked    | Attached to a defined workspace region          |
| Floating  | Displayed as an independently positioned panel  |
| Detached  | Displayed in a separate operating-system window |
| Minimized | Hidden while remaining available                |
| Maximized | Expanded to available workspace or window area  |
| Restored  | Returned to its previous size and position      |
| Hidden    | Not currently displayed                         |
| Closed    | Removed from the active workspace               |

A component must declare which states it supports. Some components, particularly specialised controls or embedded workflows, may not support every state.

## **6.3 Component title bar**

A standard Doku component title bar should contain:

- Component name.
- Optional status indicator.
- Context information, where relevant.
- Component-specific actions.
- Pin or keep-visible control, where supported.
- Dock or detach control, where supported.
- Minimise.
- Maximise or restore.
- Close.

\
┌───────────────────────────────────────────────────────────────┐\
│ Inventory Catalogue     [Branch: Main]        [⋯] [—] [□] [×] │\
├───────────────────────────────────────────────────────────────┤\
│                                                               │\
│                    COMPONENT CONTENT                          │\
│                                                               │\
└───────────────────────────────────────────────────────────────┘\


The title bar must remain consistent across Doku components, while allowing approved component-specific actions.

## **6.4 Moving components**

Users can move compatible components by:

- Dragging the title bar.
- Using an Arrange command.
- Selecting a destination from a docking menu.
- Using a workspace management command.
- Asking Doku Intelligence to reposition a component.

The interface should provide a clear placement preview before the component is dropped into a new layout region.

## **6.5 Resizing components**

Resizing should support:

- Horizontal resizing.
- Vertical resizing.
- Corner resizing.
- Layout divider adjustment.
- Snap-to-region behaviour.
- Minimum and maximum component dimensions.

Each component declares its minimum usable size.

Workspace Manager must not force a component into a size that makes its primary functions unusable.

## **6.6 Detaching components**

Detaching moves a component from the main Doku window into a separate window.

Examples:

- Detach a customer record while working in POS.
- Detach File Explorer while using Creative Studio.
- Detach a financial report while reviewing business performance.
- Detach System Monitor while troubleshooting a device.

A detached component retains its identity, permissions and current business context.

Closing the main Doku window must not silently destroy unsaved work in detached components.

## **6.7 Window focus and stacking**

Workspace Manager manages focus and window ordering.

It should support:

- Bring to front.
- Send to back.
- Switch between open windows.
- Show all windows.
- Restore previous focus.
- Identify the active window.

Doku should avoid unnecessary focus stealing, especially when users are entering data or completing transactions.

# **7. Multi-Monitor Manager**

## **7.1 Purpose**

Multi-Monitor Manager enables Doku to use multiple displays as one coordinated working environment.

This is important for users who need to view several business functions simultaneously.

For example, a printing business might use:

- Monitor 1 for Printing Centre.
- Monitor 2 for Creative Studio.
- Monitor 3 for customer orders and communication.

## **7.2 Display detection**

Workspace Manager should identify available displays and retrieve supported information:

- Display identifier.
- Display name.
- Resolution.
- Available display area.
- Scaling factor.
- Primary display status.
- Display orientation, where available.
- Connection and availability status.

Information must be retrieved through the operating-system display integration layer.

## **7.3 Display arrangement**

Users can configure the arrangement of Doku windows across available displays.

\
MULTI-MONITOR ARRANGEMENT\
\
┌──────────────────────────────┐  ┌──────────────────────────────┐\
│                              │  │                              │\
│         DISPLAY 1            │  │         DISPLAY 2            │\
│         PRIMARY              │  │                              │\
│                              │  │                              │\
│    Business Management       │  │      Creative Studio         │\
│                              │  │                              │\
└──────────────────────────────┘  └──────────────────────────────┘\
\
&#x20;                        [Apply Arrangement]\


The display arrangement editor should allow users to:

- Identify each display.
- Set the primary display where operating-system permissions allow.
- Change the logical display arrangement through supported system settings.
- Select a target display for a component.
- Preview the proposed workspace arrangement.
- Restore a previous arrangement.

Workspace Manager should not attempt to override operating-system display restrictions.

## **7.4 Component placement across monitors**

Users can move components between monitors through:

- Drag and drop.
- Component window menus.
- Arrange Workspace.
- Display-specific component lists.
- Conversational commands.

Example:

"Move the Finance Overview to my second monitor."

Doku should identify the destination display, check whether the component supports the target size and apply the placement if authorised.

## **7.5 Monitor disconnection**

If a display is disconnected:

1. Detect the display change.
2. Identify components positioned on the unavailable display.
3. Move affected components to an available display using a safe fallback arrangement.
4. Preserve their open state where possible.
5. Notify the user.
6. Offer to restore the previous arrangement if the display becomes available again.

Workspace Manager must never leave essential windows inaccessible merely because a monitor has been disconnected.

## **7.6 Resolution and scaling changes**

When display resolution or scaling changes, Workspace Manager should recalculate usable component sizes and positions.

It must account for:

- Different display resolutions.
- Mixed scaling factors.
- Portrait and landscape orientations.
- Different physical display sizes.
- Window-manager limitations.

Saved coordinates should be interpreted relative to a display profile, not blindly reused as absolute screen coordinates.

# **8. Workspace Profiles**

## **8.1 Purpose**

Workspace Profiles allow users to save and reuse working arrangements.

They make it possible to switch between different types of work without manually rearranging components every time.

## **8.2 Profile information**

A profile should contain:

| Field                | Description                                 |
| -------------------- | ------------------------------------------- |
| Profile ID           | Unique identifier                           |
| Profile name         | User-defined name                           |
| Description          | Purpose of the profile                      |
| Owner                | User or organisation                        |
| Scope                | Personal, departmental or organisation-wide |
| Layout definition    | Component arrangement                       |
| Component references | Components used                             |
| Display preferences  | Preferred display placement                 |
| Context preferences  | Approved workspace context                  |
| Creation date        | Original creation date                      |
| Updated date         | Last modification                           |
| Profile version      | Configuration version                       |

A profile stores configuration and references, not copies of underlying business data.

## **8.3 Profile types**

### **A. Personal Profiles**

Created and maintained by an individual user.

Examples:

- My Daily Workspace.
- My Finance Workspace.
- My Creative Workspace.

### **B. Departmental Profiles**

Shared with authorised users in a department.

Examples:

- Printing Department Workspace.
- Finance Department Workspace.
- Customer Service Workspace.

### **C. Organisation Profiles**

Published by authorised administrators for wider organisational use.

Examples:

- Standard Cashier Workspace.
- Branch Manager Workspace.
- Business Owner Workspace.

## **8.4 Profile library**

The Profile Library displays available profiles.

Users can:

- Browse profiles.
- Search profiles.
- Filter by category.
- Preview layouts.
- Open profiles.
- Duplicate profiles.
- Edit permitted profiles.
- Pin favourites.

The library should distinguish personal, departmental and organisation profiles.

## **8.5 Profile creation**

Users can create profiles in two ways:

**Save current workspace**

Captures the current compatible layout and settings.

**Create new profile**

Starts with a blank or selected layout and allows users to add components.

Before saving, the interface should show which components and display preferences will be included.

## **8.6 Profile sharing**

Authorised users can publish profiles to approved audiences.

Sharing a profile must not share:

- Business credentials.
- Private file contents.
- Session tokens.
- Authentication state.
- Unauthorised business context.
- Permission grants.

The recipient receives a layout definition and component references. Doku independently checks the recipient's permissions when opening it.

## **8.7 Profile portability**

Profiles may be synchronised across a user's approved Doku installations.

However, restoration must account for:

- Installed components.
- Component versions.
- Available monitors.
- Local display configuration.
- User permissions.
- Organisation context.
- Operating-system differences.

A profile that cannot be fully restored should be adapted safely, with the unavailable elements explained.

# **9. Workspace Creation and Management**

## **9.1 Creating a workspace**

Users can create a workspace through:

- The Workspace Selector.
- The Workspace Manager.
- The global Command Bar.
- Doku Intelligence conversational commands.

The creation process should be lightweight.

Users should be able to begin with:

- Blank workspace.
- Standard layout.
- Existing profile.
- Suggested workspace.
- Duplicate of an existing workspace.

## **9.2 Workspace management actions**

| Action    | Description                                   |
| --------- | --------------------------------------------- |
| Create    | Establish a new workspace                     |
| Open      | Activate an existing workspace                |
| Rename    | Change its name                               |
| Duplicate | Create a copy                                 |
| Save      | Save its current configuration                |
| Reset     | Return to its saved state                     |
| Close     | Remove it from the active session             |
| Archive   | Retain without showing in normal active lists |
| Delete    | Remove an authorised saved workspace          |

Deleting a workspace profile must not delete the business records or documents accessed through that workspace.

## **9.3 Workspace switching**

Workspace switching should be fast and predictable.

The interface should support:

- Workspace selector.
- Keyboard shortcuts.
- Recent workspace history.
- Pinned workspace favourites.
- Conversational switching.

Switching workspaces must preserve unsaved business work through the relevant component's own save and recovery mechanisms.

Workspace Manager should not assume that hiding a component means its underlying work has been saved.

# **10. Session Management and Restoration**

## **10.1 Purpose**

Session Management helps users return to their previous working environment.

It coordinates workspace restoration while leaving business-data recovery to the relevant components and platform services.

## **10.2 Session information**

Where supported, session state may include:

- Active workspace.
- Open workspaces.
- Open components.
- Window positions.
- Component sizes.
- Layout configuration.
- Active component.
- Selected display.
- Approved restoration metadata.

It should not store sensitive credentials, access tokens or private business data merely to reproduce the interface.

## **10.3 Restoration triggers**

Restoration may occur when:

- Doku starts.
- A user signs in.
- A user selects Restore Session.
- A user opens a saved workspace profile.
- An administrator applies an approved departmental profile.

## **10.4 Restoration checks**

Before restoration, Workspace Manager should verify:

1. The component is installed.
2. The component version is compatible.
3. The user has permission to open it.
4. The required organisation context is available.
5. The target display exists or can be replaced.
6. The component supports the requested layout.
7. Any required external services are available.

## **10.5 Restoration interface**

\
RESTORE PREVIOUS WORKSPACE\
\
Your previous workspace can be restored.\
\
Available:\
✓ Command Centre\
✓ Inventory Centre\
✓ Customer Centre\
\
Needs attention:\
! Creative Studio update available\
! Second monitor is unavailable\
\
[Restore Workspace] [Restore with Changes] [Start Fresh]\


Users should be able to restore a compatible session without being blocked by an unavailable optional component.

## **10.6 Crash recovery**

If Doku closes unexpectedly, Workspace Manager should recover the last safely persisted workspace state.

Recovery must distinguish:

- Workspace layout restoration.
- Component state restoration.
- Business transaction recovery.

For example, restoring the POS window must not imply that an interrupted sale was successfully completed.

# **11. Component Discovery and Workspace Composition**

## **11.1 Purpose**

Users should be able to add the tools they need without navigating through multiple disconnected application screens.

Component Discovery provides a searchable catalogue of installed and authorised Doku components.

## **11.2 Add Component interface**

\
┌─────────────────────────────────────────────────────────────────┐\
│ ADD COMPONENT                                                   │\
├─────────────────────────────────────────────────────────────────┤\
│ Search components...                                            │\
│                                                                 │\
│ BUSINESS MANAGEMENT                                             │\
│ [Command Centre] [Finance Overview] [Inventory Catalogue]      │\
│                                                                 │\
│ CUSTOMERS & SALES                                               │\
│ [Customer Details] [Sales Overview] [POS Terminal]             │\
│                                                                 │\
│ CREATIVE & PRINTING                                             │\
│ [Document Editor] [Design Canvas] [Printing Queue]              │\
│                                                                 │\
│ SYSTEM                                                         │\
│ [File Explorer] [System Monitor] [Notifications]                │\
│                                                                 │\
│                              [Add Selected Component]           │\
└─────────────────────────────────────────────────────────────────┘\


## **11.3 Component discovery information**

Each component listing should display:

- Component name.
- Description.
- Owning Doku division.
- Availability.
- Compatibility.
- Required permissions.
- Supported layouts.
- Whether it can be detached.
- Whether it supports multiple instances.

## **11.4 Multiple component instances**

A component may support multiple instances where its functionality permits.

Examples:

- Two different customer records.
- Two inventory views for different branches.
- Multiple document previews.
- Two system-monitor panels.

The Component SDK must define whether multiple instances are supported and how each instance receives its context.

Workspace Manager must not create duplicate instances of a component that declares itself single-instance.

## **11.5 Missing components**

If a saved profile references a component that is not installed or available, Workspace Manager should:

- Identify the missing component.
- Preserve the rest of the layout.
- Explain why the component is unavailable.
- Offer an approved installation or activation route if available.
- Avoid silently substituting an unrelated component.

Component installation remains under Doku's established deployment and security controls.

# **12. Workspace Templates**

## **12.1 Purpose**

Workspace Templates provide ready-made arrangements for common business tasks.

They make Doku easier to use, particularly for people who do not want to design their own layouts.

Templates are starting points. They must remain editable.

## **12.2 Initial template library**

[ImenPOS — Modern POS Dashboard UI Design for Retail Web App by Aldi Dwi Kurniawan on Dribbble](https://images.openai.com/static-rsc-4/eMSrnGocLtD5-X3ipw6v8Apm4umgVQgqux2NRurXVDqanblJQjAYP2rXbVfBvp_OGNJCxCH8vyDtmIQMvLSuBRJlYBU8N2t2oK5wSmwuTTttdsBOQUmUX4FsKXZE3QyYrhGd8JvQMFPHCsCgCshyE2CKCprrjuU-lh6c6rhLgNQ?purpose=inline)

**Business Management**

Command Centre, Business Performance, Tasks, Notifications and operational overview.

[Point of Sale Desktop Application](https://images.openai.com/static-rsc-4/Pf9ZZQypmWN4fuMDb5syvOIJRBBSOJP60KvUUKKQjVAqphwZhDmGo25BR4IYUuspsQ8LyP_l-BW75sOYg4kOt4Wo-uGsjZuxJkzatttDrakY5DkG50DrI1AYzB_9ZIUwsA6gFI8DXNJCBwlU7S5Zj37yLYLmywuGFTCNfqLvSDk?purpose=inline)

**POS Operations**

POS Terminal, Customer Details, Product Lookup and Sales Activity.

[The Importance of Small Business Inventory Management](https://images.openai.com/static-rsc-4/NBxRqwqgf6Y4PSVDsaZt8ipLORSryJeQX2uKDiBr1vLQWO1UIROMGFZ-bHqL9P-CX60zpX9sCkZCLkLnlGze24K54co6lfL1SfPKFDuEniHcUqnitbOOWYWlVQVhVTzLFfXt6J6WFuUCbmdenshOjrSXGozH_waCP6lL8mYUbLI?purpose=inline)

**Inventory Management**

Inventory Catalogue, Stock Overview, Stock Movements and Procurement Alerts.

[Top 10 Best Vector Graphic Design & Digital Drawing Software: Free and Paid](https://images.openai.com/static-rsc-4/24AbwYZa6j1s3ogYi6Ld5z70gmuNgdfphDip7km01DZ18pl_ymRP98zPnyglV7rjQSbsja0BszrNQ2UTdTMwbgKSuVNTRjCkBRKLMSPb55s0y3Crek89NjzGLAYM8v4oG_e2EqD8n0ClrbbkGCVhGlsIlaYI_ouu2BzUrY4thho?purpose=inline)

**Graphic Design**

Design Canvas, Asset Library, Properties, Layers and Creative Assistant.

[Soda PDF 12: 1-Year Subscription | StackSocial](https://images.openai.com/static-rsc-4/I0R6PGbJNZmfP-EJxfCWEASj_JjhCJqAU9Gtp9F5bkT-Wpb8tIysUu6nwWXDdy2jqBbwEMb-9ZUYrlGY47AH8dt10mBjz9wFTKLysfX4xDL2CoJd9-0IGzLxL9nH6nhVvGsPEUU_Pvo72v2H3Ezti8IqFwdii0f_CfyCaYwvdrU?purpose=inline)

**Document Production**

Document Editor, Preview, File Explorer and Printing Centre.

[Accounting software dashboard by Priyanka Tala on Dribbble](https://images.openai.com/static-rsc-4/mqsYeEACTEg9gfpOH2ZNvc_9nOkkuzls1jpbQLAccQFsXnoz1gQyc00Rf7QHl1ropoImMc9Is5eAwxjWl1lRCksGOWFCX77O6437PzJMj83JBM5N1LkjXwWqabjxDqN3Ahd0DcdvKw4zDAIuOpB9aurKWdU2rqgXfLJ-mdW1sUA?purpose=inline)

**Financial Management**

Finance Overview, Cash Management, Receivables and Financial Reports.

[XTweaks - Payhip](https://images.openai.com/static-rsc-4/JBIZPNr6_JI0OzoN4-Yhl6KsMiTSm3t9EElPPpc4W4Yk7FSaedvwoga7ajpEUSrd_djKqRIMr7VtvCIY9hGZkgW9qe1ParDDiDBjodO0-728LMVjkwPq4eV_lHounOivOElGdvwgbeKESEkDXj_jpsjLYT1OhcKOI3iM2OCaPQI?purpose=inline)

**Technical Monitoring**

System Guardian, System Monitor, Diagnostics and Device Activity.

## **12.3 Industry-aware templates**

Workspace templates can be recommended based on the selected Business Profile.

For example, a Stationery & Printing business may receive:

- Printing Operator Workspace.
- Graphic Design Workspace.
- Customer Service Workspace.
- POS Workspace.
- Inventory Management Workspace.
- Business Owner Workspace.

A restaurant may receive:

- Restaurant Operations Workspace.
- POS Workspace.
- Kitchen Operations Workspace.
- Inventory Workspace.
- Customer Management Workspace.

These templates must not prevent users from adding other available components.

## **12.4 Role-aware templates**

Templates can also be recommended according to a user's role.

Examples:

- Business Owner.
- Branch Manager.
- Cashier.
- Printing Operator.
- Stock Controller.
- Finance Officer.
- IT Administrator.

The template determines the initial layout, not the user's permissions.

# **13. Doku Intelligence — Conversational Workspace Management**

## **13.1 Purpose**

Doku Intelligence should allow users to control their working environment through natural language.

Users should not have to understand docking terminology, window coordinates or layout configuration to organise their workspace.

## **13.2 Conversational commands**

Examples:

**Opening components**

"Open Inventory and Customer Details."

**Rearranging components**

"Put Inventory on the left and Customer Details on the right."

**Moving components**

"Move the document preview to my second monitor."

**Resizing components**

"Give the design canvas more space."

**Creating workspaces**

"Create a workspace for printing operations."

**Saving profiles**

"Save this arrangement as My Daily Business Workspace."

**Restoring layouts**

"Restore my document production workspace."

**Managing clutter**

"Minimise everything except the POS and customer panel."

## **13.3 Conversational execution workflow**

Workspace commands should follow the established Doku orchestration architecture.

\
USER REQUEST\
&#x20;    │\
&#x20;    ▼\
REQUEST INTERPRETATION\
&#x20;    │\
&#x20;    ▼\
WORKSPACE CONTEXT CHECK\
&#x20;    │\
&#x20;    ▼\
COMPONENT AND LAYOUT IDENTIFICATION\
&#x20;    │\
&#x20;    ▼\
AUTHORITY AND PERMISSION CHECK\
&#x20;    │\
&#x20;    ▼\
PROPOSED WORKSPACE CHANGE\
&#x20;    │\
&#x20;    ▼\
EXECUTION\
&#x20;    │\
&#x20;    ▼\
LAYOUT VERIFICATION\
&#x20;    │\
&#x20;    ▼\
USER FEEDBACK\


## **13.4 Confirmation rules**

Low-risk presentation changes can be executed directly when the user has clearly requested them.

Examples:

- Moving a component.
- Resizing a panel.
- Switching workspace.
- Opening an authorised component.

Additional confirmation may be necessary for actions that:

- Replace a saved organisation-wide profile.
- Change a shared departmental workspace.
- Close components containing unsaved work.
- Disrupt another user's shared workspace.
- Change persistent organisation-wide settings.

Doku must explain the proposed change before executing consequential operations.

## **13.5 AI workspace recommendations**

Doku may recommend layouts based on:

- User role.
- Active business profile.
- Current task.
- Commonly used components.
- Display availability.
- User-approved workspace preferences.

Example:

"You are processing printing jobs. Would you like the Printing Queue, Customer Details and File Preview arranged together?"

Recommendations must not silently replace a user's active workspace.

## **13.6 AI workspace memory**

Workspace Manager may retain user-approved preferences, such as:

- Frequently used layouts.
- Preferred component positions.
- Preferred monitor assignments.
- Preferred workspace profiles.

These preferences must remain inspectable and subject to the user's memory and personalisation controls.

# **14. Workspace Context System Integration**

## **14.1 Purpose**

The Workspace Context System enables components to exchange approved contextual references.

It is essential for a unified Doku environment.

Without context sharing, users would repeatedly need to search for the same customer, product, document or business record in different components.

## **14.2 Example interactions**

| User action                    | Context passed                                   |
| ------------------------------ | ------------------------------------------------ |
| Select a customer in POS       | Customer reference to Customer Centre            |
| Select a product in Inventory  | Product reference to Procurement                 |
| Select a printing job          | Job reference to File Preview                    |
| Select a financial transaction | Transaction reference to Finance reporting       |
| Select a USB device            | Device reference to System Guardian              |
| Select a business branch       | Approved branch context to compatible components |

## **14.3 Context types**

Potential context categories include:

- Business.
- Organisation.
- Branch.
- Department.
- User.
- Customer.
- Supplier.
- Product.
- Order.
- Printing job.
- Financial record.
- File.
- Device.
- Application.
- Task.
- Workflow.

## **14.4 Context rules**

The Workspace Context System must:

1. Use typed, versioned context contracts.
2. Identify the context's source.
3. Respect user permissions.
4. Avoid transmitting unnecessary business data.
5. Allow components to declare supported context types.
6. Allow users to understand significant context changes.
7. Prevent context sharing from becoming an indirect permission bypass.

A component receiving a customer reference must independently retrieve only the customer information it is authorised to access.

## **14.5 Context visibility**

Users should be able to identify the active business and branch context.

Where a component is operating under a different context from the global workspace, the interface must make that difference visible.

# **15. Workspace Organisation and Personalisation**

## **15.1 Purpose**

Workspace Manager should allow users to personalise the environment without requiring technical configuration.

Personalisation should cover both visual presentation and working behaviour.

## **15.2 Workspace appearance**

Supported preferences include:

- Light, dark and system themes.
- Component density.
- Window borders and title-bar presentation.
- Workspace background.
- Panel spacing.
- Component labels.
- Interface scaling.
- Font preferences.
- Accent colour.
- Animation preferences.
- Workspace navigation presentation.

These settings must remain consistent with the Doku Global Design System.

## **15.3 Workspace navigation preferences**

Users may choose between:

- Sidebar workspace navigation.
- Compact workspace selector.
- Recent workspace navigation.
- Pinned workspace navigation.

The chosen navigation mode must not remove access to essential global navigation or system controls.

## **15.4 Workspace shortcuts**

Workspace Manager should support configurable keyboard shortcuts for common operations.

Examples:

| Shortcut action           | Purpose                    |
| ------------------------- | -------------------------- |
| Open workspace selector   | Switch workspaces          |
| New workspace             | Create a workspace         |
| Save workspace            | Save current arrangement   |
| Restore workspace         | Restore saved arrangement  |
| Add component             | Open component discovery   |
| Show all windows          | Display open components    |
| Next component            | Move focus                 |
| Previous component        | Move focus                 |
| Minimise active component | Minimise current component |
| Maximise active component | Expand current component   |

Exact key combinations should be configurable and must avoid conflicts with operating-system and component shortcuts.

## **15.5 Accessibility**

Workspace Manager must support:

- Keyboard navigation.
- Screen-reader-compatible labels where supported.
- High-contrast presentation.
- Scalable text and controls.
- Clear focus indicators.
- Accessible docking and resizing alternatives.
- Reduced motion.
- Logical navigation order.

Dragging must never be the only way to perform an essential workspace operation.

# **16. Workspace Administration**

## **16.1 Purpose**

Workspace Administration provides organisational control over shared workspace profiles and policies.

It complements Enterprise Administration rather than replacing it.

## **16.2 Administrative capabilities**

Authorised administrators can:

- Publish organisation workspace profiles.
- Create departmental templates.
- Assign default profiles to roles.
- Restrict profile modification.
- Set profile ownership.
- Manage shared workspace visibility.
- Archive obsolete profiles.
- Review profile changes.
- Configure restoration policies.

## **16.3 Workspace policy categories**

### **Profile policies**

- Who can create profiles.
- Who can publish profiles.
- Who can modify shared profiles.
- Who can delete organisation profiles.
- Whether profiles require approval.

### **Restoration policies**

- Default startup workspace.
- Whether previous sessions can be restored.
- Whether shared profiles are automatically updated.
- How unavailable components are handled.

### **Component policies**

- Which components may be included in shared templates.
- Which components may be detached.
- Whether specific components require dedicated windows.
- Whether multiple instances are permitted.

### **Display policies**

- Whether organisational display arrangements are recommended.
- Whether certain layouts are required for particular roles.
- Whether shared profiles can include display preferences.

Administrative policies must remain within the existing Authority and Configuration services.

# **17. Workspace History and Change Management**

## **17.1 Purpose**

Workspace History records significant changes to workspace configurations.

It helps users understand how a workspace evolved and recover previous arrangements.

## **17.2 Recorded changes**

Examples:

- Workspace created.
- Workspace renamed.
- Component added.
- Component removed.
- Component moved.
- Layout changed.
- Profile saved.
- Profile published.
- Profile updated.
- Profile restored.
- Workspace archived.

## **17.3 Version history**

Saved workspace profiles should support version history where appropriate.

A user may:

- View previous versions.
- Compare layout changes.
- Restore a previous version.
- Duplicate an earlier version.
- Identify who modified a shared profile.

Restoring a profile version must not roll back component versions, permissions or business records.

## **17.4 Recovery**

Where a workspace configuration becomes unusable, users should be able to:

- Restore the last valid saved profile.
- Return to a standard layout.
- Open a recovery workspace.
- Remove unsupported component references.
- Rebuild the workspace without deleting business data.

# **18. Performance and Resource Management**

## **18.1 Purpose**

Workspace Manager must support complex arrangements without allowing the user interface to become unnecessarily slow or unstable.

Opening more components should not automatically mean that every component continuously performs expensive background operations.

## **18.2 Component lifecycle coordination**

Workspace Manager should coordinate with the Component Runtime to manage component presentation and lifecycle.

Possible component states include:

- Not loaded.
- Loading.
- Active.
- Visible.
- Hidden.
- Suspended.
- Restoring.
- Failed.
- Closed.

The exact lifecycle contract belongs to the Component SDK and Runtime specifications.

## **18.3 Resource-aware behaviour**

The system may:

- Suspend inactive components when safe.
- Reduce unnecessary background refresh.
- Avoid loading duplicate component resources.
- Restore suspended components when requested.
- Inform users when system resources are limited.

Suspension must not interrupt transactions, file transfers, printing jobs or other operations that must continue.

## **18.4 Performance requirements**

Workspace Manager should aim for:

- Responsive window movement and resizing.
- Smooth workspace switching.
- Predictable docking behaviour.
- Minimal unnecessary layout recalculation.
- Efficient profile loading.
- Recovery from component failures without crashing the entire Doku desktop.

Actual performance targets must be measured on the supported V1 hardware baseline and recorded in the existing performance specification.

# **19. Error, Recovery and Edge Cases**

Workspace Manager must handle common environmental failures gracefully.

| Condition                      | Expected behaviour                                         |
| ------------------------------ | ---------------------------------------------------------- |
| Component fails to load        | Display an error in its workspace region                   |
| Component crashes              | Isolate the failure and preserve other components          |
| Display disconnected           | Relocate affected windows safely                           |
| Saved component missing        | Preserve the rest of the profile                           |
| Component version incompatible | Explain the incompatibility                                |
| User lacks permission          | Hide or disable the unavailable component with explanation |
| Profile corrupted              | Offer recovery from a valid version                        |
| Session restoration fails      | Provide a partial restoration summary                      |
| Layout too small               | Adapt to minimum component dimensions                      |
| Component unresponsive         | Show status and available recovery                         |
| Doku closes unexpectedly       | Recover the last persisted workspace configuration         |

## **19.1 Component failure isolation**

A failure in one component must not automatically destroy the entire workspace.

Where technically possible:

- Preserve other component windows.
- Retain the workspace layout.
- Record the failed component identity.
- Allow the component to be restarted.
- Restore its state using its own recovery mechanism.

Workspace Manager must not claim that component data has been saved merely because the component window remains visible.

# **20. KivyMD Implementation Structure**

The following is a proposed implementation structure for Workspace Manager within the established Doku V1 architecture.

```

workspace_manager/
│
├── manifest.py
├── component.py
│
├── screens/
│   ├── workspace_home.py
│   ├── workspace_selector.py
│   ├── workspace_editor.py
│   ├── profile_library.py
│   ├── component_discovery.py
│   ├── display_manager.py
│   ├── session_manager.py
│   ├── workspace_history.py
│   └── workspace_settings.py
│
├── widgets/
│   ├── workspace_toolbar.py
│   ├── workspace_tab.py
│   ├── workspace_card.py
│   ├── component_title_bar.py
│   ├── component_container.py
│   ├── docking_preview.py
│   ├── layout_divider.py
│   ├── floating_window.py
│   ├── display_preview.py
│   ├── profile_card.py
│   ├── component_picker.py
│   └── restoration_summary.py
│
├── engines/
│   ├── layout_engine.py
│   ├── docking_engine.py
│   ├── window_engine.py
│   ├── monitor_engine.py
│   ├── profile_engine.py
│   ├── session_engine.py
│   └── context_engine.py
│
├── services/
│   ├── workspace_service.py
│   ├── profile_service.py
│   ├── component_registry_service.py
│   ├── display_service.py
│   ├── session_service.py
│   ├── restoration_service.py
│   ├── history_service.py
│   ├── preference_service.py
│   └── workspace_ai_service.py
│
├── adapters/
│   ├── window_adapter.py
│   ├── display_adapter.py
│   └── platform_adapter.py
│
├── models/
│   ├── workspace.py
│   ├── workspace_profile.py
│   ├── workspace_layout.py
│   ├── component_instance.py
│   ├── window_state.py
│   ├── display_configuration.py
│   ├── workspace_session.py
│   └── workspace_context.py
│
├── permissions/
│   └── workspace_permissions.py
│
└── tests/
    ├── test_layout_engine.py
    ├── test_docking_engine.py
    ├── test_profile_service.py
    ├── test_session_restoration.py
    ├── test_monitor_handling.py
    ├── test_context_engine.py
    └── test_workspace_permissions.py

```

This is a logical module proposal. The actual implementation must conform to the Doku V1 project structure, runtime boundaries and Component SDK.

## **20.1 Important KivyMD engineering consideration**

KivyMD provides the foundation for Doku's desktop interface, but sophisticated desktop window behaviour requires careful platform integration.

In particular:

- Independent native windows.
- Multi-monitor window positioning.
- Native window stacking.
- Per-window display information.
- Window decorations.
- Drag-and-drop between windows.
- DPI-aware placement.
- Restoration after display changes.

These capabilities must be validated against the selected Kivy, KivyMD, window-provider and operating-system versions.

Workspace Manager should use a platform adapter for capabilities that cannot be implemented consistently through Kivy alone.

It must not assume that a normal Kivy widget can automatically behave like an independently movable operating-system window.

# **21. Proposed API and Data Contracts**

Workspace Manager should expose versioned interfaces through the existing Doku API and Workspace API.

Illustrative endpoints:

| Endpoint                                       | Purpose                                |
| ---------------------------------------------- | -------------------------------------- |
| `GET /api/v1/workspaces`                       | List accessible workspaces             |
| `POST /api/v1/workspaces`                      | Create workspace                       |
| `GET /api/v1/workspaces/{id}`                  | Retrieve workspace                     |
| `PATCH /api/v1/workspaces/{id}`                | Update workspace                       |
| `DELETE /api/v1/workspaces/{id}`               | Delete workspace                       |
| `GET /api/v1/workspace-profiles`               | List available profiles                |
| `POST /api/v1/workspace-profiles`              | Create profile                         |
| `POST /api/v1/workspace-profiles/{id}/restore` | Request profile restoration            |
| `GET /api/v1/workspace-components`             | Discover available components          |
| `GET /api/v1/workspace-sessions/current`       | Retrieve current session metadata      |
| `POST /api/v1/workspace-sessions/restore`      | Request session restoration            |
| `GET /api/v1/workspace-history`                | Retrieve workspace history             |
| `GET /api/v1/workspace-displays`               | Retrieve supported display information |

These are proposed interface contracts, not a replacement for the existing Doku API specification.

## **21.1 Workspace layout data model**

A workspace layout should represent a structured arrangement rather than a collection of arbitrary screen coordinates.

Illustrative structure:

```

{
  "workspace_id": "workspace_business_management",
  "name": "Business Management",
  "layout_type": "split",
  "root": {
    "type": "split",
    "direction": "horizontal",
    "ratio": 0.35,
    "children": [
      {
        "type": "component",
        "component_id": "inventory.catalogue"
      },
      {
        "type": "split",
        "direction": "vertical",
        "ratio": 0.65,
        "children": [
          {
            "type": "component",
            "component_id": "customer.details"
          },
          {
            "type": "component",
            "component_id": "business.performance"
          }
        ]
      }
    ]
  },
  "version": 1
}

```

This illustrates the conceptual structure. Production contracts must include stable component-instance identifiers, validation rules, schema versioning and supported layout constraints.

## **21.2 Display placement data**

Display placement should use logical display references and relative positioning.

The system should not assume that the same monitor identifier or screen coordinates will exist on another computer.

A placement definition should therefore support:

- Preferred display.
- Relative position.
- Preferred dimensions.
- Minimum dimensions.
- Display fallback.
- Layout constraints.

## **21.3 Persistence**

Workspace configuration and session metadata should be persisted through the established Doku Data Service and applicable local storage architecture.

Workspace Manager must distinguish:

- User preferences.
- Personal workspace configurations.
- Shared workspace profiles.
- Temporary session state.
- Workspace history.

These categories may require different ownership, access and retention policies.

# **22. Security, Authority and Privacy Requirements**

Workspace Manager is responsible for presentation and composition, not permission enforcement.

The following requirements are mandatory:

1. Opening a component never grants additional permissions.
2. Sharing a workspace profile never grants access to its underlying business records.
3. Restoring a session requires fresh validation of the user's current authority.
4. Components must verify their own access to requested records.
5. Sensitive context must not be exposed through workspace metadata.
6. Authentication credentials and session tokens must not be stored in profiles.
7. Organisation-wide profile changes must follow administrative authority.
8. Detached windows retain the same security controls as embedded components.
9. Component failures must not expose data belonging to another user or organisation.
10. Workspace history must not unnecessarily retain sensitive document content.

## **22.1 Detached window security**

Detaching a component does not detach it from Doku's security model.

A detached component must retain:

- Authenticated identity.
- Organisation context.
- Applicable branch context.
- Permission checks.
- Session validity.
- Audit requirements.
- Data isolation.

If the user's session expires or access is revoked, detached components must respond appropriately.

# **23. V1 Implementation Scope**

Workspace Manager is foundational to the Doku desktop experience, so some capabilities must exist from the beginning.

However, the first release should not attempt to deliver every advanced desktop-window feature simultaneously.

## **23.1 V1 core requirements**

V1 core

| Capability                | V1 implementation                                         |
| ------------------------- | --------------------------------------------------------- |
| Workspace Selector        | Switch between workspaces                                 |
| Workspace Creation        | Create and name workspaces                                |
| Basic Layout Engine       | Split, tabbed and grid arrangements                       |
| Component Management      | Open, close and rearrange compatible components           |
| Component Resizing        | Resize within supported limits                            |
| Docking                   | Basic docking and undocking                               |
| Floating Components       | Support floating panels where validated                   |
| Workspace Profiles        | Save and restore layouts                                  |
| Component Discovery       | Browse and add installed components                       |
| Basic Session Restoration | Restore supported workspace arrangements                  |
| Personalisation           | Theme, scaling and basic layout preferences               |
| Context Integration       | Receive and coordinate approved component context         |
| Permission Integration    | Enforce existing platform authority                       |
| Failure Recovery          | Preserve the workspace when an individual component fails |

## **23.2 Later enhancements**

Post-V1

- Advanced freeform window management.
- Sophisticated multi-monitor profiles.
- Advanced cross-computer workspace synchronisation.
- AI-generated complex workspace layouts.
- Organisation-wide workspace analytics.
- Advanced workspace version comparison.
- Dynamic resource-aware component suspension.
- Extensive native-window integration.
- Advanced component collaboration.
- Cross-platform workspace portability enhancements.

## **23.3 Important V1 engineering boundary**

The initial desktop application must establish the correct workspace architecture even if some advanced presentation features are initially limited.

In particular, Doku should avoid building its divisions as fixed screens that cannot later participate in the Workspace Manager.

Every eligible component should be designed with its workspace integration contract in mind.

# **24. Acceptance Criteria**

Workspace Manager V1 is ready for release when the following conditions are met.

## **24.1 Workspace management**

- Users can create workspaces.
- Users can switch between workspaces.
- Users can rename workspaces.
- Users can save workspace profiles.
- Users can restore saved profiles.
- Users can duplicate and delete authorised profiles.

## **24.2 Layout management**

- Supported components can be arranged in split layouts.
- Supported components can be arranged in tabbed layouts.
- Supported components can be arranged in grid layouts.
- Components can be resized within their declared limits.
- Docking and undocking behave predictably.
- Unsupported component arrangements are rejected gracefully.

## **24.3 Component management**

- Users can discover installed components.
- Users can add compatible components.
- Users can remove components from a workspace without deleting their business data.
- Components expose their supported layout capabilities.
- Component failure does not automatically crash the entire workspace.

## **24.4 Session restoration**

- The application can restore a supported previous workspace.
- Missing components are identified.
- Permission changes are respected.
- Incompatible profiles are adapted or rejected safely.
- Display changes do not leave important windows inaccessible.
- Unsaved business work is handled by the relevant component.

## **24.5 Context and security**

- Workspace context is exchanged through approved contracts.
- Components independently validate permissions.
- Shared profiles do not grant access.
- Detached components retain authentication and authority controls.
- Sensitive data is not stored unnecessarily in workspace profiles.

## **24.6 User experience**

- The interface follows the Doku Global Design System.
- Keyboard alternatives exist for essential layout actions.
- Workspace switching is responsive.
- Users can understand where their components are located.
- The workspace can recover from common component and display failures.

# **25. Proposed Workspace Manager UI Decision Register**

The following proposals should be reviewed as part of the formal Doku decision process.

| ID        | Proposed decision                                                                  | Rationale                                               |
| --------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------- |
| WM-UI-001 | Workspace Manager is a foundational Doku platform capability.                      | Every division uses it.                                 |
| WM-UI-002 | Workspace, Workspace Profile, Component and Window are distinct concepts.          | Establishes consistent terminology and data boundaries. |
| WM-UI-003 | Doku supports split, grid, tabbed, freeform, nested and docked layouts.            | Provides flexible workspace composition.                |
| WM-UI-004 | Components declare their supported layout and window behaviours.                   | Prevents unsupported arrangements.                      |
| WM-UI-005 | Compatible components can be detached into independent windows.                    | Enables flexible desktop work.                          |
| WM-UI-006 | Workspace Manager supports multiple monitors.                                      | Supports advanced desktop workflows.                    |
| WM-UI-007 | Workspace Profiles support personal, departmental and organisation ownership.      | Enables controlled sharing.                             |
| WM-UI-008 | Workspace Profiles store layout references, not business data or permissions.      | Preserves security boundaries.                          |
| WM-UI-009 | Session restoration validates current component availability and permissions.      | Prevents unsafe restoration.                            |
| WM-UI-010 | Workspace Manager integrates with the Component SDK and Runtime.                   | Avoids duplicate component lifecycle infrastructure.    |
| WM-UI-011 | Workspace Context System governs approved context sharing.                         | Enables coordinated components.                         |
| WM-UI-012 | Doku Intelligence can arrange workspaces through authorised commands.              | Makes workspace management accessible.                  |
| WM-UI-013 | Workspace Manager must preserve essential windows when displays disconnect.        | Improves resilience.                                    |
| WM-UI-014 | Individual component failures must not automatically destroy the entire workspace. | Improves reliability.                                   |
| WM-UI-015 | Workspace layouts must adapt to different display sizes and configurations.        | Supports portability.                                   |
| WM-UI-016 | Workspace profiles can be synchronised across approved installations.              | Improves continuity.                                    |
| WM-UI-017 | Organisation-wide profiles require appropriate administrative authority.           | Protects shared configurations.                         |
| WM-UI-018 | Workspace Manager must support accessibility alternatives to drag-and-drop.        | Ensures inclusive use.                                  |
| WM-UI-019 | V1 establishes the workspace architecture before advanced desktop-window features. | Controls engineering complexity.                        |
| WM-UI-020 | Workspace Manager must use platform adapters for native desktop window behaviour.  | Supports cross-platform engineering.                    |

# **26. Final Product Definition**

Workspace Manager is the foundation that turns Doku from a collection of business modules into a unified, configurable desktop operating environment.

It allows users to combine business functions, creative tools, documents, operational information and AI assistance in one coordinated workspace.

A user should be able to:

- Open the tools needed for a task.
- Arrange them according to personal preference.
- Move them across monitors.
- Save the arrangement.
- Return to it later.
- Share approved layouts with colleagues.
- Ask Doku to rearrange the environment.
- Continue working without losing the underlying business context.

The key distinction is that Workspace Manager controls the presentation and coordination of Doku components, while each component remains responsible for its own functionality, business data and permissions.

**End of Doku V1 Workspace Manager UI Specification.**

## **Next document: Onboarding & Business Profile Configuration UI Specification**

This document will define how a new business enters Doku and establishes its working environment.

It will cover:

1. Welcome and first-launch experience.
2. Business discovery and profile selection.
3. Industry and business-type configuration.
4. Business identity and legal information.
5. Organisation structure and branch setup.
6. Business modules and capability activation.
7. Initial product and service configuration.
8. Workforce, roles and permissions.
9. Financial and regional configuration.
10. Hardware, printers and scanners setup.
11. Data import and migration.
12. Local, cloud and hybrid deployment choices.
13. Doku Intelligence configuration.
14. Initial workspace creation.
15. Business activation and readiness checks.

This is the next major UI specification because it connects Doku's universal architecture to the actual business using it.