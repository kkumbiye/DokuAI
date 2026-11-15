# Doku Global Interface Framework (DGIF)

## 1. Purpose

The Doku Global Interface Framework establishes the common interaction and presentation contract for Doku interfaces and components.

It ensures that different Doku modules behave as parts of one coherent environment.

## 2. Governed Areas

DGIF governs:

- Global application layout.
- Navigation.
- Command Bar.
- Notifications.
- Activity presentation.
- Doku Assistant integration.
- Component presentation.
- Workspace compatibility.
- Themes.
- Accessibility.
- Localisation.
- Security and permission presentation.
- Error and recovery states.

## 3. Global Layout

The standard application shell contains:

### Navigation Panel
Provides access to workspaces, business functions and installed components.

### Command Bar
Allows users to search, navigate, issue commands and access contextual actions.

### Main Workspace
Displays the active component or collection of components.

### Notification and Activity Centre
Displays alerts, approvals, system events and relevant activity.

### Doku Assistant
Provides contextual assistance and conversational interaction.

## 4. Themes and Presentation

Doku supports:

- Light theme.
- Dark theme.
- System theme.
- Display scaling.
- Font preferences.
- Accent customisation.

## 5. Component Interface Requirements

Components must:

- Declare supported display states.
- Provide consistent titles and actions.
- Respect workspace layouts.
- Display permission-related states clearly.
- Use standard notification patterns.
- Follow accessibility requirements.
- Handle errors consistently.

## 6. Security Presentation

The interface must distinguish between:

- Viewing permission.
- Initiating permission.
- Approval authority.
- Execution permission.

A disabled action must provide an understandable explanation where appropriate.

## 7. State Presentation

DGIF defines consistent presentation for:

- Loading.
- Empty.
- Error.
- Offline.
- Synchronising.
- Conflict.
- Degraded service.
- Recovery.

## 8. Framework Governance

New Doku components must comply with DGIF.

Changes to DGIF must consider backward compatibility and the effect on existing components.