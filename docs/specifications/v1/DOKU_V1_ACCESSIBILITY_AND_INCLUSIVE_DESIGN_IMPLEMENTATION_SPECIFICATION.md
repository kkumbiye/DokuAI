# DOKU V1 ACCESSIBILITY AND INCLUSIVE DESIGN IMPLEMENTATION SPECIFICATION

Version: 1.0
Product: Doku
Company: DokuAI
Status: Proposed V1 Engineering Baseline

---

> **Web-first amendment (22 December 2026):** Doku V1 is now web-first: the primary client is a local browser client served by the local Django backend (Django templates + HTMX + Tailwind CSS), per `docs/decisions/ADR-052-web-first-local-browser-client.md`. Read references to KivyMD as the V1 primary interface as the later desktop and mobile port target unless this document has been updated.

# 1. PURPOSE

This document defines how Doku will support accessibility and inclusive design throughout its application environment.

Doku is intended to serve businesses of different sizes, industries, locations and levels of technological experience.

Its users will not all interact with computers in the same way.

Some users may:
- Have limited vision.
- Have colour-vision differences.
- Be blind or use screen readers.
- Have hearing impairments.
- Have limited hand mobility.
- Experience difficulty using a mouse or keyboard.
- Have cognitive or learning disabilities.
- Have limited digital experience.
- Use older or lower-powered computers.
- Work in environments with poor lighting, noise or limited connectivity.
- Prefer different languages and interaction methods.

Accessibility must therefore be part of Doku's architecture rather than an optional visual enhancement.

The objective is to make Doku usable, understandable and adaptable for as many people as reasonably possible.

---

# 2. ACCESSIBILITY PRINCIPLES

## 2.1 Accessibility by Design

Accessibility must be considered during product planning, interface design, development and testing.

It must not be postponed until the application is complete.

## 2.2 Inclusive by Default

The standard Doku interface should provide accessible defaults without requiring users to discover hidden settings.

## 2.3 User Choice

Users should be able to adjust supported presentation and interaction settings.

Examples:
- Text size.
- Interface scaling.
- Contrast.
- Colour theme.
- Keyboard navigation.
- Reduced animation.
- Voice interaction.
- Notification presentation.

## 2.4 Consistency

Controls should behave consistently throughout the application.

A button, menu, form or dialog should not behave differently without a clear reason.

## 2.5 Progressive Complexity

Doku must support people with different levels of digital experience.

The application should explain complex operations without forcing inexperienced users to understand technical concepts.

## 2.6 No Accessibility-Based Permission Changes

Accessibility settings must never weaken security or business authority.

For example, voice control must not allow a user to bypass approval requirements.

## 2.7 Performance and Accessibility

Accessibility features should not make Doku unnecessarily slow.

The application must remain usable on modest business computers.

---

# 3. ACCESSIBILITY STANDARDS AND FRAMEWORK

DokuAI should use recognised accessibility guidance as the foundation for implementation.

Relevant standards and guidance include:

- Web Content Accessibility Guidelines (WCAG).
- WCAG 2.2 AA as a design and testing target where applicable.
- WAI-ARIA guidance for future web interfaces.
- Platform accessibility guidance for Windows, Linux and macOS.
- Accessible document creation practices.
- Inclusive interaction and usability principles.

WCAG is primarily a web content standard. It should inform Doku's design, but desktop accessibility must also be tested against the accessibility capabilities of the operating system and UI framework.

DokuAI should not claim full WCAG or platform accessibility conformance without an appropriate assessment.

---

# 4. ACCESSIBILITY ARCHITECTURE

## 4.1 Central Accessibility Framework

Doku should provide a shared accessibility framework used across its application divisions.

The framework should manage:

1. Accessibility Preferences.
2. Theme and Contrast Manager.
3. Typography and Scaling Manager.
4. Keyboard Navigation Manager.
5. Screen Reader Integration.
6. Focus Management.
7. Motion and Animation Preferences.
8. Audio and Voice Accessibility.
9. Accessible Notification Manager.
10. Accessibility Testing Support.

## 4.2 Architecture Relationship

The Accessibility Framework must integrate with:

- Doku Desktop Application.
- Doku UI Component Library.
- Workspace Manager.
- Creative Studio.
- Business Environment.
- Doku Assistant.
- Component Runtime.
- Internationalisation Framework.
- Notification Centre.
- Reporting and Document Generation.

## 4.3 Shared Accessibility Components

