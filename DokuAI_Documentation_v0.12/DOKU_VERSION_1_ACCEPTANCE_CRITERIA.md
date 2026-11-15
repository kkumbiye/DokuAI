# Doku Version 1 Acceptance Criteria

## 1. Business Setup

The system must allow an authorised user to:

- Create a business.
- Configure business settings.
- Create employee accounts.
- Assign roles.
- Configure the business profile.

## 2. Catalogue and Inventory

The system must allow authorised users to:

- Register products and services.
- Receive stock.
- Record stock adjustments.
- Perform stocktakes.
- View stock movements.
- View low-stock alerts.

## 3. Sales

The system must allow an authorised cashier to:

- Complete a sale.
- Record payment.
- Generate a receipt.
- Update inventory correctly.
- View sales history.

Returns and refunds must respect approval authority.

Daily cash activity must be reconcilable.

## 4. Printing and Orders

The system must allow an authorised employee to:

- Register a customer.
- Register a printing job.
- Prepare a quotation.
- Record customer approval.
- Track production.
- Perform quality checks.
- Mark a job ready for collection.
- Complete the order.
- Record payment.
- Maintain job history.

## 5. Finance

The system must:

- Post balanced accounting entries.
- Record income.
- Record expenses.
- Track receivables.
- Track payables.
- Reconcile cash and bank records where configured.
- Produce traceable financial reports.

## 6. Security and Reliability

The system must:

- Enforce role permissions.
- Enforce action authority.
- Audit significant actions.
- Back up the database and files.
- Restore from backup.
- Recover safely from interrupted operations.
- Operate essential workflows without internet.
- Upgrade without losing business records.

## 7. Usability

Pilot users must be able to learn essential tasks.

The business owner must be able to understand daily business activity.

Errors must explain safe next steps.

Users must be able to locate core functions without excessive navigation.

## 8. Release Gate

All critical workflows must pass automated and user acceptance tests.

No unresolved critical security or data-loss defect may remain.

The product must have a tested backup and recovery procedure before production release.