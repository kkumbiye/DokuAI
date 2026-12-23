# V1 web workspace modules plan

- **Date:** 2026-12-23
- **Status:** Complete (23 December 2026)
- **Authority:** Standing founder instruction to work autonomously until V1 is operational (following the login milestone)
- **Decision:** `docs/decisions/ADR-052-web-first-local-browser-client.md`
- **Architecture:** `docs/architecture/WEB_CLIENT_ARCHITECTURE.md`
- **Prior plan:** `docs/engineering/plans/2026-12-23-web-login.md`

## 1. Approved requirements

- Complete the V1 local browser client served by the local Django backend.
- Django remains the single authority for rules, calculations, permissions and data; web views are presentation/input only and call existing backend services/selectors without writing business tables directly.
- Session authentication and CSRF on all screens; permission checks map to backend permission codes with a friendly 403 page; missing records show a 404 page.
- Cover the V1 operational modules: Command Centre dashboard, products and services, customers, suppliers, inventory, point of sale and sales, orders, printing jobs, procurement, finance (overview, expenses, receivables, payables, cashbook, reports), documents, notifications, administration (users, settings, audit) and global search.
- TDD with tests driving rendered screens and form POSTs; preserve the dirty working tree with no Git writes.
- Apply the design-system tokens; consult and disclose `modern-web-guidance` for web UI code.

## 2. Implementation details

- Shell/context: `apps/web/workspace.py` — `Workspace` resolves membership, business, primary branch, effective permissions and unread notification count; `workspace_required`, `permission_required` (403 `web/forbidden.html`), `render_screen`, `NAV_GROUPS`, `error_message`.
- Input parsing: `apps/web/parsing.py` — `InputError`, `text`, `optional_date`, `required_date`, `decimal_value`, `integer_value`, `today`.
- Presentation filters: `apps/web/templatetags/web_tags.py` — `status_tone`, `money`, `qty`, `get_item`, `can`.
- Views (single writer, this session):
  - `apps/web/views.py` — login/logout, dashboard (`/app/`), task completion.
  - `apps/web/views_catalog.py` — products (list/new/detail/edit/toggle), services (list/new/edit), customers (list/new/detail/edit/payment), suppliers (list/new/detail/edit).
  - `apps/web/views_operations.py` — inventory (stock/receive/adjustments/movements), POS checkout and sales (list/detail/refund), orders (list/new/detail/transition), printing (list/new/detail/transition/quotation/decide), procurement (list/new/detail/transition/receive).
  - `apps/web/views_finance.py` — finance overview, expenses (list/new/pay), receivables, payables, cashbook (open/close), financial reports (index + 7 slugs: `profit-loss`, `trial-balance`, `balance-sheet`, `cash-summary`, `sales`, `inventory`, `printing`; unknown slug 404), documents, notifications (read/read-all), users, settings (POST guarded by `organisation.manage`), audit, global search.
- Routes: `apps/web/urls.py` with `<uuid:pk>` converters matching backend UUID primary keys.
- Templates: `web/base_app.html` shell plus module templates under `web/products/`, `web/services/`, `web/customers/`, `web/suppliers/`, `web/inventory/`, `web/sales/`, `web/orders/`, `web/printing/`, `web/procurement/`, `web/finance/`, `web/admin/`, `web/documents/`, and `web/notifications.html`, `web/search.html`, `web/forbidden.html`, `web/not_found.html`, `web/partials/_nav.html`, `web/partials/_chip.html`.
- JS: `apps/web/static/web/js/lines.js` (dynamic line rows on order/printing/procurement forms) and `apps/web/static/web/js/pos.js` (cart, totals, change, remove). Forms remain server-driven and work without client-side framework runtime.
- Styling: Tailwind v4 source `apps/web/static/web/css/input.css` (design tokens and component recipes) built to `apps/web/static/web/css/app.css`.

## 3. Backend defects found and corrected during verification

- `apps/backend/modules/identity/services.py` — `add_membership` looked up system roles with `business__in=[None, business]`, which never matches `NULL` in SQL, so new memberships received no role assignments. Fixed with a deterministic business-first lookup: a business-scoped role with the name, then a shared system role (`business__isnull=True`). Regression tests added in `apps/backend/modules/identity/tests/test_identity.py`.
- `apps/backend/modules/printing/selectors.py` — `turnaround_summary` imported `Avg` from `django.db.models.functions`; corrected to `django.db.models`.

The existing local demo database `.data/doku.sqlite3` (git-ignored) had been seeded before the role-lookup fix, so its memberships had no role assignments. The demo role assignments were restored using `ensure_system_roles` + `add_membership` for owner → Business Owner, mary → Cashier, john → Stock Controller, tom → Printing Operator.

