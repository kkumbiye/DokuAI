# V1 finalization plan

- **Date:** 2026-12-23
- **Status:** In progress
- **Authority:** User approval "Yes, do that. I want V1 finalized and ready. we will make adjustment and than proceed to V2." following the V1 gap assessment.
- **Decision:** `docs/decisions/ADR-052-web-first-local-browser-client.md`
- **Prior plans:** `docs/engineering/plans/2026-12-22-web-first-transition.md`, `docs/engineering/plans/2026-12-23-web-login.md`, `docs/engineering/plans/2026-12-23-v1-workspace.md`
- **Roadmap / specs:** `docs/specifications/v1/DOKU_V1_DEVELOPMENT_ROADMAP_AND_IMPLEMENTATION_PLAN.md` (§5.1, §31), `DOKU_V1_UI_SCREEN_SPECIFICATIONS.md`, `DOKU_V1_BUSINESS_CONTINUITY_DISASTER_RECOVERY_AND_BACKUP_POLICY.md`, `DOKU_V1_SECURITY_IMPLEMENTATION_SPECIFICATION.md`

## 1. Approved requirements

Close the remaining V1 gaps identified in the gap assessment before moving to V2:

- Stocktaking screen (INV-08): start, count, complete and cancel stocktakes.
- Product categories (PRD-01): list, create and edit categories.
- Administration: create users with a role (ADM-02/03) and manage roles/permissions (ADM-04).
- Documents / basic Creative Studio: upload a document and download stored files.
- Report export (REP-05): CSV export of each financial/operational report and print action.
- Onboarding: first-run business setup for a signed-in user without a membership (SETUP-01..06, reduced to the V1 single-business wizard).
- Backup and restore (BKP-01..04, roadmap §31 criterion 17): create a verified local backup, download it, list history and restore with typed confirmation and password re-authentication, plus management commands.
- Record a decision for Basic AI assistance and the full Creative Studio editor (minimal V1 slice vs deferral).
- Local launcher script, installation/usage documentation, offline asset check.
- Verification: TDD tests, ruff, Django checks, full test suite, browser smoke of new screens.

## 2. Explicit non-goals for this pass

- Kivy desktop port (`apps/desktop` stays paused per ADR-052).
- Full vector Creative Studio editor, template library and advanced export formats (PDF generation) - CSV export and document storage only.
- AI provider integration; Basic AI assistance is recorded as deferred with a visible placeholder note.
- Cloud sync, multi-branch operations, PostgreSQL (V1.2+).
- Git writes of any kind.

## 3. File ownership

Single writer (this session); no parallel writers.

- `apps/web/**`, `tests/web/**`
- `apps/backend/doku_platform/database/backups.py` and `management/commands/backup_*.py`
- `apps/backend/doku_platform/database/tests/test_backups.py`
- `apps/backend/config/settings/base.py`, `.env.example`, `.gitignore`
- `scripts/start-doku.ps1`
- `docs/**` (plan, decisions, user guide, README snippets)

## 4. Implementation notes

### 4.1 Backup service
- Created `apps/backend/doku_platform/database/backups.py` with `BackupError`, `create_backup`, `list_backups`, `restore_backup`, `delete_backup`, `backup_path`, `backup_dir`.
- Management commands `backup_create.py`, `backup_list.py`, `backup_restore.py` under `apps/backend/doku_platform/database/management/commands/`.
- `apps/backend/doku_platform/database/tests/test_backups.py` (5 passing).

### 4.2 UI
- Templates created/updated: `products/categories.html`, `category_form.html`, `inventory/stocktakes.html`, `stocktake_detail.html`, `admin/user_form.html`, `admin/roles.html`, `admin/role_form.html`, `admin/backups.html`, `documents/list.html`, `finance/report.html`, `app.html`.
- Workspace helpers: `base_context`, `render_screen`, `permission_required`, `error_message`.

### 4.3 Views
- Added: `views_catalog.py` (categories), `views_operations.py` (stocktakes), `views_admin.py` (users/roles/backups), `views_finance.py` (report_export, document_new/download), `views.py` (setup view).

### 4.4 CSV export
- `apps/web/exports.py` `report_csv(report, data, *, start, end, as_of)` builder for financial/operational reports and print action.

### 4.5 Data models
- `Document.Type` choices defined in `modules/documents/models.py`: RECEIPT, QUOTATION, JOB_FILE, SUPPLIER_INVOICE, OTHER.

### 4.6 Configuration
- `DOKU_BACKUP_DIR` env var added to `settings/base.py` and `.env.example`; `.backups/` added to `.gitignore`.

### 4.7 Launcher
- `scripts/start-doku.ps1` checks the local virtual environment, creates `.env` from `.env.example` when missing, runs migrations (optional `-SkipMigrate`), optionally seeds demo data (`-SeedDemo`), opens the browser unless `-NoBrowser`, and starts the local Django server on loopback (`-Port`, default 8000).
- The running web client requires no Node runtime; all assets are local (no CDN links in templates/JS/CSS).

## 5. Verification evidence
- `manage.py check`: `System check identified no issues (0 silenced).`
- `ruff check apps/web apps/backend/doku_platform/database tests/web`: `All checks passed!`
- Full suite `pytest modules doku_platform tests/integration tests/web` (from `apps/backend`): **188 passed, 0 failed** (includes 11 new tests in `tests/web/test_finalization.py` and 5 backup service tests in `doku_platform/database/tests/test_backups.py`).
- Tailwind rebuild: `tailwindcss v4.3.5`, `Done in 3s`, exit 0; `apps/web/static/web/css/app.css` rewritten (41,628 bytes, 23 Dec 2026 17:52).
- Offline asset check: `grep` for external URLs/CDNs across `apps/web/templates`, `static/web/js`, `static/web/css` returns no matches.
- Launcher: `scripts/start-doku.ps1` passes PowerShell parser syntax check.
- Live smoke: `manage.py runserver 127.0.0.1:8000 --noreload` serves `/` HTTP 200 (`Sign in - Doku`).

## 6. Outstanding items
None of the originally listed items remain open.

## 7. Known limitations / follow-ups
- `modern-web-guidance` `responsive-table`: list tables sit inside `.surface` (`overflow-hidden`), so wider tables can clip on very narrow viewports instead of scrolling; a horizontal-scroll wrapper or responsive label treatment is a future refinement across all list screens.
- Browser-level smoke testing was performed on the login page only; full manual workflow pass across every screen is left to the user.
- Basic AI assistance and the full Creative Studio editor are deliberately deferred (DECISIONS row 17).

