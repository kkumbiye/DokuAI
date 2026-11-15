# Doku Workspace Architecture

## 1. Purpose

The Doku Workspace Architecture defines how users organise, display and interact with multiple Doku components.

## 2. Core Concepts

### Workspace

The active working environment in which components are displayed.

### Workspace Profile

A saved configuration of workspace layout, components and presentation preferences.

### Component

An individual functional interface hosted within a workspace.

These three concepts are distinct.

## 3. Component Display States

Doku supports:

- Docked.
- Floating.
- Detached.
- Minimized.

Components may be moved and resized where supported.

## 4. Workspace Layouts

Supported layout types:

- Single.
- Split.
- Grid.
- Tabbed.
- Freeform.

Nested layouts may be supported where practical.

Components declare which layouts they support.

## 5. Workspace Context System

Components may exchange approved contextual references through the Workspace Context System.

For example:

A customer selected in the Customer Centre may become the active customer context in an order-management component.

Context sharing does not bypass data permissions.

## 6. Workspace Saving

Layouts may be saved:

- Manually.
- Automatically.
- When a configured event occurs.

## 7. Workspace Ownership

Workspace profiles may have three ownership levels:

### Personal
Available to an individual user.

### Departmental
Shared with authorised members of a department.

### Organisation-Wide
Available to authorised users across an organisation.

Sharing a workspace does not grant additional permissions.

## 8. Workspace Restoration

When restoring a workspace, Doku checks:

- Component availability.
- Component version compatibility.
- User permissions.
- Monitor configuration.
- Display compatibility.

Unavailable components must not prevent the entire workspace from opening.

## 9. AI-Assisted Workspace Management

Doku Assistant may help users:

- Create workspace layouts.
- Rearrange components.
- Open relevant tools.
- Restore previous arrangements.
- Prepare specialised working environments.

Users can preview and approve significant layout changes.

## 10. Multi-Monitor Support

The Workspace Manager should detect available monitors and support moving components between them.

Monitor arrangements, resolutions and scaling must be considered when restoring saved layouts.