## 4. Dependencies

- Existing backend Django modules and services/selectors (products, services_catalogue, customers, suppliers, inventory, sales, orders, printing, procurement, payments, finance, notifications, administration, identity, organisation, documents, audit, reporting).
- Existing session/login implementation from the login milestone.
- No new Python dependencies.

## 5. File ownership

Single writer (this session). No parallel writers.

- `apps/web/**`
- `tests/web/test_workspace.py`
- `apps/backend/modules/identity/services.py`
- `apps/backend/modules/printing/selectors.py`
- `apps/web/README.md`
- `docs/engineering/plans/2026-12-23-v1-workspace.md`

## 6. Acceptance criteria

- Every V1 module screen renders for an authorised user and every list/create/detail/action flow reaches the backend service/selector successfully.
- A role without a permission gets the 403 page; an unknown record or report slug gets the 404 page.
- Users without a business membership land on the shell with an empty-workspace state.
- Automated tests cover all of the above and pass alongside the existing suite.
- Browser smoke drives the real UI (login, page sweep, product creation, POS sale, expense creation, mobile width) with no console or page errors and no horizontal overflow.

## 7. Verification evidence

- Test-first: `tests/web/test_workspace.py` (31 tests) failed against the initial screens; failures were fixed in views/templates/backend as recorded in section 3 and in the test run history. Final web suite:
  - `pytest tests\web -q --no-header` → 51 passed.
- Full backend suite (from `apps/backend`, `..\..\.venv\Scripts\python.exe -m pytest modules doku_platform ..\..\tests\integration ..\..\tests\web -q --no-header`) → 216 passed.
- `manage.py check` → System check identified no issues (0 silenced).
- `ruff check apps\web apps\backend\config tests\web` → All checks passed.
- Headless Chromium smoke against `127.0.0.1:8013` (Playwright, 1280×900 and 390×844):
  - login succeeded and redirected to `/app/`;
  - 43 page visits returned 200 with no horizontal overflow;
  - product creation via form, POS add-item/checkout with receipt, and expense creation via form all succeeded;
  - mobile dashboard, POS and products had no horizontal overflow;
  - `FAILURES=[]`, `ERRORS=[]`.
- `modern-web-guidance` guides applied in this milestone chain: `autofill-sign-in-form`, `forms`, `accessible-error-announcement`, `accessibility` (from the login milestone); workspace screens reuse those patterns — visible labels, native inputs and selects, inline `role="alert"` errors, `aria-live="polite"` flash region, `role="status"`/`aria-current` navigation, semantic tables and status chips, visible focus rings and overflow-contained tables on mobile.

## 8. Risks and outstanding items

- Session timeout and idle-lock behaviour were open at the first completion and were implemented in the approved follow-up (section 9): configurable cookie lifetime plus server-enforced idle lock and AUTH-02 lock screen.
- Tailwind build uses the npm CLI fallback (`tools/bin/tailwind`); the CLI exits with code 1 on Windows even on success because its banner is written to stderr — validate by the output file's timestamp/size.
- `DOKU_DEMO_HINT_ENABLED` remains an environment flag for the dev demo hint; production behaviour is unchanged (hint also requires `DEBUG`).
- The demo database needed the role-assignment repair described in section 3; a fresh `seed_demo` after the identity fix produces correct assignments directly.
- Local machine CPU contention made the live dev server slow during manual smoke (login POST ~35 s, node startup ~22 s); automated tests use the test settings/hasher and are fast.

## 9. Approved follow-up: session policy and identity fix record

**Authority:** user approval (23 December 2026) for session-timeout behaviour within the specifications and formalizing the `add_membership` system-role lookup fix.

**Specifications applied:**

