# Doku V1 — Module Contracts

Binding interface between business modules. Every module owns its own tables and
**must not** write another module's tables. Cross-module effects happen by calling
these functions.

## Rules

1. Cross-module imports go **inside the function body**, never at module import
   time. This keeps Django's URL loading independent of build order.
2. All functions receive `business` (a `Business` instance unless stated).
3. All functions run inside the caller's transaction or open their own; none of
   them commit independently.
4. Money is `Decimal` with 2 places. Quantities use 3 places. Never `float`.
5. Reference numbers use `doku_platform.database.next_reference(business, key, prefix)`.
6. Domain events use `doku_platform.events.services.emit(...)` in the same
   transaction as the state change.

## Inventory — `modules.inventory.services`

```python
record_movement(*, business, product, location, movement_type, quantity,
                unit_cost=None, source_type="", source_id=None,
                reason="", performed_by=None) -> StockMovement
```
Appends an immutable `StockMovement` and updates the matching `StockBalance`
(`quantity_on_hand`, `quantity_available`). Negative resulting stock raises
`DokuAPIError` code `INSUFFICIENT_STOCK` (HTTP 409) unless movement type is an
adjustment/write-off approved by a stock count.

```python
reserve_stock(*, business, product, location, quantity) -> None
release_stock(*, business, product, location, quantity) -> None
available_quantity(*, business, product, location) -> Decimal
```

## Finance — `modules.finance.services`

```python
post_journal(*, business, journal_type, transaction_date, description, lines,
             source_type="", source_id=None, currency_code=None,
             actor=None, branch_id=None) -> Journal
```
`lines` is a list of dicts: `{"account": <Account|code str>, "debit": Decimal,
"credit": Decimal, "description": str}`. Rejects unbalanced entries with
`UNBALANCED_JOURNAL`, closed periods with `FINANCIAL_PERIOD_CLOSED`, and
non-positive-both lines with `VALIDATION_ERROR`. Posted journals are immutable.

```python
post_sale(*, business, sale, actor=None) -> Journal
post_expense(*, business, expense, actor=None) -> Journal
post_customer_payment(*, business, payment, actor=None) -> Journal
reverse_journal(*, journal, actor, reason="") -> Journal
account_by_code(*, business, code) -> Account
ensure_default_chart_of_accounts(*, business) -> None
```
`ensure_default_chart_of_accounts` is idempotent and must be called by business
bootstrap and by the seed command.

## Audit — `modules.audit.services`

```python
record_event(*, action_code, entity_type, entity_id, business=None, actor=None,
             actor_type="human", outcome="success", metadata=None,
             correlation_id=None) -> AuditEvent
```
Audit rows are immutable: no update or delete path may exist.

## Customers — `modules.customers.services`

```python
ensure_account(*, business, customer, currency_code=None) -> CustomerAccount
apply_account_transaction(*, business, customer, transaction_type, amount,
                          currency_code=None, transaction_date=None,
                          source_type="", source_id=None) -> CustomerAccountTransaction
```
Charges increase the outstanding balance, payments reduce it. Exceeding
`credit_limit` on a charge raises `DokuAPIError` code `CREDIT_LIMIT_EXCEEDED`
(HTTP 409).

## Notifications — `modules.notifications.services`

```python
notify(*, business, title, message, notification_type="system", recipient=None,
       source_type="", source_id=None, priority="normal") -> Notification
```

## Authority — `modules.authority.selectors`

`resolve_business_context(user, business_id, branch_id)` is already implemented
and is called by the request middleware. Approval helpers:
`requires_approval(action_code, amount, business)`,
`request_approval(...)`, `decide(...)`.

## Reporting — `modules.reporting`

Read-only. Uses selectors of other modules or raw aggregates over their tables
(`.values().annotate()`), never writes.
