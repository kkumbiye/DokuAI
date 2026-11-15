# Vendored UI/UX skills — index

Community skills vendored from GitHub (researched via Snyk's "Top 8 Claude Skills
for UI/UX Engineers", UX Planet comparisons and community star counts) so
`@designer` and desktop/web implementers work from the same playbook. All are
MIT-licensed unless noted. Each file carries a banner stating its source and
how it maps to Doku's stack.

| File | Source | What it gives | Use for |
|---|---|---|---|
| `frontend-design.SKILL.md` | anthropics/skills (official) | Anti-generic aesthetic discipline; deliberate palette/type/layout choices; two-pass plan→critique; no AI-slop defaults | Every new screen; design direction |
| `better-interface.SKILL.md` | jakubkrehel/skills | Cross-discipline review orchestrator; evidence-based ranked findings (max 15, one per root cause); HIGH-escalation triggers (accessibility names, focus, contrast, destructive-action confirms); cheaper-fix ladder | Pre-delivery review of any screen |
| `better-ui.SKILL.md` | jakubkrehel/skills | Exact-value polish: radius+padding, elevation vs borders, press/transition timings (≤150 ms feedback, 300 ms entrances), icon weight/RTL rules | Component-level polish |
| `better-layout.SKILL.md` | jakubkrehel/skills | Grouping with space (inter-group ≥2× intra-group), shared-edge alignment, one primary action per view, content/controls separation, text-overflow planning | Screen composition, forms, nav |
| `ui-ux-pro-max.SKILL.md` | nextlevelbuilder/ui-ux-pro-max-skill (~29.6k★) | Searchable catalog: 80 styles, 192 product palettes, 74 font pairings, 120 UX guidelines, 25 chart types, 22 stacks; 1–10 priority checklist (Accessibility CRITICAL, touch 44px CRITICAL) | Exploration + pre-delivery checklist; its `html-tailwind` stack data feeds the future Doku webapp |
| `design-system-file.md` | superdesigndev/superdesign-skill | The DESIGN.md convention: one implementable design-system file | Binding convention — Doku's copy lives at `packages/doku_ui/DESIGN_SYSTEM.md` |

## How @designer uses these

1. **Before designing a screen:** read `frontend-design` (direction) + the
   design-system file (constraints).
2. **While implementing:** apply `better-layout` for composition and
   `better-ui` for component values (translated to KivyMD 2.0 APIs).
3. **Before delivery:** run the `better-interface` review + the
   `ui-ux-pro-max` checklist; only then hand the screen over for backend wiring.

## Framework note

Doku's backend is framework-agnostic by design — it serves any client. The
desktop app is KivyMD today; a Tailwind-flavored webapp is planned. The
web/CSS rules in these skills (transitions, hover media, container queries,
RTL logical properties) are not wasted: they bind to the web client, and their
*values* (spacing, timing, elevation, hierarchy) translate 1:1 to KivyMD.
