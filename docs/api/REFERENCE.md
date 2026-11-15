# API Reference

Base URL: `http://127.0.0.1:8000/api/v1/` (Django dev server binds loopback only). Interactive schema: `/api/schema/swagger-ui/`.

## Envelope

Every JSON response uses the Doku envelope (renderer: `doku_platform.api.renderers.DokuJSONRenderer`):

```json
// success
{"success": true, "data": {...}, "meta": {"request_id": "...", "pagination": {"count": 0, "page": 1, "page_size": 20, "total_pages": 1}}}
// failure
{"success": false, "error": {"code": "VALIDATION_ERROR", "message": "...", "details": {...}}, "meta": {"request_id": "..."}}
```

Error codes: `VALIDATION_ERROR`, `AUTHENTICATION_REQUIRED`, `INSUFFICIENT_PERMISSION`, `BUSINESS_CONTEXT_REQUIRED`, `NOT_FOUND`, `CONFLICT`, `INVALID_WORKFLOW_TRANSITION`, `INSUFFICIENT_STOCK`, `CREDIT_LIMIT_EXCEEDED`, `UNBALANCED_JOURNAL`, `FINANCIAL_PERIOD_CLOSED`, `PAYMENT_ALREADY_PROCESSED`, `DUPLICATE_REFERENCE`, `FILE_REJECTED`, `INTERNAL_ERROR`.

## Auth

- `POST /api/v1/auth/login/` `{username, password}` → `data: {access_token, refresh_token, expires_in: 900}` (15-min access token).
- `POST /api/v1/auth/refresh/` `{refresh_token}` → new tokens.
- `POST /api/v1/auth/logout/` — blacklists the refresh token.
- Send `Authorization: Bearer <access_token>` on all other calls.

## Headers

| Header | Meaning |
|---|---|
| `X-Doku-Business-ID` | Mandatory business scope; resolved against the caller's active membership. Without it (or without membership) business-scoped routes fail with `BUSINESS_CONTEXT_REQUIRED`/`INSUFFICIENT_PERMISSION`. |
| `X-Doku-Branch-ID` | Optional branch scope (branch-limited role assignments only apply in matching branches). |
| `Idempotency-Key` | Optional; retries of the same key+endpoint return the stored response (`DUPLICATE_REFERENCE` on conflicting reuse). |
| `X-Request-ID` | Optional; echoed back, else a UUID is generated. |

## Pagination

List endpoints accept `page` (default 1) and `page_size` (default 20, max 200). Paginated payloads sit under `meta.pagination`.

## Endpoints by namespace

- **auth** — login, refresh, logout.
- **identity** — `identity/me/`, `identity/me/businesses/` (list of memberships), `identity/me/permissions/`; `permissions/` (catalogue); `users/`, `roles/` CRUD (+ `roles/{id}/permissions/` GET/PUT).
- **authority** — `approvals/`, `approvals/{id}/`, `approvals/{id}/decision/` (POST decision with required permission; self-approval blocked).
- **organisation** — `organisation/businesses/`, `branches/`, `departments/` (CRUD).
- **customers** — `customers/` CRUD + `customers/{id}/account/`, `customers/{id}/transactions/`, `customers/{id}/payments/`.
- **products** — `products/` CRUD + `products/barcode/{barcode}/`; `product-categories/`; `services/`; `suppliers/` + `suppliers/{id}/transactions/`, `suppliers/{id}/purchase-orders/`.
- **inventory** — `inventory/stock-balances/`, `inventory/stock-movements/` (GET + POST receipt), `inventory/stock-locations/`, `inventory/adjustments/` (+ `{id}/approve/`), `inventory/stocktakes/` (+ `{id}/complete/`), `inventory/valuation/`.
- **sales** — `sales/` CRUD + `sales/{id}/complete/`, `sales/{id}/cancel/`, `sales/{id}/receipt/`, `sales/{id}/refunds/`; `refunds/` + `refunds/{id}/approve/`, `refunds/{id}/complete/`.
- **payments** — `payments/` (create/get/list) + `payments/{id}/reverse/`; `cash-sessions/` + `current/?branch=`, `{id}/close/`, `{id}/reconcile/`.
- **orders** — `orders/` CRUD + `orders/{id}/transition/`, `/history/`, `/fulfilment/`, `/fulfilment/{id}/complete/`, `/items/`, `/items/{item_id}/delete/`, `/complete/`.
- **printing** — `printing/jobs/` CRUD + `assign/`, `transition/`, `complete/`, `quality-checks/`, `files/`, `production/`; `printing/quotations/` + `{id}/approve/`.
- **procurement** — `purchase-requests/` + `submit/`, `decide/`; `purchase-orders/` + `submit/`, `approve/`, `close/`; `goods-receipts/` (create drives stock movements + payables).
- **finance** — `finance/overview/`, `finance/accounts/`, `finance/expenses/` + `submit/`, `pay/`; `finance/journals/` + `{id}/post/`; `finance/reports/profit-and-loss/`, `balance-sheet/`, `cash-summary/`; `finance/receivables/`, `payables/`.
- **administration** — `administration/tasks/` + `assign/`, `complete/`; `administration/checklists/`.
- **notifications** — `notifications/`, `{id}/read/`, `read-all/`.
- **documents** — `documents/` (multipart upload, list, get, download, delete).
- **reports** — `reports/daily-sales/`, `inventory-summary/`, `printing-jobs/`, `cash-summary/`, `customer-balances/`, `sales-summary/` (query: `start_date`, `end_date`, `branch_id`, `currency_code`).
- **audit** — `audit/events/` (read-only, filterable).
- **configuration** — `configuration/business/`, `pos/`, `printing/`, `preferences/` (GET/PATCH).
- **background tasks** — `tasks/` (POST → 202), `tasks/{id}/`, `tasks/{id}/cancel/`.

## Permissions

Permission codes are `module.action` (e.g. `sales.create`, `inventory.adjust`, `finance.post_journal`, `printing.approve`, `reports.view`). The catalogue lives in `modules/identity/permissions_catalogue.py`; the full list is served by `GET /api/v1/permissions/`. ViewSets declare `required_permission` and per-action `permission_map`; the platform's `HasPermissionCode` checks the request's resolved business context.