Every standard Doku UI component should support relevant accessibility properties.

Examples:
- Accessible names.
- Descriptions.
- Keyboard focus.
- Focus indication.
- High-contrast rendering.
- Text scaling.
- Screen reader announcements.
- Error identification.
- Appropriate control roles.

Accessibility must be implemented in the shared component library wherever possible rather than independently in every screen.

---

# 5. VISUAL ACCESSIBILITY

## 5.1 Text Size

Users should be able to adjust interface text size.

Suggested settings:
- Small.
- Standard.
- Large.
- Extra Large.
- Custom scaling where supported.

Text must remain readable without being clipped.

## 5.2 Interface Scaling

Doku should support scaling of:
- Text.
- Buttons.
- Icons.
- Navigation.
- Forms.
- Dialogues.
- Workspace components.

Scaling should preserve usability and layout integrity.

## 5.3 Contrast

Text and controls must have sufficient contrast against their backgrounds.

The design system should use WCAG contrast guidance as a baseline.

Suggested targets:
- Normal text: at least 4.5:1.
- Large text: at least 3:1.
- Important interface boundaries and graphical controls: at least 3:1 where applicable.

Contrast must be tested using actual rendered themes.

## 5.4 Colour Independence

Colour must never be the only way to communicate important information.

For example:

A low-stock warning should not rely only on red.

It should also include:
- A warning icon.
- A descriptive label.
- An explanation where appropriate.

## 5.5 Colour Themes

Doku should support:
- Light theme.
- Dark theme.
- System theme.
- High-contrast theme.

Theme selection must not change business information or permissions.

## 5.6 Colour Vision Differences

The design system should avoid relying on colour combinations that make important information difficult to distinguish.

Status indicators should use labels, icons and patterns where appropriate.

## 5.7 Focus Visibility

Keyboard focus must be visually identifiable.

Users should always be able to determine which control is currently active.

## 5.8 Text and Layout Reflow

Layouts should adapt to larger text and translated content.

Important information must not disappear when text size increases.

---

# 6. KEYBOARD ACCESSIBILITY

## 6.1 Full Keyboard Operation

Core Doku workflows should be usable without a mouse.

Users should be able to:
- Navigate menus.
- Open workspaces.
- Select controls.
- Complete forms.
- Search records.
- Use tables.
- Open dialogs.
- Confirm or cancel actions.
- Navigate between major application areas.

## 6.2 Keyboard Focus Order

Focus should follow a logical sequence.

The focus order should reflect the visual and operational structure of the screen.

## 6.3 Keyboard Shortcuts

Doku may provide shortcuts for common operations.

Examples:
- Open search.
- Save a document.
- Open a new sale.
- Navigate between workspaces.
- Close a dialog.
- Move between fields.

Shortcuts must be documented and configurable where practical.

## 6.4 Shortcut Safety

Destructive actions must not depend on an easy-to-trigger shortcut without appropriate safeguards.

## 6.5 Shortcut Conflicts

Doku must detect or avoid conflicts between:
- Operating system shortcuts.
- Application shortcuts.
- Component shortcuts.
- User-configured shortcuts.

## 6.6 Keyboard Traps

Users must not become trapped inside a component or dialog.

Modal interfaces must provide a clear and reliable way to close, cancel or complete the interaction.

---

# 7. SCREEN READER AND ASSISTIVE TECHNOLOGY SUPPORT

## 7.1 Accessible Control Information

Interactive controls should expose:
- Name.
- Role.
- State.
- Description.
- Current value where appropriate.

## 7.2 Screen Reader Compatibility

Doku should integrate with the accessibility interfaces provided by supported operating systems.

The exact implementation must be validated against the chosen Kivy/KivyMD version and platform accessibility APIs.

The development team must not assume that a visually accessible interface is automatically screen-reader accessible.

## 7.3 Dynamic Announcements

Screen readers should receive useful announcements for important changes.

Examples:
- Sale completed.
- Stock adjustment saved.
- Payment failed.
- New notification received.
- Form validation error.
- Background task completed.

Announcements should be useful without becoming excessively repetitive.

## 7.4 Data Tables

Tables should expose:
- Column headings.
- Row relationships.
- Selected row.
- Sorting state.
- Relevant values.

Users must be able to understand table contents without relying only on visual positioning.

## 7.5 Charts and Graphs

Charts must have accessible summaries or equivalent data tables.

