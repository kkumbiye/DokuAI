# Doku Design System

Single source of UI truth for every Doku client. Doku V1 is web-first: the
local browser client (Django templates, HTMX, Tailwind CSS) implements this
file as the primary surface. The KivyMD desktop app is the later desktop and
mobile port target and implements the same tokens through
`packages/doku_ui/tokens.py` (values), `theme.py` (application) and
`components.py` (widgets). Read this file before designing any Doku surface —
it is implementable without reading the codebase. See
`docs/decisions/ADR-052-web-first-local-browser-client.md`.

---

## 1. Product context

**Doku** is a business operating environment for small Papua New Guinea
businesses: a local-first backend (the only authority for business values)
with client surfaces for the everyday operators — cashiers, stockkeepers,
owners. Money is PGK (`PGK 1,234.56`); dates are day-first (`DD/MM/YYYY`).

Core value: run the shop from one screen without depending on the internet.

Key journeys:

1. **Point of Sale** — search a product, build a cart, take payment, give
   change. Speed and legibility over decoration.
2. **Catalogue & stock** — find products, check prices and status.
3. **Sales history** — find a past sale and its receipt.
4. **Command Centre** — the day's headline numbers at a glance.

Design stance: a calm, professional light theme for data-heavy work. One
primary colour carries every primary action; the palette stays quiet so the
numbers are the loudest thing on screen. Restraint is the brand — one bold
moment per view (a dark totals strip, a large metric), everything else
disciplined.

---

## 2. Colour tokens

All pairs below are contrast-checked for WCAG 2.2 AA when used as intended.
Soft `*_container` colours are backgrounds and always pair with their dark
`on_*_container` foreground — never with white.

### Brand / primary — the only accent

| Token | Hex | Use |
|---|---|---|
| `primary` | `#2563EB` | Primary actions, selection, links, focus |
| `primary_hover` | `#1D4ED8` | Hover state |
| `primary_pressed` | `#1E40AF` | Pressed state |
| `primary_container` | `#DBEAFE` | Selected chips, toggles (with `on_primary_container`) |
| `primary_soft` | `#EFF6FF` | Largest quiet tint (hover rows, held-ticket chips) |
| `on_primary` | `#FFFFFF` | Text on `primary` |
| `on_primary_container` | `#1E3A8A` | Text on `primary_container`/`primary_soft` |

### Neutrals — five surface levels

| Token | Hex | Use |
|---|---|---|
| `surface_0` | `#FFFFFF` | Cards, table rows (top level) |
| `surface_1` | `#F6F8FA` | Page background, status bar |
| `surface_2` | `#EEF2F6` | Wells, filled controls |
| `surface_3` | `#E4EAF0` | Deeper wells |
| `surface_4` | `#D8E1E9` | Deepest level |
| `surface_inverse` | `#0F172A` | The one dark "moment" per view (POS till, toasts) |
| `on_surface` | `#0F172A` | Primary text |
| `on_surface_muted` | `#475569` | Secondary text, icons |
| `on_surface_subtle` | `#64748B` | Metadata text |
| `on_surface_inverse` | `#F8FAFC` | Text on `surface_inverse` |

### Navigation rail (shell) — navy

| Token | Hex | Use |
|---|---|---|
| `nav_surface` | `#17263B` | Navigation rail background |
| `nav_surface_hover` | `#1F3350` | Hovered destination |
| `nav_surface_active` | `#24405F` | Active destination tint |
| `on_nav` | `#FFFFFF` | Brand block, destination text |
| `on_nav_muted` | `#B9C6D6` | Group headers, tagline |
| `nav_accent` | `#2DD4BF` | Active indicator, badge pill |
| `on_nav_accent` | `#0B2A26` | Badge text |
| `outline` | `#CBD5E1` | Hairlines, input borders |
| `outline_strong` | `#94A3B8` | Emphasised lines, empty-state icons |
| `divider` | `#E2E8F0` | Row dividers |
| `scrim` | `#0F172A` at 48% | Dialog scrims, loading overlays |

### Semantic — always icon + label, never colour alone

| Family | Text | Container | Border |
|---|---|---|---|
| Success | `#15803D` (`success`) | `#DCFCE7` | `#86EFAC` |
| Warning | `#B45309` (`warning`) | `#FEF3C7` | `#FCD34D` |
| Danger | `#DC2626` (`danger`) | `#FEE2E2` | `#FCA5A5` |
| Info | `#0369A1` (`info`) | `#E0F2FE` | `#7DD3FC` |

Each family has a dark `on_*_container` foreground for text on the container
(`#14532D`, `#78350F`, `#7F1D1D`, `#075985`). Danger is reserved for
destructive actions and failures only — never decorative.

### Data accents (charts only)

`#2563EB` blue · `#0F766E` teal · `#B45309` amber · `#6D28D9` violet ·
`#64748B` slate.

---

## 3. Type ramp

Desktop-first compact scale. One UI family (Roboto until a brand face is
dropped into `assets/fonts`), plus a mono family for money and reference
numbers so figures align in columns.

