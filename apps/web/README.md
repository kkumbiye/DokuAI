# Doku web client

Local-first browser client served by the local Django backend.

- **Status:** V1 finalized 23 December 2026 — login (`/`), single-business setup wizard (`/setup/`), Command Centre dashboard (`/app/`), product/service/category/customer/supplier management, inventory (including stocktakes), point of sale and sales, orders, printing jobs, procurement, finance (expenses, cashbook, receivables, payables, reports with CSV export), documents upload/download, notifications, audit, administration (new user, roles and permissions, local backups/restore) and global search. Configurable session expiry and server-enforced idle lock (`/lock/`) are in place. Basic AI assistance and the full Creative Studio editor are deliberately deferred (decision row 17).
- **Stack:** Django templates + HTMX + Tailwind CSS + small vanilla JS (Web Animations API for motion). No Node/SPA runtime in V1.
- **Architecture:** `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`
- **Decision:** `docs/decisions/ADR-052-web-first-local-browser-client.md`
- **Plans:** `docs/engineering/plans/2026-12-22-web-first-transition.md`, `docs/engineering/plans/2026-12-23-web-login.md`, `docs/engineering/plans/2026-12-23-v1-workspace.md`
- **Design system:** `packages/doku_ui/DESIGN_SYSTEM.md`
- **Login mock-up:** `docs/design/mockups/` (Harbour direction)

## Rules

- The Django backend remains the single authority for rules, calculations and permissions.
- Business logic stays in backend services; this app is presentation and input only. Views call backend services/selectors and never write business tables directly.
- Sessions and CSRF are handled by Django; the browser client never stores plaintext passwords.
- Use design-system tokens only. Kivy/KivyMD is the later desktop and mobile port target.

## Layout

```text
apps/web/
  apps.py
  urls.py
  views.py              # login/logout, workspace setup wizard, Command Centre dashboard, task completion
  views_catalog.py      # products, categories, services, customers, suppliers
  views_operations.py   # inventory, stocktakes, POS/sales, orders, printing, procurement
  views_finance.py      # finance, expenses, cashbook, receivables, payables, reports + CSV export, documents, notifications, search
  views_admin.py        # new user, roles/permissions, backup and restore
  exports.py            # CSV report builders
  workspace.py          # Workspace context, permission guards, navigation, render_screen
  parsing.py            # input shape parsing helpers
  session.py            # session lock/activity session keys
  middleware.py         # SessionLockMiddleware: server-side idle lock
  templatetags/
    web_tags.py         # status_tone, money, qty, get_item, can
  templates/web/
    base.html
    base_app.html       # application shell (sidebar nav, header, search, notifications, idle warning)
    login.html
    lock.html           # AUTH-02 session lock screen (re-enter password or switch user)
    setup.html          # first-run single-business setup wizard
    app.html            # Command Centre dashboard
    forbidden.html
    not_found.html
    notifications.html
    search.html
    partials/
      _nav.html
      _chip.html
    products/           # list.html, form.html, detail.html, categories.html, category_form.html
    services/           # list.html, form.html
    customers/          # list.html, form.html, detail.html
    suppliers/          # list.html, form.html, detail.html
    inventory/          # stock.html, receive.html, adjustments.html, movements.html, stocktakes.html, stocktake_detail.html
    sales/              # pos.html, list.html, detail.html
    orders/             # list.html, form.html, detail.html
    printing/           # list.html, form.html, detail.html
    procurement/        # list.html, form.html, detail.html
    finance/            # overview.html, expenses.html, expense_form.html, receivables.html, payables.html, cashbook.html, reports.html, report.html
    admin/              # users.html, user_form.html, roles.html, role_form.html, backups.html, settings.html, audit.html
    documents/
      list.html         # includes upload form and download links
  static/web/
    css/input.css       # Tailwind source + design-system tokens and component recipes
    css/app.css         # built output
    js/login.js         # wordmark motion, password toggle, submit state
    js/session.js       # idle warning countdown, activity keepalive
    js/lines.js         # add/remove line rows on order, printing and procurement forms
    js/pos.js           # POS catalogue cart, totals and change
    img/
```

## Session policy

Session settings are configurable through the environment (see `.env.example`):

- `DOKU_SESSION_COOKIE_AGE` — cookie/session lifetime in seconds (default `86400`).
- `DOKU_SESSION_EXPIRE_AT_BROWSER_CLOSE` — expire the session when the browser closes (default `false`).
- `DOKU_SESSION_IDLE_LOCK_SECONDS` — idle time before the session locks (default `900`; `0` disables idle locking).

When the idle period elapses, `apps/web/middleware.py` marks the Django session locked and redirects application URLs to `/lock/` (AUTH-02). The lock screen shows only the business name, current user, password unlock form and a switch-user action (logout); no workspace data is rendered. Unlocking requires re-entering the current user's password and returns to the last application URL. The shell also shows an inactivity warning with a "Stay signed in" action and sends throttled keep-alive pings to `/lock/keepalive/` while the user is active.

## Tests

- `tests/web/test_login.py` — login contract, session/CSRF, redirect safety, demo hint and backend status.
- `tests/web/test_session.py` — session expiry, idle lock and password re-authentication.
- `tests/web/test_workspace.py` — dashboard, every module screen, create/detail/action flows, 403 permission page, 404 page and global search.
- `tests/web/test_finalization.py` — categories, stocktakes, new user/roles, documents upload/download, report CSV export, backups screen and the setup wizard.
- `apps/backend/doku_platform/database/tests/test_backups.py` — backup archive creation, listing, restore and validation (run with the backend suite).

## Tailwind build

`app.css` is built with the Tailwind v4 CLI from `tools/bin/tailwind` (git-ignored; install with `npm install --prefix tools/bin/tailwind --no-save --no-audit --no-fund tailwindcss@4 @tailwindcss/cli@4`). Rebuild from the repository root:

```powershell
$env:NODE_PATH = (Resolve-Path 'tools\bin\tailwind\node_modules').Path
& 'tools\bin\tailwind\node_modules\.bin\tailwindcss.cmd' -i 'apps\web\static\web\css\input.css' -o 'apps\web\static\web\css\app.css' --minify
```

Node is build tooling only; the running web client needs no Node runtime. Confirm the rebuild from the written `app.css` timestamp and size (the Tailwind CLI prints its banner even when the build succeeds).

## Launcher

Run the local web client with:

```powershell
.\scripts\start-doku.ps1
```

The launcher verifies the virtual environment, creates `.env` from `.env.example` when missing, applies migrations, starts the local Django server on `127.0.0.1:8000` and opens the browser. Options: `-Port`, `-HostAddress`, `-SkipMigrate`, `-SeedDemo`, `-NoBrowser`.

## Backups

`DOKU_BACKUP_DIR` sets the backup directory (default `.backups/`, git-ignored). The Backup and Restore screen lists local archives, creates one on demand, downloads it, and restores only after password re-authentication and typing `RESTORE`; a safety backup is taken automatically before restore. Equivalent management commands: `manage.py backup_create`, `manage.py backup_list`, `manage.py backup_restore <name> --confirm RESTORE`.

## Offline assets

The client is fully local: templates, JavaScript and CSS reference no CDN or external URLs (`base.html` and all pages work offline).