For example, a sales chart should provide:
- Reporting period.
- Main values.
- Trends.
- Relevant comparisons.

A chart must not be the only way to access important business information.

## 7.6 Accessibility Limitations

If a particular UI framework or component cannot provide sufficient screen-reader support, DokuAI must document the limitation and evaluate an alternative implementation.

Accessibility support must be verified through practical testing.

---

# 8. MOTOR AND INTERACTION ACCESSIBILITY

## 8.1 Large Interaction Targets

Buttons and controls should have practical minimum sizes.

The design system should use WCAG 2.2 target-size guidance where applicable and provide larger controls when appropriate.

## 8.2 Avoid Precision-Dependent Interaction

Important operations should not require users to:
- Click very small icons.
- Drag objects with extreme precision.
- Perform complicated gestures.
- Hold multiple keys simultaneously.

## 8.3 Alternative Interaction Methods

Where practical, users should be able to perform actions using:
- Mouse.
- Keyboard.
- Touch.
- Voice commands.
- Accessible menus.

## 8.4 Drag-and-Drop Alternatives

Workspace components may support drag-and-drop.

However, the same operations should have alternative controls.

For example:
- Move left.
- Move right.
- Move to workspace.
- Detach.
- Attach.
- Resize.

## 8.5 Confirmation and Error Prevention

Important actions should provide clear feedback.

Examples:
- Delete a record.
- Reverse a sale.
- Adjust stock.
- Submit a payment.
- Close a financial period.

The system should explain the consequences before requiring confirmation.

---

# 9. COGNITIVE ACCESSIBILITY AND EASE OF USE

## 9.1 Simple Language

Doku should use clear and practical language.

Technical terms should be explained when they are necessary.

For example:

Instead of:
"Reconcile outstanding receivables."

Doku may explain:
"Compare the money customers owe with the payments recorded in Doku."

## 9.2 Progressive Disclosure

Complex information should be presented gradually.

Users should see essential information first, with advanced settings available when needed.

## 9.3 Consistent Navigation

Navigation labels and screen structures should remain consistent.

A user should not need to relearn the interface every time they open a different business function.

## 9.4 Clear Instructions

Forms should explain:
- What information is required.
- Why it is needed.
- What format is expected.
- What happens after submission.

## 9.5 Error Prevention

Doku should help prevent mistakes before they happen.

Examples:
- Warn when required fields are missing.
- Identify invalid values.
- Explain incorrect formats.
- Show the effect of financial changes.
- Prevent accidental duplicate submissions.

## 9.6 Error Recovery

Errors should explain:
- What happened.
- What information was affected.
- Whether the operation succeeded.
- What the user can do next.

Where possible, Doku should preserve entered information after a validation error.

## 9.7 Learning Support

Doku Assistant and the Help System should explain unfamiliar workflows step by step.

Users should be able to request explanations without leaving the current workspace.

## 9.8 Cognitive Load

The application should avoid:
- Excessive simultaneous notifications.
- Unnecessary animations.
- Dense screens without hierarchy.
- Ambiguous icons.
- Unexplained abbreviations.
- Unnecessary confirmation dialogs.

---

# 10. AUDIO, SPEECH AND HEARING ACCESSIBILITY

## 10.1 Voice Interaction

Doku may support voice input and output.

Voice interaction must remain optional.

Every important voice operation should have an alternative visual or keyboard interaction where practical.

## 10.2 Speech Recognition

Speech recognition should:
- Identify uncertainty.
- Request clarification when necessary.
- Show interpreted commands.
- Require approval for consequential actions.

## 10.3 Speech Output

Users should be able to:
- Enable or disable spoken responses.
- Adjust speech volume.
- Adjust speech speed where supported.
- Select an available voice.
- Choose supported languages.

## 10.4 Hearing Accessibility

Important audio alerts should have visual alternatives.

For example:
- Payment alert.
- Task notification.
- Security warning.
- Device error.

## 10.5 Video and Meeting Accessibility

Future Doku video communication should consider:
- Live captions.
- Recorded captions where permitted.
- Transcripts where authorised.
- Keyboard controls.
- Accessible meeting controls.
- Visual notification alternatives.

## 10.6 Audio Control

Sound must not be the only method used to communicate a critical event.

---

# 11. ACCESSIBLE NOTIFICATIONS

## 11.1 Notification Design

Notifications must be:
- Clear.
- Understandable.
- Appropriately prioritised.
- Non-intrusive where possible.
- Accessible to assistive technologies.