| Step | Size/line | Weight | Use |
|---|---|---|---|
| `display` | 36 / 1.22 | 700 | Dashboard hero value |
| `title` | 24 / 1.33 | 600 | Workspace header |
| `subtitle` | 20 / 1.40 | 600 | Dialog headline |
| `heading` | 18 / 1.44 | 600 | Card titles |
| `body_large` | 16 / 1.50 | 400 | Lead text |
| `body` | 14 / 1.57 | 400 | Default body, button labels |
| `body_small` | 13 / 1.54 | 400 | Table cells |
| `label` | 13 / 1.54 | 600 | Field labels, list primary text |
| `caption` | 12 / 1.50 | 400 | Helper text, metadata |
| `overline` | 11 / 1.45 | 600 | Metric tile labels (uppercase) |
| `mono` | 13 / 1.58 | 400 | Money, quantities, SKUs — always mono |

Rules: money is always `PGK 12,345.67` (code, group separator, 2 decimals,
half-up rounding); quantities in payloads are 3-decimal strings (`"2.000"`);
never compute money with floats — the display may sum line amounts, but the
backend recomputes every authoritative total.

---

## 4. Spacing, radius, elevation, sizes

**Spacing** — strict 4 px grid: `4 / 8 / 12 / 16 / 24 / 32 / 48`
(`xs·sm·md·lg·xl·xxl·xxxl`). Group with space, not lines: the gap between
groups is ≥ 2× the gap inside a group. Screen margins `24–32`; card padding
`16`; component internals `4–12`.

**Radius** — `sm 4` (chips in tables), `md 8` (inputs, inner rows, buttons),
`lg 12` (cards, dialogs), `pill 999` (status chips). Nested surfaces sharing a
visible even inset: outer radius = inner radius + padding.

**Elevation** — semantic levels `flat 0 · card 1 · raised 2 · dialog 3 ·
overlay 4`. Cards use elevation for depth, hairline borders only for
structure (dividers, input edges, selected states).

**Component sizes (dp)** — touch target floor **44** (anything interactive);
button 44 (large/primary 48); icon button 44; field 56 with a 20 label row;
table rows and headers 44; screen header 64; chip 28; card padding 16;
toast min height 52. Cart/list lines may be taller (52–84) to keep steppers
and removes at the 44 floor.

---

## 5. Motion

Values are the contract; implement with the platform's transition utilities
(Tailwind `transition-*`, Kivy `Animation`).

| Moment | Pattern |
|---|---|
| Feedback on press | Instant (≤150 ms) — ripple/opacity/background, plus a static cue (colour/icon/label) |
| Keystroke/search feedback | Instant UI, debounced network (≈350 ms) |
| View first load | One orchestrated entrance, ~300 ms ease-out, panes staggered ~100 ms; no per-card loops |
| State change (added/removed) | ~150 ms fade; never animate a high-frequency interaction's meaning away |
| Success/error | Toast slides up ~220 ms from the bottom, exits ~160 ms |
| Reduced motion | Opacity cross-fade replaces all movement (future preference; respect it when the platform gains one) |

Motion answers an action; it never decorates. Skip entrance animation on
routine re-renders.

---

## 6. Component inventory

The desktop implements these in `doku_ui/components.py`; the webapp should
build the same contracts.

- **ScreenHeader** — 64 dp page heading (title 24, optional subtitle 14
  muted) with right-aligned action zone. Every workspace view opens with one.
- **Card** — white surface, radius 12, 16 padding, optional title row +
  trailing actions, body slot. Elevated (level 1).
- **Data table** — 44 dp striped rows, fixed + flex columns, mono money
  columns right-aligned, row click opens detail, built-in compact empty
  state. Header row tinted `#F1F5F9`; alt rows `#F8FAFC`; hover `#EFF6FF`.
- **Status chip** — 28 dp pill: tinted container + icon + label (colour never
  alone). Status map: draft/pending/paid/overdue/cancelled/…
- **Form field** — persistent label above (never placeholder-only), outlined
  input, always-visible helper/error row; error = alert icon **and** message
  in danger; `required` shows an asterisk. Multiline variant 112 dp.
- **Metric tile** — overline label, 32 dp value (mono when money), trend row
  (arrow **and** signed value; increase colours green/red by semantics).
