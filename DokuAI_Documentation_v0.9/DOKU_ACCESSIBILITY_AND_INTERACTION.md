# Doku Accessibility & Interaction Requirements

## 1. Interaction Modes

Doku supports direct and conversational interaction.

Users may interact through:

- Mouse.
- Keyboard.
- Forms.
- Menus.
- Shortcuts.
- Conversational AI.
- Voice, where supported.

Neither conversational interaction nor direct manipulation is mandatory for every task.

## 2. Accessibility

Doku should support:

- Readable typography.
- Scalable layouts.
- Keyboard navigation.
- Clear focus indicators.
- Understandable status indicators.
- Accessible contrast.
- Assistive technologies where supported.

## 3. Localisation

Support configurable:

- Language.
- Date formats.
- Number formats.
- Currency.
- Regional settings.

Localisation must not change the underlying meaning of stored values.

## 4. Error Handling

Errors must explain:

- What happened.
- What data was affected.
- Whether the action completed.
- What safe next step is available.

Ordinary users should not be exposed to secrets or internal stack traces.

## 5. Offline and Recovery

The interface must clearly communicate:

- Offline status.
- Synchronisation status.
- Conflicts.
- Degraded services.
- Recovery progress.

Users must understand which actions remain available.

## 6. Interaction Safety

Destructive and consequential actions require clear confirmation and, where appropriate, approval.

Undo must not be promised for actions that cannot safely be reversed.

Where reversal is impossible, Doku should use controlled compensating transactions.