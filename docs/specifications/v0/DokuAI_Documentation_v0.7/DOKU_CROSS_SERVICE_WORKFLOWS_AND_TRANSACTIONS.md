# Doku Cross-Service Workflows and Transactions

**Document ID:** DPIA-004  
**Version:** 0.7  
**Status:** Approved

---

## 1. Purpose

Doku business operations frequently involve multiple services.

A purchase order, for example, may involve Inventory, Procurement, Finance, Supplier Management, Approval Management and Notifications.

This document defines how Doku coordinates operations that span multiple services.

## 2. Cross-Service Workflow Architecture

A cross-service workflow is a coordinated sequence of operations performed by multiple services.

The workflow must support:

- Defined stages.
- Dependencies.
- Persistent state.
- Permissions.
- Approval requirements.
- Failure handling.
- Recovery.
- Audit history.
- Cancellation where appropriate.

## 3. Workflow Coordinator

The Integration Coordinator and Workflow Integration Adapter coordinate cross-service operations.

The coordinator manages:

- Workflow initiation.
- Service requests.
- Dependencies.
- Stage transitions.
- Approval waits.
- Failure handling.
- Completion.
- Cancellation.
- Recovery.

The workflow does not need to execute in one continuous process.

## 4. Persistent Workflow State

A workflow must retain sufficient state to resume after interruptions.

Example:

{
  "workflow_id": "workflow-id",
  "workflow_type": "purchase_approval",
  "business_id": "business-id",
  "status": "awaiting_approval",
  "current_stage": "owner_approval",
  "created_at": "timestamp",
  "updated_at": "timestamp",
  "completed_stages": [],
  "pending_stages": [],
  "approval_reference": "approval-id"
}

This is an illustrative structure.

The actual schema will be established during implementation.

## 5. Distributed Transaction Coordination

Some workflows require several services to complete related operations.

A traditional database transaction cannot reliably cover independent services, databases and installations.

Doku will use Saga-based coordination for appropriate distributed transactions.

## 6. Saga Pattern

A Saga is a sequence of local transactions coordinated across services.

Each successful stage commits its own local operation.

If a later stage fails, the workflow may perform a compensating action.

A compensating action does not necessarily erase the earlier operation.

It records a corrective business action.

### Example: Purchase Order

1. Procurement creates a draft purchase order.
2. Authority Service checks approval requirements.
3. Manager approves.
4. Procurement submits the order.
5. Supplier communication is recorded.
6. Finance records the expected liability.
7. Inventory records expected delivery.

If submission fails after approval, the workflow can retry safely or return to a controlled recovery stage.

If an order has already been submitted, Doku must not blindly submit another copy.

## 7. Compensating Actions

Compensating actions must preserve business history.

Examples:

| Original operation | Appropriate correction |
|---|---|
| Sale completed | Record reversal or refund |
| Payment recorded | Record reversal or adjustment |
| Purchase submitted | Record cancellation request or supplier cancellation |
| Stock received | Record return or stock adjustment |
| Invoice issued | Issue credit note or reversal according to policy |

Doku must not silently delete historical financial or business records to simulate rollback.

## 8. Idempotency

Important operations must support idempotency.

An idempotency key identifies a logical operation.

If the same request is submitted again, the service checks whether that operation has already been completed.

This is especially important for:

- Sales.
- Payments.
- Refunds.
- Purchase orders.
- Stock adjustments.
- External notifications.
- Supplier submissions.

## 9. Integration State Manager

The Integration State Manager maintains:

- Workflow identity.
- Current stage.
- Completed operations.
- Pending operations.
- Failed operations.
- Retry count.
- Approval state.
- Correlation references.
- Recovery checkpoints.
- Completion status.

State must be stored persistently.

It must not depend solely on temporary memory inside a running application.

## 10. Failure and Recovery

When a workflow fails, Doku determines the appropriate response.

Possible responses:

- Retry.
- Wait for a service.
- Request human intervention.
- Resume from a checkpoint.
- Execute a compensating action.
- Reconcile the result.
- Cancel the workflow.

## 11. Approval Integration

Workflows must integrate with Doku Authority Service.

Approval requirements depend on:

- User role.
- Agent authority.
- Business policy.
- Branch scope.
- Transaction value.
- Action category.
- Delegated authority.

Example:

A regional manager may approve purchases up to K5,000.

A purchase exceeding that limit requires owner approval.

The workflow must not assume that a user who can prepare a purchase can also approve it.

## 12. Local and Distributed Workflows

Doku supports workflows operating:

- Within one computer.
- Within one branch network.
- Across multiple branches.
- Across local and central environments.
- Across authorised cloud services.

Doku Distributed Execution Layer (DDEL) may distribute eligible tasks.

DDEL distributes tasks and execution responsibility, not uncontrolled live process memory.

Execution leases, fencing tokens and persistent checkpoints remain applicable.

## 13. Workflow Example: Completed Sale

A completed sale may trigger the following sequence:

1. POS validates the transaction.
2. POS records the sale.
3. POS publishes `SaleCompleted`.
4. Inventory processes stock movement.
5. Finance updates financial records.
6. CRM updates customer history where applicable.
7. Analytics updates business reporting.
8. DAIS evaluates relevant business conditions.

Each service maintains its own authoritative records.

Failure in one downstream service must not automatically erase a valid sale.

The integration architecture must record pending work and recover it.

## 14. Workflow Example: Stock Replenishment

1. Inventory detects low stock.
2. Inventory publishes an event.
3. Inventory Agent analyses stock movement.
4. Procurement retrieves supplier information.
5. Agent prepares a purchase recommendation.
6. Procurement creates a draft purchase order.
7. Authority Service checks approval limits.
8. The authorised manager approves.
9. Procurement submits the order.
10. Finance records relevant obligations.
11. Inventory tracks expected delivery.
12. Doku notifies the relevant staff.

## 15. Cancellation

Workflows must support controlled cancellation.

Cancellation must:

- Verify authority.
- Determine completed stages.
- Identify external actions already performed.
- Execute necessary compensating actions.
- Preserve audit history.
- Notify relevant participants.

## 16. Architectural Principle

**A cross-service business operation must remain understandable, recoverable and accountable even when individual services fail.**

---

**End of Document**