- IDN-004 (`DOKU_V1_PRODUCT_REQUIREMENTS_AND_ACCEPTANCE_SPECIFICATION.md` §8.1): sessions must expire according to configured policy.
- Security specification §7.1 (session requirements), §7.3 (configurable automatic locking after inactivity), §7.4 (logout), §7.5 (shared computers) and §28.1 (expired-session test coverage).
- UI screen specification §5.2 (AUTH-02 session lock screen: business identity, current user, reauthentication input, unlock, switch user; no sensitive data while locked) and §25.2.
- User interface specification §30.5 (no protected business information accessible through previous user's interface state).
- Accessibility specification (warnings and safe handling where security timeouts are necessary).
- `docs/architecture/WEB_CLIENT_ARCHITECTURE.md` §12 open decision (session timeout and lock behaviour); recorded as build-time decision row 16 in `docs/decisions/DECISIONS.md`.

**Session policy implementation:**

- `apps/backend/config/settings/base.py`: `SESSION_COOKIE_AGE` from `DOKU_SESSION_COOKIE_AGE` (default 86400 s), `SESSION_EXPIRE_AT_BROWSER_CLOSE` from `DOKU_SESSION_EXPIRE_AT_BROWSER_CLOSE` (default false), `DOKU_SESSION_IDLE_LOCK_SECONDS` from env (default 900 s; `0` disables); `web.middleware.SessionLockMiddleware` inserted after `AuthenticationMiddleware`. `.env.example` updated.
- `apps/web/session.py`: session keys `web_locked` and `web_last_activity`.
- `apps/web/middleware.py`: authenticated requests past the idle threshold mark the session locked; every `/lock/`, `/logout/` and static request passes, while `/app/` requests (GET or POST) redirect to `/lock/?next=<path>`. Locked sessions cannot reach application screens or execute actions.
- `apps/web/views.py`, `apps/web/urls.py`: `lock_view` at `/lock/` (GET/POST) renders AUTH-02 with only business name and current user; re-authenticates with the current password (generic error on failure, inactive accounts rejected), unlocks only to a safe `/app/` next URL; second form posts to `/logout/` as switch-user. `lock_keepalive` at `/lock/keepalive/` (POST; 204 unlocked, 409 locked, 401 anonymous). `login_view` sends an authenticated locked session to `/lock/`.
- `apps/web/templates/web/lock.html`: standalone lock screen (extends `web/base.html`, no workspace shell/navigation); labelled password input with `autocomplete="current-password"`, show/hide toggle, `role="alert"` error region, `aria-invalid`/`aria-describedby`, autofocus, loading state via `login.js`.
- `apps/web/templates/web/base_app.html`, `apps/web/static/web/js/session.js`, `apps/web/workspace.py`: shell exposes `session_idle_seconds`, warning banner with countdown and "Stay signed in" action; activity events send throttled keep-alive posts; idle expiry reloads into the server-enforced lock.
- `tests/web/test_session.py`: 19 tests covering policy defaults/flags, idle lock redirect and blocking of GET/POST, lock screen contract and data hiding, unlock success/failure/empty/inactive handling, next-URL safety, switch user, session expiry, CSRF enforcement, keep-alive responses, shell warning hooks and idle-lock disable switch.

**Identity defect record (`add_membership` system-role lookup):**

- **Defect:** `apps/backend/modules/identity/services.py` resolved roles with `Role.objects.filter(name=role_name).filter(business__in=[None, business])`. SQL `IN (NULL, ...)` never matches `NULL`, so shared system roles (`business` is NULL) were never found; memberships created after seeding had no `UserRoleAssignment` rows and therefore no permissions.
- **Fix:** deterministic two-step lookup — a role scoped to the business first, then a shared system role with `business__isnull=True`; unknown role names continue to be ignored. The now-unused `Q` import was removed.
- **Regression tests:** `apps/backend/modules/identity/tests/test_identity.py` (5 tests): `ensure_system_roles` creates every `SYSTEM_ROLE_TEMPLATES` shared role; `add_membership` assigns one and multiple template roles; a business-scoped role overrides a system role of the same name; unknown roles are ignored.
- **Data impact:** no migration or schema change. The local dev database `.data/doku.sqlite3` (git-ignored) had been repaired earlier with `ensure_system_roles` + `add_membership`; fresh `seed_demo` runs now assign roles correctly.
- **Files:** `apps/backend/modules/identity/services.py`, `apps/backend/modules/identity/tests/test_identity.py`.

**Verification evidence:**

- `pytest tests\web -q --no-header` → exit 0, 70 tests (20 login + 19 session + 31 workspace), all passed.
- Full backend suite from `apps/backend` (`pytest modules doku_platform ..\..\tests\integration ..\..\tests\web -q --no-header`) → exit 0, 172 tests collected and executed (including the 5 new identity regression tests, 70 web tests and 10 integration tests), all passed.
- `ruff check apps\web apps\backend\config tests\web apps\backend\modules\identity` → All checks passed (after `ruff check --fix` and `ruff format` on the new session/identity test files).
- `manage.py check` → System check identified no issues (0 silenced).
- Tailwind CSS rebuilt after adding the lock screen and warning banner: `app.css` 41,590 bytes.
- Not executed: a new live-browser idle-lock smoke after the lock changes (the earlier V1 headless Chromium smoke covered the pre-lock workspace; HTTP-level tests exercise lock redirect, lock screen content, unlock, switch-user, keep-alive and CSRF). Recommended next manual check: sign in, leave idle or set `DOKU_SESSION_IDLE_LOCK_SECONDS=3`, confirm lock screen and unlock.
- No Git commit, push, merge, reset or stash was performed; the pre-existing dirty working tree was preserved.
