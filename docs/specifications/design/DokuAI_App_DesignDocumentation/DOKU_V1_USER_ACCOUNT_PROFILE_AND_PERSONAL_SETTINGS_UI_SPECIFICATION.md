Excellent. I've checked your current document inventory. The Global Navigation specification and Notification, Activity Centre & Task Inbox specification are now accounted for, so we can move to another cross-cutting part of the Doku desktop environment without duplicating the completed work.

The next document is **User Account, Profile & Personal Settings**. It defines how individual users manage their Doku identity, personal preferences, interface appearance, accessibility, language, sessions and account-related settings. It will integrate with the existing Identity, Authority, Security and Configuration architecture rather than redesigning those systems.

# **Filename:&#x20;**`DOKU_V1_USER_ACCOUNT_PROFILE_AND_PERSONAL_SETTINGS_UI_SPECIFICATION.md`

````
# Doku V1 — User Account, Profile & Personal Settings UI Specification

**Product:** Doku  
**Developer:** DokuAI  
**Version:** 1.0  
**Document Type:** Desktop UI Specification  
**Status:** V1 Design Specification

---

# 1. Purpose and Product Definition

## 1.1 Purpose

Doku is a configurable business operating environment used by different people, organisations and business types.

Each authenticated user interacts with Doku according to their assigned identity, responsibilities, permissions, preferences and organisational context.

Although Doku provides a shared application environment, users should not be forced to use identical personal interface arrangements.

A business owner may prefer a comprehensive dashboard and expanded navigation. A cashier may prefer a simplified interface optimised for rapid transactions. A printing operator may prefer a workspace focused on document production.

Doku must accommodate these differences without creating separate applications or compromising security.

The User Account, Profile & Personal Settings environment provides the interface through which individuals manage their personal Doku experience.

## 1.2 Product definition

This specification defines the user-facing management environment for:

1. Personal account information.
2. User profile.
3. Personal interface preferences.
4. Appearance and themes.
5. Language and regional presentation preferences.
6. Accessibility preferences.
7. Workspace and navigation preferences.
8. Personal productivity settings.
9. Voice and Doku Assistant presentation preferences.
10. Account security and session visibility.
11. Connected device visibility.
12. Personal data and privacy controls.
13. Account assistance and recovery entry points.

The system must distinguish between personal preferences and organisation-controlled settings.

## 1.3 Core design principle

**Every user should be able to personalise their Doku experience without changing their identity, permissions, responsibilities or organisational policies.**

Personalisation must never become an alternative permission system.

---

# 2. Architectural Position

## 2.1 Relationship with the Doku Platform

The User Account and Personal Settings environment is a presentation layer that integrates with existing Doku platform services.

| Platform component | Responsibility |
|---|---|
| Identity Service | User identity and authentication |
| Organisation Service | Organisational membership and relationships |
| Authority Service | Roles, permissions and authority |
| Configuration Service | Personal and permitted organisational preferences |
| Trust Service | Security events and relevant audit records |
| Synchronisation Service | Synchronisation of supported user preferences |
| Deployment Service | Installation and deployment configuration |
| Doku Platform APIs | Supported account and preference operations |
| Workspace Manager | Personal workspace preferences |
| Global Navigation | Access to profile and settings |
| Notification Service | Notification preferences |
| Doku Intelligence | Assistant appearance and interaction preferences |

The interface must not independently manage identities, credentials, permissions or organisational membership.

## 2.2 Ownership boundaries

Doku must distinguish between three types of settings.

| Setting category | Owner | Example |
|---|---|---|
| Personal settings | Individual user | Theme, language, font size |
| Organisation settings | Authorised organisation administrator | Mandatory authentication policy |
| System settings | Authorised system administrator | Application update configuration |

A user may modify personal settings within the limits established by organisational policy.

## 2.3 Settings precedence

Where multiple configuration levels apply, Doku should use a predictable precedence model.

Proposed precedence:

1. Mandatory platform security requirements.
2. Mandatory organisation policies.
3. User-selected personal preferences.
4. Application defaults.

For example, a user may prefer a longer session duration, but an organisation's mandatory session policy takes precedence.

Doku must clearly indicate when a personal preference is overridden by organisational policy.

---

# 3. Access and Navigation

## 3.1 Entry points

Users should be able to access their account and personal settings through:

- User avatar in the application shell.
- Global Navigation.
- Command Bar.
- Account menu.
- Relevant settings links within individual Doku components.

Example:

```text
┌──────────────────────────────────────────────────────────────┐
│ DOKU          GLOBAL COMMAND BAR                 [User Avatar]│
│                                                  ▼           │
│                                             My Profile       │
│                                             Personal Settings│
│                                             Account Security │
│                                             Help & Support   │
│                                             Sign Out         │
└──────────────────────────────────────────────────────────────┘
````

## **3.2 User menu**

The user menu should display:

- Profile image or initials.
- Display name.
- User identity.
- Active organisational context.
- Current role or relevant role indicator.
- Account menu options.

The menu must not expose confidential information.

## **3.3 Settings navigation**

The main settings interface should use a structured navigation panel.

Proposed categories:

```
MY ACCOUNT

  Account Overview
  Personal Profile
  Account Information
  Account Security
  Devices & Sessions