## 11.2 Notification Categories

Examples:
- Information.
- Task reminder.
- Business warning.
- Approval request.
- Security alert.
- System error.

## 11.3 Notification Preferences

Users should be able to configure supported notification channels and presentation preferences.

However, mandatory security and business alerts must not be silently suppressed where policy requires delivery.

## 11.4 Notification Timing

Doku should avoid excessive interruptions.

Where appropriate, users should be able to review non-urgent notifications later.

---

# 12. ACCESSIBLE FORMS AND DATA ENTRY

## 12.1 Form Labels

Every input should have a clear label.

Placeholder text must not be the only label.

## 12.2 Required Fields

Required fields must be identified clearly.

## 12.3 Validation

Validation errors should:
- Identify the affected field.
- Explain the problem.
- Suggest a correction.
- Preserve other valid input.

## 12.4 Input Formats

Forms should explain expected formats.

Examples:
- Date.
- Telephone number.
- Currency.
- Quantity.
- Address.
- Product code.

## 12.5 Avoid Unnecessary Time Limits

Users should not be forced to complete ordinary forms under unnecessary time pressure.

Where security timeouts are necessary, Doku should provide appropriate warnings and safe session handling.

## 12.6 Accessible POS

The POS interface should support:
- Large controls.
- Clear product search.
- Keyboard operation.
- Readable payment totals.
- Distinct payment statuses.
- Accessible error messages.

The interface must remain practical for busy retail environments.

---

# 13. ACCESSIBILITY IN DOKU CREATIVE STUDIO

## 13.1 Document Editing

The document editor should support:
- Keyboard navigation.
- Accessible text formatting.
- Readable editing controls.
- Clear selection states.
- Accessible export options.

## 13.2 Graphic Design

Visual design tools may require pointer interaction.

However, common operations should have keyboard or menu alternatives where practical.

## 13.3 AI-Assisted Creation

Doku AI should be able to explain creative operations in plain language.

For example:
"Move the title to the top of the page."

The user should receive clear confirmation of the intended change.

## 13.4 Document Accessibility

Exported documents should preserve accessibility features where supported.

For example:
- Structured headings.
- Readable text.
- Document language.
- Alternative text for meaningful images.
- Logical reading order.

## 13.5 Accessible Templates

Doku should provide accessible document templates.

Users should not have to rebuild basic accessibility structures for every new document.

---

# 14. ACCESSIBILITY IN BUSINESS REPORTING AND INTELLIGENCE

## 14.1 Accessible Reports

Reports should use:
- Clear headings.
- Descriptive labels.
- Readable tables.
- Understandable summaries.
- Appropriate contrast.

## 14.2 Alternative Data Views

Important information presented visually should also be available in another format.

Examples:
- Chart plus data table.
- Dashboard indicator plus written explanation.
- Status colour plus descriptive text.

## 14.3 AI Explanations

Doku Assistant should explain business information at different levels of detail.

Examples:
- Simple explanation.
- Standard explanation.
- Detailed explanation.

## 14.4 No Misleading Simplification

Simplifying a report must not remove important financial qualifications or change the meaning of the data.

---

# 15. ACCESSIBLE WORKSPACE MANAGEMENT

## 15.1 Workspace Scaling

Workspace components should adapt to text and interface scaling.

## 15.2 Component Navigation

Users must be able to navigate between docked, floating and detached components without relying exclusively on drag-and-drop.

## 15.3 Focus Management

When a component opens, closes or moves, keyboard focus should remain predictable.

## 15.4 Saved Accessibility Preferences

Accessibility preferences should be saved according to user settings and restored appropriately.

## 15.5 Multiple Monitors

Users should be able to use Doku across multiple monitors without losing important controls or keyboard access.

Advanced detachable-window behaviour should be tested separately from basic accessibility.

---

# 16. MOTION AND ANIMATION

## 16.1 Motion Preferences

Doku should support reduced-motion preferences.

## 16.2 Animation Purpose

Animations should communicate meaningful changes rather than exist only for decoration.

## 16.3 Avoid Excessive Motion

Doku should avoid:
- Unnecessary flashing.
- Rapid visual transitions.
- Continuous decorative movement.
- Uncontrolled animation loops.

## 16.4 User Control

Users should be able to reduce or disable non-essential animation.

## 16.5 Performance

Animation should not interfere with essential business workflows or reduce application responsiveness.

---