- **Empty state** — centred icon + plain-language title + one sentence of
  direction; optional single call-to-action. Errors name the fix ("Check
  that the local backend is running…"), never show HTTP codes or tracebacks.
- **Toast** — bottom-anchored transient message, four tones
  (info/success/warning/error) each with its own icon + palette; optional
  action and close (44 dp). One toast at a time.
- **Confirm dialog** — headline + consequence sentence + cancel/confirm;
  destructive mode = danger accent + alert icon + verb-led label ("Clear
  cart"). Used for every destructive or replacing action.
- **Loading overlay** — dimmed scrim + spinner + present-participle
  ("Loading invoices…"); blocks input while active.
- **Buttons** — filled = the one primary action per view; tonal/outlined/
  text = secondary, in that emphasis order; icon buttons 44 dp for toolbars
  and steppers.

---

## 7. Screen patterns

### Workspace list (Inventory, Customers, Sales History…)

Navy rail (248dp, `nav_surface`) · light workspace · header with title/subtitle
· one elevated card containing the data table · errors render as the standard
empty state. One primary action in the header when a screen has one.

### Navigation rail (grouped, role-aware)

```
┌─ Doku ─────────────────────────────┐
│ Business operating environment     │
│                                    │
│ DAILY OPERATIONS                   │
│  ◉ Command Centre                  │  ← active: nav_surface_active + teal bar
│    Point of Sale                   │  (only when sales.create held)
│    Printing & Orders               │
│ CATALOGUE & CUSTOMERS              │
│    Inventory · Customers           │
│ INSIGHT & CONTROL                  │
│    Sales History · Reports         │
└────────────────────────────────────┘
```

- Groups are defined in `desktop.screens.NAV_GROUPS` (title + items with an
  optional minimum `permission`). The rail is rebuilt at sign-in from the
  user's effective permission codes; a destination without its permission is
  omitted, and a group whose every destination is hidden is dropped.
- Group headers are uppercase overlines (`on_nav_muted`, 10sp bold); items are
  46dp rows with icon + label, active state = `nav_surface_active` fill plus
  the teal accent on the icon.
- Optional badge pill (`nav_accent` background, `on_nav_accent` text) for
  unread notifications; count 0 hides it.
- The shell never trusts the client for permission decisions — the rail is
  only a convenience mirror; every destination's backend endpoints enforce
  authority server-side.

### Command Centre

Two-column grid of metric tiles; each tile is one headline number, nothing
else.

### Point of Sale (POS terminal)

Two-pane terminal — the fast path of the product. Asymmetric 55/45 split
(even split at narrow widths):

```
┌─ search field ───────────────────┐ ┌─ branch · customer ───────────┐
│ results: name+SKU · price (mono) │ │ ┌─ Cart ──────── [held chips]┐ │
│ 44–52 dp rows, click or Enter    │ │ │ name            PGK 25.00  │ │
│ adds the top result              │ │ │ SKU   [−] 1.000 [+] [🗑]    │ │
└──────────────────────────────────┘ │ ├─ till: dark strip ─────────┤ │
                                     │ │ 3 lines · PGK 190.50 mono  │ │
                                     │ ├─────────────────────────────┤ │
                                     │ │ Hold  Clear  Customer ·Checkout│
                                     │ └─────────────────────────────┘ │
```

- **Left** — search field with leading magnifier; debounced live results
  (`?search=…&page_size=20`); click adds to cart; **Enter adds the top
  result**. Empty/error states are the standard empty state.
- **Right** — branch selector (session branch, or pick when the business has
  several) and customer ("Walk-in customer" by default, searchable picker,
  clearable); cart lines with 44 dp qty steppers (quantities shown and sent
  as `"1.000"`) and remove; **totals strip is the one bold element**:
  `surface_inverse`, mono figures, labelled "Display subtotal" because the
  backend recomputes authoritative totals.
- **Action row** — Hold (tonal), Clear (text, confirms first), Add Customer
  (outlined), **Checkout** (filled, the only primary action; disabled until
  there are lines and a branch).
- **Checkout dialog** — payment method (Cash / Bank Transfer / EFTPOS /
  Digital as toggle chips), amount received (defaults to the display total),
  live change-due line, Confirm Sale. Cash may exceed the total (change
  shown); non-cash must match it exactly.
- **Flow** — `POST sales/` with `{branch, customer?, lines:[{product,
  quantity:"2.000"}]}` then `POST sales/{id}/complete/` with
  `{payments:[{payment_method, amount:"12.50"}]}`. Success → toast "Sale
  completed" (+"change due" when relevant) and an emptied cart. Failure →
  the backend's plain-language message as an error toast; if a draft was
  already created, the toast says so and points to Sales History.
- **Held sales** — Hold parks the cart client-side (in-memory ticket chips
  above the cart); restoring a ticket replaces the current cart after a
  confirm when the cart is not empty.

---

## 8. Accessibility floor

- Every interactive control ≥ 44×44 and reachable by keyboard where the
  platform allows (desktop V1 documents the screen-reader gap; the web client
  must not repeat it).
- Visible focus indicator on every focusable control (`focus_ring` colour).
- Body text contrast ≥ 4.5:1; state/meaning never by colour alone (icon +
  label always).
- Destructive actions confirm first and use danger accent + verb-led labels.
- Errors name the recovery path; empty states invite the next action.
- Icon-only controls need an accessible name (tooltip/`aria-label` on web).

---

## 9. Language

Sentence case, active voice, verb-led buttons that match their outcome
("Checkout" → "Sale completed"). Name things the operator knows: cart,
held sale, walk-in customer — not payload or endpoint names. No HTTP codes,
no tracebacks, no jargon.