PERSONAL SETTINGS

  Appearance
  Language & Region
  Accessibility
  Workspace Preferences
  Navigation Preferences
  Notifications
  Doku Assistant
  Voice & Interaction

PRIVACY

  Privacy Preferences
  Personal Activity
  Data & Export
  Connected Services

SUPPORT

  Help Centre
  Account Assistance
  About Doku
```

Only implemented and authorised capabilities should appear as active destinations.

# **4. Account Overview**

## **4.1 Purpose**

The Account Overview provides a summary of the authenticated user's Doku account.

It helps users understand their account identity and access the relevant management options.

## **4.2 Screen layout**

```
┌──────────────────────────────────────────────────────────────┐
│ MY ACCOUNT                                                    │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│             [Profile Image]                                  │
│                                                              │
│             User Display Name                                │
│             user@example.com                                 │
│             Active Account                                   │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│ ACCOUNT INFORMATION                                          │
│                                                              │
│ Account Status: Active                                       │
│ Organisation: Example Business                               │
│ Current Branch: Main Branch                                  │
│ Assigned Role: Branch Manager                                │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│ QUICK SETTINGS                                               │
│                                                              │
│ Appearance                         Manage                    │
│ Language & Region                  Manage                    │
│ Accessibility                      Manage                    │
│ Account Security                   Manage                    │
│ Devices & Sessions                 Manage                    │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## **4.3 Account summary information**

The overview may display:

- Display name.
- Profile image.
- Account identifier.
- Account status.
- Primary contact information.
- Organisation membership.
- Current active context.
- Account creation date where appropriate.

The account overview must distinguish between the user's personal identity and their current organisational role.

## **4.4 Account status**

Supported presentation states:

| Status            | Meaning                                           |
| ----------------- | ------------------------------------------------- |
| Active            | Account is available for normal use               |
| Pending           | Account setup or activation is incomplete         |
| Suspended         | Access has been suspended                         |
| Locked            | Authentication or security policy prevents access |
| Deactivated       | Account is no longer active                       |
| Recovery Required | Account recovery or verification is required      |

The account status is determined by the Identity Service.

Users must not be able to change a restricted account status through personal settings.

# **5. Personal Profile Management**

## **5.1 Purpose**

The Personal Profile allows users to manage their personal presentation and permitted contact information.

It must not be confused with organisational employee records.

The Administration and Workforce Centre remains responsible for workforce records and employment-related information.

## **5.2 Profile information**

The profile may contain:

- Display name.
- Preferred name.
- Profile photograph.
- Personal description, where enabled.
- Preferred language.
- Preferred communication details.
- Personal contact preferences.

Not all fields need to be available in every organisation.

## **5.3 Profile screen**

```
┌──────────────────────────────────────────────────────────────┐
│ PERSONAL PROFILE                                              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ Profile Photograph                                           │
│                                                              │
│ [Current Photograph]   [Change Photo]                        │
│                                                              │
│ Display Name                                                 │
│ [User Display Name________________________]                  │
│                                                              │
│ Preferred Name                                               │
│ [Preferred Name___________________________]                  │
│                                                              │
│ Description                                                  │
│ [_________________________________________]                  │
│                                                              │
│ [Save Changes]                                               │
└──────────────────────────────────────────────────────────────┘
```

## **5.4 Profile image handling**

The system should support:

- Uploading an image.
- Previewing the image.
- Cropping.
- Replacing an image.
- Removing an image.
- Returning to initials or a default avatar.

Supported image formats and maximum file sizes must be defined by the application.

Images should be validated before storage.

## **5.5 Profile change controls**

Profile changes should:

- Be validated.
- Display a preview where appropriate.
- Require confirmation for significant changes.
- Be saved through the relevant service.
- Display success or failure accurately.

Fields controlled by an organisation must be clearly identified as organisation-managed.

## **5.6 Organisational identity separation**

The Personal Profile must not allow users to independently change:

- Employee identifiers.
- Employment status.
- Assigned roles.
- Reporting relationships.
- Department membership.
- Branch membership.
- Approval limits.
- Security privileges.

These remain controlled by authorised organisational processes.

# **6. Account Information**

## **6.1 Purpose**

The Account Information screen provides access to account identifiers and contact information associated with authentication and account recovery.

## **6.2 Account information fields**

Depending on the authentication configuration:

- Username.
- Primary email address.
- Verified email address.
- Primary phone number.
- Verified phone number.
- Account creation date.
- Account identifier.
- Authentication method.

## **6.3 Changing contact information**

Where supported, changing a primary email address or phone number should follow a verification workflow.

Example:

```
CHANGE EMAIL ADDRESS

Current email:
user@example.com

New email:
[new-address@example.com]

Verification:
A verification request will be sent to the new address.

[Continue]
```

The system should not treat an unverified contact address as a verified recovery destination.

## **6.4 Account identifiers**

Account identifiers should remain stable.

Users should not be allowed to modify internal identity identifiers.

# **7. Appearance and Theme Settings**

## **7.1 Purpose**

Doku should provide flexible visual presentation settings.

The application must remain recognisably Doku while allowing individual users to choose an interface appearance that suits their working environment.

## **7.2 Theme options**

The interface should support:

- Light theme.
- Dark theme.
- Follow operating system.
- Organisation-provided theme where supported.

## **7.3 Appearance settings screen**

```
┌──────────────────────────────────────────────────────────────┐
│ APPEARANCE                                                    │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ THEME                                                        │
│                                                              │
│ (●) Follow System                                            │
│ ( ) Light                                                    │
│ ( ) Dark                                                     │
│                                                              │
│ ACCENT COLOUR                                                │
│                                                              │
│ [Colour Selection]                                           │
│                                                              │
│ DISPLAY SCALE                                                │
│                                                              │
│ [-------------●-------------]                                │
│                                                              │
│ FONT SIZE                                                    │
│                                                              │
│ [Small] [Default] [Large] [Extra Large]                      │
│                                                              │
│ [Preview Changes] [Save Preferences]                         │
└──────────────────────────────────────────────────────────────┘
```

## **7.4 Accent colours**

Users may select from approved accent colours.

The application should maintain sufficient contrast and readable interface elements.

Custom colours must not make important status indicators indistinguishable.

## **7.5 Display scaling**

Users should be able to adjust the interface scale to suit their monitor and viewing distance.

The interface must remain usable at supported scaling levels.

## **7.6 Font settings**

The system should support suitable font sizes.

Font adjustments must not cause:

- Hidden controls.
- Overlapping text.
- Unreadable tables.
- Broken navigation.
- Unusable dialog layouts.

## **7.7 Theme consistency**

Theme preferences should apply consistently across:

- Global Navigation.
- Command Centre.
- Business Centres.
- Creative Studio.
- Workspace Manager.
- Dialogues.
- Notifications.
- Account settings.

Components should use the shared Doku design system.

# **8. Language and Regional Preferences**

## **8.1 Purpose**

Doku is intended to support businesses in different countries and regions.

The language and regional settings should allow users to select their preferred interface language and presentation conventions.

These settings must remain distinct from the organisation's legal and financial configuration.

## **8.2 Language preferences**

The system should support:

- Application display language.
- Preferred language.
- Available translation packs.
- Fallback language.

Initial V1 languages must be confirmed based on translation readiness.

English may be used as the initial application language.

Additional languages should be introduced through properly maintained translation resources.

## **8.3 Regional display preferences**

Users may select personal presentation preferences for:

- Date format.
- Time format.
- First day of the week.
- Number formatting.
- Interface language.

## **8.4 Currency display**

The user's preferred display currency may influence permitted presentation views.

However, it must not change:

- The organisation's base currency.
- Transaction currency.
- Accounting records.
- Financial reporting rules.
- Exchange-rate calculations.

Financial currency configuration remains controlled by Finance and Organisation settings.

## **8.5 Time zones**

The interface may display times using the user's selected time zone where appropriate.

Business records must preserve authoritative timestamps and their applicable business context.

The system must not silently change transaction dates because a user changes their personal time zone.

## **8.6 Regional configuration separation**

Personal regional preferences must not override:

- Legal business location.
- Tax configuration.
- Statutory financial periods.
- Official accounting currency.
- Country-specific compliance rules.

# **9. Accessibility Settings**

## **9.1 Purpose**

Doku should be usable by people with different accessibility requirements and working environments.

Accessibility must be incorporated into the design system rather than treated as a separate product.

## **9.2 Accessibility options**

The settings environment should support:

- Larger text.
- High-contrast mode.
- Reduced animation.
- Clear focus indicators.
- Keyboard navigation.
- Screen-reader-compatible labels.
- Alternative visual status indicators.
- Accessible interaction targets.
- Supported colour-vision accommodations.

## **9.3 Accessibility screen**

```
┌──────────────────────────────────────────────────────────────┐
│ ACCESSIBILITY                                                 │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ TEXT                                                         │
│ Larger Text                                      [Enabled]   │
│                                                              │
│ DISPLAY                                                      │
│ High Contrast                                   [Disabled]  │
│ Reduce Motion                                   [Enabled]   │
│                                                              │
│ NAVIGATION                                                   │
│ Enhanced Focus Indicators                        [Enabled]   │
│ Keyboard Navigation                              [Enabled]   │
│                                                              │
│ NOTIFICATIONS                                                │
│ Visual Status Labels                              [Enabled]   │
│                                                              │
│ [Save Preferences]                                           │
└──────────────────────────────────────────────────────────────┘
```