# 17. LOW-BANDWIDTH AND LIMITED-HARDWARE ACCESSIBILITY

Accessibility also includes practical access for users with limited devices and connectivity.

Doku should support:

- Local-first operation.
- Offline business workflows.
- Efficient resource usage.
- Clear loading states.
- Reduced unnecessary network traffic.
- Practical keyboard interaction.
- Readable interfaces on different display sizes.

AI features must not be required to complete essential business tasks.

A user should still be able to operate the POS, record stock and manage basic business information when AI services are unavailable.

---

# 18. ACCESSIBILITY PREFERENCES MANAGEMENT

## 18.1 Accessibility Settings Centre

Doku should provide a central Accessibility Settings area.

Possible settings:

### Visual
- Text size.
- Interface scaling.
- High contrast.
- Theme.
- Colour assistance.

### Interaction
- Keyboard navigation.
- Shortcut configuration.
- Larger controls.
- Reduced precision interactions.

### Audio
- Speech output.
- Speech speed.
- Voice selection.
- Visual alternatives to audio alerts.

### Cognitive
- Simplified interface presentation.
- Reduced notification interruptions.
- Additional guidance.
- Step-by-step explanations.

### Motion
- Reduced animation.
- Reduced transitions.

## 18.2 Preference Scope

Accessibility preferences should normally belong to individual users.

Device-specific preferences may also be supported where necessary.

Business-wide accessibility defaults may be offered, but should not remove an individual's ability to use available accessibility settings.

## 18.3 Preference Synchronisation

Where user preferences are synchronised between devices, the system should preserve the user's selected settings without overriding local hardware requirements.

---

# 19. THIRD-PARTY COMPONENT ACCESSIBILITY

## 19.1 Component Requirements

Doku components should declare accessibility support in their manifests.

Possible declarations:
- Keyboard support.
- Screen reader support.
- High-contrast support.
- Text scaling support.
- Reduced-motion support.
- Alternative interaction support.

## 19.2 Component Review

The Component Builder and Developer Studio should include accessibility guidance and validation.

## 19.3 Component Certification

DokuAI may establish accessibility review levels for third-party components.

A component that does not meet a particular accessibility level must not falsely claim that it does.

## 19.4 Component Isolation

Accessibility requirements must not weaken the component sandbox or permission model.

---

# 20. TESTING AND QUALITY ASSURANCE

## 20.1 Accessibility Testing Strategy

Accessibility testing must combine:

1. Automated testing.
2. Manual testing.
3. Assistive technology testing.
4. Keyboard-only testing.
5. Visual inspection.
6. User testing.

Automated tools cannot identify every accessibility problem.

## 20.2 Visual Testing

Test:
- Contrast.
- Text scaling.
- Focus indicators.
- Colour independence.
- Layout clipping.
- Readability.

## 20.3 Keyboard Testing

Verify:
- Logical focus order.
- Full keyboard operation.
- Shortcut behaviour.
- Dialog navigation.
- Absence of keyboard traps.

## 20.4 Screen Reader Testing

Test supported platform accessibility tools against:
- Navigation.
- Forms.
- Tables.
- Notifications.
- Dialogs.
- Dynamic updates.

## 20.5 Cognitive Usability Testing

Test whether users can:
- Understand instructions.
- Complete common workflows.
- Recover from errors.
- Identify the next action.
- Understand important business outcomes.

## 20.6 Real User Testing

Where possible, include people with different accessibility needs in usability testing.

Testing should be respectful and voluntary.

## 20.7 Release Gate

Critical accessibility failures in essential workflows should block release.

---

# 21. V1 IMPLEMENTATION SCOPE

## 21.1 Mandatory V1 Requirements

- Readable default typography.
- Configurable text size where supported.
- Clear visual contrast.
- Consistent interface components.
- Keyboard navigation for essential workflows.
- Visible focus indicators.
- Clear form labels.
- Understandable validation errors.
- Colour-independent status communication.
- Accessible notifications.
- Reduced-motion support where practical.
- Large and clearly labelled POS controls.
- Accessible report alternatives for important charts.
- Plain-language help.
- Accessible confirmation and error messages.

## 21.2 Recommended V1 Requirements

- High-contrast theme.
- Configurable keyboard shortcuts.
- Screen reader support for key application areas, subject to framework feasibility.
- Accessibility preferences centre.
- Larger interaction targets.
- Simplified help presentation.
- Accessibility checks in the shared UI component library.

