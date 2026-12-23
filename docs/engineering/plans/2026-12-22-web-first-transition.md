# Web-first transition and repository cleanup plan

- **Date:** 2026-12-22
- **Status:** Complete (22 December 2026)
- **Authority:** Founder approval of the recommended web-first stack and directory cleanup (`I approve. Execute your recommendations.`)
- **Decision:** `docs/decisions/ADR-052-web-first-local-browser-client.md`
- **Design:** `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`
- **Blueprint:** `docs/architecture/FOLDER_STRUCTURE_BLUEPRINT.md`

## 1. Approved requirements

- Adopt a **local browser client served by the local Django backend** as the V1 client.
- Use **Django templates + HTMX + Tailwind CSS + small vanilla JS/WAAPI**; no Node/SPA build.
- Keep Kivy/KivyMD as the later desktop/mobile port target; pause `apps/desktop`.
- Update active documentation for the web-first shift.
- Reorganise the repository into the approved target tree; keep historical material archived.
- Do not perform Git commits, pushes, resets or stashes; preserve pre-existing working-tree changes.
- Do not invent features or change approved business rules.

## 2. Proposed implementation details

- `apps/web/` is scaffolded as the web presentation Django app, mounted at `/` beside `/api/v1/`.
- New architecture docs: ADR-052, web client architecture, folder blueprint, docs index.
- Move root `DOKU_V1_*.md` + master plan to `docs/specifications/v1/`.
- Move historical `DokuAI_Documentation_v0.*` to `docs/specifications/v0/`, app design docs to `docs/specifications/design/`.
- Move AI protocol docs to `docs/agents/`.
- Move `source/` and `notes/` to `docs/archive/`; move `mock-up/` to `docs/design/mockups/`.
- Create `deployment/` and `tools/` placeholders with README notes; create `tests/web/`.
- Update active docs to reflect the web-first baseline and new paths.

## 3. Dependencies

- Existing Django 5.2 + DRF backend and demo database.
- Existing design system `packages/doku_ui/DESIGN_SYSTEM.md`.
- Harbour mock-up in `docs/design/mockups/harbour.png`.
- No new Python dependency is required for this cleanup pass. Tailwind tooling is a follow-up decision.

## 4. File ownership

Single writer (this session). No parallel writers.

Touched areas:

- `apps/web/README.md`, `tests/web/README.md`, `deployment/README.md`, `tools/README.md`
- `docs/README.md`, `docs/agents/`, `docs/specifications/`, `docs/archive/`, `docs/design/mockups/`
- `docs/architecture/`, `docs/decisions/`, `docs/engineering/plans/`
- `AGENTS.md`, `README.md`, `docs/ai-agents.md`
- Selected active specs under `docs/specifications/v1/`
- `packages/doku_ui/DESIGN_SYSTEM.md`

## 5. Steps

- [x] Create target directories.
- [x] Move root V1 specs and master plan to `docs/specifications/v1/`.
- [x] Move historical versions, app design docs, AI protocol docs, old scaffold, notes and mock-ups.
- [x] Create ADR-052 and web client architecture design.
- [x] Create folder blueprint and docs index.
- [x] Add `apps/web`, `tests/web`, `deployment`, `tools` placeholders.
- [x] Update root and active docs for web-first baseline and new paths.
- [x] Verify no stale root path references remain; run backend checks and tests.
- [x] Record evidence and finish plan.

## 8. Evidence

- Directory moves executed by filesystem move (no `git mv`, nothing staged). Root now holds only entry docs/config and top-level folders (`apps`, `packages`, `docs`, `tests`, `scripts`, `deployment`, `tools`, ignored runtime/tool dirs).
- Counts: `docs/specifications/v1` 37 files (36 `DOKU_V1_*.md` + master plan); `docs/specifications/v0` 12 version folders; `docs/agents` 2 files; `docs/design/mockups` 8 entries; `docs/archive` 207 entries.
- Web-first amendments: 22 files in `docs/specifications/v1/` carry the amendment banner; `DOKU_V1_DESKTOP_APPLICATION_ARCHITECTURE.md` retitled as the desktop/mobile port spec; ADR-004 status updated; ADR-052 added to `DOKU_V1_TECHNICAL_ARCHITECTURE_DECISION_REGISTER.md` and `docs/decisions/DECISIONS.md`.
- Root/working docs updated: `README.md`, `AGENTS.md`, `docs/README.md`, `docs/ai-agents.md`, `docs/architecture/OVERVIEW.md`, `docs/engineering/{MODULE_CONTRACTS,UI_EXECUTION_PLAN,DELEGATED_AGENT_TASK_TEMPLATE}.md` (UI plan annotated), `packages/doku_ui/DESIGN_SYSTEM.md`.
- `.gitignore` now ignores `.agents/`, `.openclaude/`, `.superpowers/`, `skills-lock.json`.
- Verification: `manage.py check` -> "System check identified no issues (0 silenced)."; `pytest modules ..\..\tests\integration -q` -> 100%, exit code 0 (97 tests).
- No commits, pushes, resets or stashes performed.

## 6. Acceptance criteria

- Repository root contains only entry docs/config and top-level folders.
- `docs/specifications/v1/` contains all 36 `DOKU_V1_*.md` files plus the master plan (37 files).
- `docs/specifications/v0/` contains all 12 version folders.
- `docs/design/mockups/` contains the three PNGs, `source/`, and `README.md`.
- `docs/archive/source-scaffold/` holds the old scaffold; no active code imports from it.
- Active docs state the web-first decision and link ADR-052; `AGENTS.md` authority paths are valid.
- `manage.py check` passes; existing automated tests still pass (no backend code changed).
- No Git state changed (no commit/push/stage).

## 7. Verification steps

- `git status --short` reviewed for expected moves plus pre-existing changes; nothing staged or committed.
- Path link checks: grep for moved filenames and old root paths in active docs.
- `cd apps/backend; ..\..\.venv\Scripts\python.exe manage.py check`.
- `cd apps/backend; ..\..\.venv\Scripts\python.exe -m pytest modules ..\..\tests\integration -q` (where available).
- Confirm no files were deleted unintentionally; count files before/after where practical.

## 9. Risks and unresolved decisions

- Some V1 specs contain many KivyMD references. This pass updates core statements and annotates affected specs; a full rewrite of every Kivy-specific section into both web and port guidance is a follow-up if required.
- Installing the folder-structure skill via `npx skills add` failed with a 300 s clone timeout; the fetched skill prompt was applied directly. Retry installation later or use the local blueprint.
- Tailwind build approach (standalone CLI vs local tooling) is unresolved; decide when implementing the login page.
- Wiring `apps/web` into Django settings/URLs is not done in this cleanup pass to avoid changing runtime behaviour without tests; it is the first implementation task.
- Pre-existing working-tree modifications are untouched; `git status` will show both them and these changes.