## **9.4 Reduced motion**

When enabled:

- Reduce unnecessary animation.
- Avoid distracting transitions.
- Prefer simple state changes.
- Preserve important interaction feedback.

## **9.5 Colour accessibility**

Important information must not rely exclusively on colour.

Examples:

- Critical alerts should include an icon and text.
- Success and failure states should include descriptive labels.
- Charts should provide readable labels and alternative summaries.

## **9.6 Keyboard accessibility**

All primary application functions should remain accessible through supported keyboard interactions.

The settings interface must not introduce inaccessible custom controls.

# **10. Workspace Preferences**

## **10.1 Purpose**

Workspace Manager provides the underlying workspace architecture.

Personal Settings should provide a convenient place for users to manage their individual workspace defaults.

## **10.2 Preferences**

Users may configure:

- Default workspace.
- Startup workspace.
- Preferred layout.
- Restore previous session.
- Automatically restore selected components.
- Preferred window arrangement.
- Default workspace profile.

## **10.3 Startup behaviour**

The user may select:

1. Open Command Centre.
2. Open a selected workspace.
3. Restore the previous session.
4. Open the default role-based destination.

The final choice must respect organisational policies and application readiness.

## **10.4 Workspace restoration**

Before restoring a saved workspace, Doku must check:

- Component availability.
- Component compatibility.
- User permissions.
- Monitor availability.
- Display configuration.
- Context validity.

An unavailable component should not prevent the entire workspace from opening.

## **10.5 Multi-monitor preferences**

Users may configure supported preferences for:

- Preferred primary monitor.
- Default component placement.
- Workspace restoration behaviour.
- Window arrangement.

Actual monitor availability must be detected at runtime.

# **11. Navigation Preferences**

## **11.1 Purpose**

Global Navigation provides the shared navigation system.

Personal Settings provides access to individual navigation preferences.

## **11.2 Available preferences**

Users may configure:

- Navigation panel expanded or collapsed.
- Navigation panel width.
- Favourite destinations.
- Preferred navigation groups.
- Quick Access arrangement.
- Recent destination visibility.
- Default home destination.

## **11.3 Navigation restrictions**

Personal preferences must not:

- Grant access to restricted components.
- Remove mandatory security controls.
- Change assigned roles.
- Change organisational permissions.
- Override organisation-wide navigation policies.

## **11.4 Reset navigation preferences**

Users should be able to restore their navigation layout to the default configuration.

This operation must not affect other users.

# **12. Notification Preferences**

## **12.1 Purpose**

Notification preferences allow users to personalise the delivery and presentation of permitted notifications.

The Notification Centre remains the owner of notification functionality.

This section provides access to its personal configuration.

## **12.2 Preference options**

Users may configure:

- Desktop notification behaviour.
- Sound preferences.
- Notification categories.
- Non-critical notification preferences.
- Quiet hours.
- Summary frequency.
- Supported delivery channels.

## **12.3 Policy-controlled notifications**

The system must identify notifications that cannot be disabled because of organisational or security requirements.

Examples may include:

- Mandatory security alerts.
- Critical system warnings.
- Required approval notices.
- Account security notifications.

## **12.4 Integration**

Changes should be saved through the Notification Service or the appropriate Configuration Service interface.

The Personal Settings interface must not duplicate notification rules or recipient resolution logic.

# **13. Doku Assistant and Intelligence Preferences**

## **13.1 Purpose**

Doku Intelligence should support personal interaction preferences.

Users should be able to configure how Doku communicates with them without changing the assistant's underlying security or intelligence architecture.

## **13.2 Assistant presentation**

Where supported, users may select:

- Neutral presentation.
- Male-presenting voice.
- Female-presenting voice.

The selected presentation should not change the assistant's permissions, reliability requirements or functional capabilities.

## **13.3 Assistant response preferences**

Users may configure:

- Concise responses.
- Detailed explanations.
- Step-by-step guidance.
- Beginner-friendly explanations.
- Technical explanations.
- Preferred response language.

These preferences affect presentation rather than authority.

## **13.4 Assistant interaction modes**

Where implemented, users may choose:

- Text interaction.
- Voice interaction.
- Conversational assistance.
- Direct command interaction.

The availability of these modes depends on installed capabilities and supported devices.

## **13.5 Intelligence data preferences**

Users may be provided with clear controls describing:

- Which external AI services may be used.
- Whether external processing is enabled.
- Which data categories may be shared.
- Whether confirmation is required before sending data externally.

These controls must operate within the established Doku Privacy Gateway and organisational policies.

Users must not be led to believe that a personal preference can override mandatory business privacy rules.

# **14. Voice and Interaction Preferences**

## **14.1 Purpose**

Doku should provide optional voice-based interaction where supported.

The Personal Settings environment should allow users to configure the available voice experience.

## **14.2 Preferences**

Potential settings include:

- Preferred voice.
- Speech rate.
- Voice volume.
- Voice interaction enabled or disabled.
- Automatic speech playback.
- Push-to-talk preference.
- Supported microphone selection.
- Supported output device selection.

## **14.3 Voice presentation**

Voice preferences must not change:

- User identity.
- Authentication requirements.
- Action permissions.
- Approval authority.
- Business data access.

## **14.4 Privacy**

Microphone access must follow operating-system permission controls.

Doku must clearly indicate when voice capture is active.

The system must not conduct covert audio recording.

# **15. Account Security and Session Management**

## **15.1 Purpose**

Users need visibility into their authenticated sessions and available account security controls.

This interface complements the Security Centre.

It does not replace the Security Centre's administrative security management capabilities.

## **15.2 Security overview**

The account security screen may display:

- Authentication method.
- Password status where applicable.
- Multi-factor authentication status where supported.
- Recent account security events.
- Active sessions.
- Connected devices.
- Recovery configuration status.

## **15.3 Password management**

Where password authentication is supported, users may:

- Change their password.
- Verify their current credentials.
- Set a new password.
- Review password requirements.

Password rules must be enforced by the Identity Service.

The interface must never display existing passwords.

## **15.4 Multi-factor authentication**

Where supported by the Identity Service, users may:

- Configure an approved authentication method.
- Review registered methods.
- Replace a lost method through a secure recovery process.
- Review authentication status.

The interface must not implement its own authentication mechanism.

## **15.5 Active sessions**

The user should be able to view supported authenticated sessions.

Example:

```
┌──────────────────────────────────────────────────────────────┐
│ ACTIVE SESSIONS                                                │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ Current Device                                               │
│ Windows Desktop                                              │
│ Current Session                                              │
│                                                              │
│ Other Session                                                │
│ Registered Doku Computer                                     │
│ Last Active: Yesterday                                       │
│                                                              │
│ [Review Session]                                             │
│ [Sign Out Other Session]                                     │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## **15.6 Session termination**

Where supported, users may terminate other sessions.

The current session should not be terminated accidentally without appropriate confirmation.

Session termination must be performed by the Identity Service.

## **15.7 Security event visibility**

Users may view relevant personal security events.

Examples:

- Successful sign-in.
- Failed sign-in.
- Password change.
- Authentication method change.
- Session termination.
- Security verification.

The detailed administrative security record remains available through authorised Security Centre workflows.

# **16. Connected Devices**

## **16.1 Purpose**

Users may access Doku from multiple registered devices, depending on the deployment configuration.

The account interface should provide visibility into devices associated with their authenticated identity.

## **16.2 Device information**

Where supported:

- Device name.
- Device type.
- Registered status.
- Last active time.
- Device registration date.
- Current session status.
- Device trust status.

## **16.3 Device actions**

Depending on permissions:

- View device details.
- Rename personal device labels.
- Review device status.
- Sign out a device session.
- Request device removal.
- Review registration information.

## **16.4 Administrative separation**

Personal device visibility must not grant users access to organisation-wide device administration.

The Security Centre and System Guardian remain responsible for broader device and security administration.

## **16.5 Untrusted device warning**

If a device is not recognised or no longer trusted, Doku should display a clear warning and follow the applicable Trust Service policy.

# **17. Privacy Preferences and Personal Data**

## **17.1 Purpose**

Users should be able to understand how their personal account information is handled within Doku.

## **17.2 Privacy settings**

Where supported, users may review:

- Personal profile information.
- Personal account activity.
- Connected services.
- Data processing preferences.
- External AI processing preferences.
- Optional telemetry preferences.
- Available data export options.

## **17.3 Personal activity**

Users may be able to review relevant personal activity, subject to organisational policies and audit requirements.

Personal activity history must not be presented as if it were the complete authoritative business audit record.

## **17.4 Data export**

Where policy and technical capability permit, users may request an export of their personal account information.

The system must distinguish personal information from organisation-owned business records.

A user must not be able to export confidential business data merely because they are associated with the organisation.

## **17.5 Account deactivation**

Users should not be able to independently deactivate organisational accounts where the organisation controls account lifecycle.

A permitted personal account closure process may be offered for independently managed Doku accounts.

Organisational accounts must follow authorised administrative procedures.

# **18. Connected Services and Integrations**

## **18.1 Purpose**

Doku may support integrations with external services.

Users should be able to review personal connections where those integrations are user-specific.

## **18.2 Examples**

Potential integrations include:

- Email services.
- Calendar services.
- Cloud storage.
- Document services.
- Authentication providers.
- Communication platforms.

These are integration possibilities, not commitments that every provider will be supported in V1.

## **18.3 Connection management**

Where supported, users may:

- View connected services.
- Review connection status.
- Review granted access scopes.
- Disconnect a personal connection.
- Reconnect an expired integration.

## **18.4 Organisation-owned integrations**

Organisation-wide integrations must remain under organisation administration.

A user must not be able to disconnect a business-critical integration merely through personal settings.

## **18.5 Credential protection**

Integration credentials and tokens must be protected through the established security architecture.

They must never be displayed as readable secrets.

# **19. Reset and Restore Preferences**

## **19.1 Purpose**

Users may wish to restore their Doku interface to a default configuration.

## **19.2 Reset categories**

Doku should support separate reset operations for:

- Appearance.
- Accessibility preferences.
- Navigation preferences.
- Workspace preferences.
- Assistant presentation.
- Voice preferences.

## **19.3 Reset confirmation**

Before resetting, the system should explain:

- Which preferences will change.
- Whether the change is reversible.
- Whether the current session will be affected.

## **19.4 Reset boundaries**

Resetting personal preferences must never reset:

- Account identity.
- Authentication credentials.
- Organisational membership.
- Assigned permissions.
- Business data.
- Audit records.
- System configuration.

# **20. Notifications and Feedback**

## **20.1 Save feedback**

The interface should provide clear feedback when a setting is saved.

Examples:

- Preferences saved.
- Changes could not be saved.
- Verification required.
- Setting controlled by organisation policy.
- Connection unavailable.

## **20.2 Unsaved changes**

If a user changes settings and attempts to leave without saving, Doku should:

- Detect unsaved changes.
- Warn the user.
- Offer to save or discard.
- Preserve the existing settings if the user cancels.

## **20.3 Validation**

Invalid settings should produce understandable messages.

The system must not silently ignore invalid values.

# **21. Offline Behaviour and Synchronisation**

## **21.1 Purpose**

Doku is designed for local-first operation.

Personal settings should remain available under supported offline conditions.

## **21.2 Offline settings**

Where supported, users may:

- Change local appearance preferences.
- Change local accessibility preferences.
- Change navigation arrangement.
- Change local workspace preferences.
- Review cached account information.

## **21.3 Settings requiring connectivity**

Certain changes may require the authoritative Identity or Configuration Service.

Examples:

- Changing primary account email.
- Changing authentication credentials.
- Registering an authentication method.
- Terminating a remote session.
- Disconnecting a remote integration.

## **21.4 Synchronisation**

The system should distinguish:

- Saved locally.
- Pending synchronisation.
- Synchronised.
- Failed synchronisation.
- Rejected by organisational policy.

## **21.5 Conflict handling**

If a personal preference conflicts with an organisation policy:

1. Preserve the authoritative organisation policy.
2. Identify the conflicting personal setting.
3. Explain the restriction.
4. Apply the permitted value.
5. Record the relevant configuration outcome.

# **22. User Experience Requirements**

## **22.1 Simplicity**

The settings interface should be easy to understand.

Users should not need technical knowledge to change common preferences.

## **22.2 Progressive disclosure**

Basic settings should be immediately visible.

Advanced options should be grouped separately.

## **22.3 Consistency**

All settings screens should follow the shared Doku design system.

They should use consistent:

- Page headers.
- Navigation.
- Forms.
- Buttons.
- Validation.
- Confirmation dialogs.
- Save indicators.

## **22.4 Reversibility**

Where practical, personal preference changes should be reversible.

The user should be able to restore defaults without affecting business configuration.

## **22.5 Clear ownership**

Every organisation-controlled setting should clearly indicate that it is managed by the organisation.

# **23. Technical Integration Requirements**

## **23.1 Architectural ownership**

The desktop interface should communicate with supported Doku APIs.

It must not directly manipulate identity, permission or configuration databases.

## **23.2 Proposed application structure**

The following is a proposed UI organisation and must be reconciled with the existing Doku V1 project structure.

```
doku/
│
├── desktop/
│   └── account/
│       ├── account_overview/
│       │   ├── account_overview.py
│       │   └── account_status.py
│       │
│       ├── profile/
│       │   ├── personal_profile.py
│       │   ├── profile_image.py
│       │   └── account_information.py
│       │
│       ├── settings/
│       │   ├── settings_home.py
│       │   ├── appearance_settings.py
│       │   ├── language_settings.py
│       │   ├── accessibility_settings.py
│       │   ├── workspace_preferences.py
│       │   ├── navigation_preferences.py
│       │   ├── assistant_preferences.py
│       │   └── voice_preferences.py
│       │
│       ├── security/
│       │   ├── account_security.py
│       │   ├── session_management.py
│       │   └── connected_devices.py
│       │
│       ├── privacy/
│       │   ├── privacy_preferences.py
│       │   ├── personal_activity.py
│       │   └── data_export.py
│       │
│       └── services/
│           ├── account_service.py
│           ├── profile_service.py
│           ├── preference_service.py
│           ├── session_service.py
│           └── privacy_service.py
```

## **23.3 Service responsibilities**

| Service                 | Responsibility                                           |
| ----------------------- | -------------------------------------------------------- |
| Account Service         | Retrieves account information                            |
| Profile Service         | Manages permitted profile information                    |
| Identity Service        | Authentication and account identity                      |
| Configuration Service   | Stores personal and permitted organisational preferences |
| Authority Service       | Validates access to settings operations                  |
| Session Service         | Retrieves and manages supported sessions                 |
| Trust Service           | Provides relevant security information                   |
| Organisation Service    | Identifies organisation-controlled fields and policies   |
| Workspace Manager       | Provides workspace preference integration                |
| Notification Service    | Manages notification preference integration              |
| Synchronisation Service | Synchronises supported preference changes                |

## **23.4 Preference storage**

Personal preferences should be stored separately from organisation-wide configuration.

A conceptual preference structure:

```
user_preferences = {    "user_id": None,    "appearance": {        "theme": "system",        "accent_colour": "default",        "display_scale": 1.0,        "font_size": "default",    },    "language": {        "display_language": "en",        "date_format": "regional_default",        "time_format": "24_hour",        "time_zone": None,    },    "accessibility": {        "high_contrast": False,        "reduced_motion": False,        "larger_text": False,        "enhanced_focus": True,    },    "workspace": {        "startup_mode": "command_centre",        "restore_previous_session": False,        "default_workspace_id": None,    },    "assistant": {        "presentation": "neutral",        "response_style": "balanced",        "voice_enabled": False,    },}
```

This is an illustrative structure, not a final database schema.

The authoritative preference model and validation rules must be defined in the existing data and API specifications.

## **23.5 API requirements**

The interface requires supported API operations for:

- Retrieving account information.
- Retrieving profile information.
- Updating permitted profile fields.
- Uploading profile images.
- Retrieving personal preferences.
- Updating personal preferences.
- Retrieving organisation-controlled settings.
- Retrieving session information.
- Terminating permitted sessions.
- Retrieving connected device information.
- Updating supported accessibility preferences.
- Retrieving privacy settings.
- Requesting permitted data exports.

All operations must use the established authentication and authority mechanisms.

# **24. Security and Privacy Requirements**

Mandatory requirements:

1. Account information must only be available to the authenticated user or authorised administrators.
2. Personal settings must not grant permissions.
3. Users cannot independently change organisation-controlled roles.
4. Authentication credentials must be handled by the Identity Service.
5. Passwords must never be displayed.
6. Session management must use authoritative Identity Service operations.
7. Personal profile information must follow privacy policies.
8. Profile images must be validated before storage.
9. Personal settings must be isolated between users.
10. Organisational policies must override conflicting personal preferences.
11. External integrations must use protected credentials.
12. Personal data export must respect business data ownership.
13. Account security events must be recorded appropriately.
14. The application must not conduct covert microphone or camera activity.
15. Changes to security-sensitive account information must require appropriate verification.
16. The interface must accurately distinguish local and synchronised settings.

# **25. V1 Screen Inventory**

| ID      | Screen                       | Priority |
| ------- | ---------------------------- | -------- |
| ACC-001 | User Account Menu            | P0       |
| ACC-002 | Account Overview             | P0       |
| ACC-003 | Personal Profile             | P0       |
| ACC-004 | Profile Image Management     | P1       |
| ACC-005 | Account Information          | P0       |
| ACC-006 | Appearance Settings          | P0       |
| ACC-007 | Language and Region Settings | P1       |
| ACC-008 | Accessibility Settings       | P0       |
| ACC-009 | Workspace Preferences        | P1       |
| ACC-010 | Navigation Preferences       | P1       |
| ACC-011 | Notification Preferences     | P1       |
| ACC-012 | Doku Assistant Preferences   | P1       |
| ACC-013 | Voice Preferences            | P2       |
| ACC-014 | Account Security             | P0       |
| ACC-015 | Active Sessions              | P1       |
| ACC-016 | Connected Devices            | P1       |
| ACC-017 | Personal Privacy Settings    | P1       |
| ACC-018 | Connected Services           | P2       |
| ACC-019 | Personal Data Export         | P2       |
| ACC-020 | Reset Preferences            | P1       |
| ACC-021 | Account Assistance           | P1       |

Priority definitions:

- **P0:** Required for the initial V1 release.
- **P1:** Important enhancement.
- **P2:** Future capability.

# **26. V1 Implementation Scope**

## **26.1 Included in initial V1**

The initial implementation should support:

- User account menu.
- Account overview.
- Basic personal profile.
- Account information display.
- Appearance preferences.
- Light, dark and system themes.
- Basic font and display scaling.
- Core accessibility preferences.
- Basic workspace preferences.
- Basic navigation preferences.
- Integration with notification preferences.
- Account security overview.
- Password management where applicable.
- Existing Identity Service integration.
- Organisation policy visibility.
- Preference persistence.
- Local-first preference support where appropriate.

## **26.2 Deferred capabilities**

The following should be designed for but are not essential to the initial release:

- Extensive translation packs.
- Advanced voice personalisation.
- Advanced multi-device preference synchronisation.
- Complex connected-service management.
- Advanced privacy dashboards.
- Self-service personal data exports.
- Advanced session analytics.
- Custom themes.
- Advanced preference profiles.
- Automatic preference recommendations.

## **26.3 Initial pilot experience**

For the initial stationery and printing business, users should be able to:

1. View their account identity.
2. View their assigned business context.
3. Change their display name where permitted.
4. Select light or dark mode.
5. Adjust text size.
6. Enable accessibility preferences.
7. Configure their preferred startup workspace.
8. Review account security information.
9. Change their password where supported.
10. Manage permitted notification preferences.

A business administrator must remain responsible for organisational roles and employee account administration.

# **27. Acceptance Criteria**

## **27.1 Account management**

- Users can view their account information.
- Users can view their personal profile.
- Permitted profile fields can be updated.
- Organisation-controlled fields cannot be independently modified.
- Account status is accurately displayed.

## **27.2 Personalisation**

- Users can select supported themes.
- Theme changes apply consistently.
- Font size and display scaling work within supported limits.
- Accessibility preferences are applied correctly.
- Navigation preferences are retained.

## **27.3 Language and regional settings**

- Supported language preferences can be selected.
- Date and time presentation follows the selected preferences where appropriate.
- Personal preferences do not change financial or legal business configuration.
- Unsupported languages are not presented as available.

## **27.4 Workspace preferences**

- Users can configure a supported startup destination.
- Saved workspace preferences are retained.
- Workspace restoration checks component availability and permissions.
- Missing monitors or components do not crash the application.

## **27.5 Account security**

- Users can review their account security information.
- Supported credential changes use the Identity Service.
- Active sessions are displayed accurately where available.
- Session termination follows authoritative service controls.
- Security-sensitive changes require appropriate verification.

## **27.6 Privacy**

- Personal settings remain isolated between users.
- Data export respects business data ownership.
- Connected services display their actual connection state.
- Privacy controls accurately describe their effect.

## **27.7 Synchronisation**

- Supported preferences persist locally.
- Synchronisation status is visible where applicable.
- Organisation policy overrides conflicting preferences.
- Failed updates do not falsely report success.

# **28. Proposed UI Decision Register**

The following are proposed decisions for review, not automatically approved architectural decisions.

| ID         | Proposed decision                                                         | Reason                                                   |
| ---------- | ------------------------------------------------------------------------- | -------------------------------------------------------- |
| ACC-UI-001 | Provide a dedicated Account Overview                                      | Centralises personal account information                 |
| ACC-UI-002 | Separate personal profile from workforce records                          | Preserves ownership boundaries                           |
| ACC-UI-003 | Provide a dedicated Personal Settings environment                         | Makes personalisation discoverable                       |
| ACC-UI-004 | Support light, dark and system themes                                     | Accommodates different working environments              |
| ACC-UI-005 | Support accessible text and display scaling                               | Improves usability                                       |
| ACC-UI-006 | Separate personal regional settings from financial configuration          | Prevents accidental business configuration changes       |
| ACC-UI-007 | Integrate workspace preferences with Workspace Manager                    | Avoids duplicate workspace logic                         |
| ACC-UI-008 | Integrate notification preferences with Notification Service              | Maintains a single notification configuration source     |
| ACC-UI-009 | Provide personal Doku Assistant presentation preferences                  | Supports individual interaction preferences              |
| ACC-UI-010 | Keep assistant presentation separate from authority                       | Prevents personality settings from affecting permissions |
| ACC-UI-011 | Provide personal session visibility                                       | Improves account awareness                               |
| ACC-UI-012 | Integrate session management with Identity Service                        | Maintains authoritative authentication control           |
| ACC-UI-013 | Distinguish personal and organisation-controlled settings                 | Preserves governance                                     |
| ACC-UI-014 | Support preference reset operations                                       | Allows recovery from unwanted personalisation            |
| ACC-UI-015 | Support offline access to suitable personal preferences                   | Supports local-first operation                           |
| ACC-UI-016 | Provide privacy and data access visibility                                | Improves transparency                                    |
| ACC-UI-017 | Separate personal device visibility from administrative device management | Avoids overlapping security responsibilities             |
| ACC-UI-018 | Apply organisation policy precedence over personal preferences            | Preserves organisational governance                      |

# **29. Final Design Position**

The User Account, Profile & Personal Settings environment gives each Doku user control over their individual experience.

It allows users to personalise their interface, accessibility, workspace, language and assistant interaction preferences while preserving the central identity, authority and security architecture.

The distinction between personal and organisational settings is fundamental.

A user may personalise how Doku looks and behaves, but cannot use personal settings to change what they are authorised to do.

**The guiding principle is: One Doku environment, personalised experiences, centrally governed authority.**

**End of document.**

```

---

**Next in the UI sequence:** The Doku V1 **Application Settings, System Configuration & Administration Interface UI Specification**. This will cover the broader application-level configuration experience while keeping it separate from personal preferences, business organisation management and the existing Security Centre.
```