## 21.3 Deferred Capabilities

- Full advanced voice control.
- Complete screen-reader coverage across every custom visual component.
- Advanced switch-device support.
- Full right-to-left layout support.
- Comprehensive live captioning.
- Advanced accessible video meeting features.
- Full accessibility certification.

Deferred capabilities must remain part of the architecture roadmap.

---

# 22. IMPLEMENTATION ROADMAP

## Phase 1 — Accessible Design Foundation

- Define accessibility design tokens.
- Establish typography and contrast rules.
- Define focus states.
- Define accessible component requirements.
- Establish keyboard interaction conventions.

## Phase 2 — Shared Component Accessibility

- Update buttons.
- Update forms.
- Update menus.
- Update dialogs.
- Update tables.
- Update notifications.
- Update navigation components.

## Phase 3 — Essential Workflow Accessibility

Prioritise:
- Login.
- Onboarding.
- POS.
- Inventory.
- Customer management.
- Printing jobs.
- Finance.
- Reports.
- Administration.

## Phase 4 — Assistive Technology Integration

- Evaluate operating-system accessibility APIs.
- Test screen reader compatibility.
- Implement accessible announcements.
- Improve focus management.
- Address framework limitations.

## Phase 5 — Advanced Accessibility

- Advanced voice interaction.
- Enhanced document accessibility.
- Advanced workspace accessibility.
- Accessible video communication.
- Third-party component accessibility validation.

---

# 23. GOVERNANCE AND DOCUMENTATION

DokuAI should maintain:

1. Accessibility Design Standard.
2. Accessible Component Register.
3. Accessibility Testing Register.
4. Known Accessibility Limitations Register.
5. Assistive Technology Compatibility Register.
6. Accessibility Defect Register.
7. Accessibility User Feedback Register.
8. Third-Party Component Accessibility Register.

Accessibility defects should be tracked alongside security, performance and functional defects.

---

# 24. FINAL ARCHITECTURAL DECISIONS

| ID | Decision |
|---|---|
| ACC-001 | Accessibility is a core Doku design requirement. |
| ACC-002 | Accessibility must be considered throughout development. |
| ACC-003 | A shared Accessibility Framework will support Doku divisions. |
| ACC-004 | Accessibility preferences will be user-configurable. |
| ACC-005 | Core workflows must support keyboard interaction. |
| ACC-006 | Important information must not rely on colour alone. |
| ACC-007 | Interface text and controls must support practical scaling. |
| ACC-008 | Focus must remain visible and predictable. |
| ACC-009 | Screen reader support will be implemented and tested against supported platforms. |
| ACC-010 | Critical notifications must have accessible alternatives to audio. |
| ACC-011 | Reduced-motion preferences will be supported. |
| ACC-012 | Forms and errors must use clear labels and explanations. |
| ACC-013 | Important charts must have alternative data representations. |
| ACC-014 | Creative Studio must consider accessible editing and document output. |
| ACC-015 | Third-party components must declare relevant accessibility capabilities. |
| ACC-016 | Accessibility must not weaken permissions or security. |
| ACC-017 | Automated testing must be supplemented by manual and user testing. |
| ACC-018 | Critical accessibility failures in essential workflows are release blockers. |

---

# 25. DEFINITION OF DONE

The V1 accessibility implementation is complete when:

- Accessibility requirements are documented in the design system.
- Shared UI components follow accessibility conventions.
- Essential workflows support keyboard interaction.
- Focus states are visible.
- Text is readable and appropriately scalable.
- Important status information is not communicated by colour alone.
- Forms have clear labels and validation.
- Error messages explain recovery steps.
- Notifications provide accessible alternatives.
- Reduced-motion behaviour is implemented where practical.
- Essential reports provide understandable alternatives to visual-only data.
- Accessibility testing has been completed.
- Known framework limitations are documented.
- Critical accessibility defects have been resolved.

---

# 26. CONCLUSION

Doku is intended to serve a broad range of businesses and people.

Its usefulness should not depend on a user's ability to see small text, distinguish particular colours, operate a mouse precisely, understand technical terminology or interact through only one method.

Accessibility must therefore be built into Doku's shared components, application shell, workflows and technical architecture.

The objective is not to create a separate simplified Doku for some users.

The objective is to make the same universal Doku environment adaptable and usable by different people.

The guiding principle is:

Doku should adapt to the person using it, rather than forcing every person to adapt to Doku.