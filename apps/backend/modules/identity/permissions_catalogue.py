"""The canonical Doku permission catalogue.

Permission codes follow ``module.action`` (API spec §8.1). This module is the
single source of truth used by seeding, role templates, and tests.
"""

#: module -> list of (action, human readable name)
PERMISSION_CATALOGUE: dict[str, list[tuple[str, str]]] = {
    "organisation": [
        ("view", "View organisation settings"),
        ("manage", "Manage business, branches and departments"),
    ],
    "users": [
        ("view", "View users"),
        ("create", "Create users"),
        ("update", "Update users"),
        ("deactivate", "Deactivate users"),
        ("manage", "Manage users and access"),
    ],
    "roles": [
        ("view", "View roles"),
        ("create", "Create roles"),
        ("update", "Update roles"),
        ("manage_permissions", "Change role permissions"),
    ],
    "approvals": [
        ("view", "View approval requests"),
        ("decide", "Decide approval requests"),
    ],
    "customers": [
        ("view", "View customers"),
        ("create", "Create customers"),
        ("update", "Update customers"),
        ("archive", "Archive customers"),
        ("manage_credit", "Manage customer credit accounts"),
    ],
    "products": [
        ("view", "View products"),
        ("create", "Create products"),
        ("update", "Update products"),
        ("archive", "Archive products"),
    ],
    "services": [
        ("view", "View services"),
        ("create", "Create services"),
        ("update", "Update services"),
    ],
    "suppliers": [
        ("view", "View suppliers"),
        ("create", "Create suppliers"),
        ("update", "Update suppliers"),
        ("archive", "Archive suppliers"),
    ],
    "inventory": [
        ("view", "View stock"),
        ("adjust", "Adjust stock"),
        ("stocktake", "Perform stocktakes"),
        ("receive", "Receive stock"),
        ("transfer", "Transfer stock"),
    ],
    "sales": [
        ("view", "View sales"),
        ("create", "Create and complete sales"),
        ("discount", "Apply discounts"),
        ("refund", "Refund sales"),
        ("cancel", "Cancel sales"),
    ],
    "payments": [
        ("view", "View payments"),
        ("create", "Record payments"),
        ("reverse", "Reverse payments"),
    ],
    "orders": [
        ("view", "View orders"),
        ("create", "Create orders"),
        ("update", "Update orders"),
        ("fulfil", "Fulfil orders"),
    ],
    "printing": [
        ("view", "View printing jobs"),
        ("create", "Create printing jobs and quotations"),
        ("assign", "Assign and progress printing jobs"),
        ("complete", "Complete printing jobs and quality checks"),
        ("approve", "Approve quotations and job exceptions"),
    ],
    "procurement": [
        ("view", "View procurement"),
        ("create", "Create requests and purchase orders"),
        ("update", "Update purchase orders"),
        ("approve", "Approve purchase orders"),
        ("receive", "Receive goods"),
    ],
    "finance": [
        ("view", "View financial records"),
        ("view_reports", "View financial reports"),
        ("record_expense", "Record expenses"),
        ("post_journal", "Post journals"),
        ("post", "Post financial entries"),
        ("manage_accounts", "Manage chart of accounts"),
        ("close_period", "Close financial periods"),
    ],
    "administration": [
        ("view", "View tasks and checklists"),
        ("create", "Create tasks and checklists"),
        ("update", "Update tasks and checklists"),
    ],
    "notifications": [
        ("view", "View notifications"),
    ],
    "documents": [
        ("view", "View documents"),
        ("create", "Upload documents"),
        ("delete", "Delete documents"),
    ],
    "reports": [
        ("view", "View reports"),
        ("export", "Export reports"),
    ],
    "audit": [
        ("view", "View audit events"),
    ],
    "configuration": [
        ("view", "View configuration"),
        ("update", "Update configuration"),
    ],
    "tasks": [
        ("view", "View background tasks"),
        ("create", "Create background tasks"),
        ("cancel", "Cancel background tasks"),
    ],
}


def all_permission_codes() -> list[str]:
    return [f"{module}.{action}" for module, actions in PERMISSION_CATALOGUE.items() for action, _ in actions]


def permission_name(module: str, action: str) -> str:
    for candidate_action, name in PERMISSION_CATALOGUE.get(module, []):
        if candidate_action == action:
            return name
    return f"{module}.{action}"


#: System role templates. Keys are role names, values are permission codes
#: ("*" means every permission in the catalogue).
SYSTEM_ROLE_TEMPLATES: dict[str, list[str]] = {
    "Business Owner": ["*"],
    "Manager": [
        "*",
    ],
    "Administrator": [
        "organisation.manage",
        "users.view",
        "users.create",
        "users.update",
        "users.deactivate",
        "users.manage",
        "roles.view",
        "roles.create",
        "roles.update",
        "roles.manage_permissions",
        "approvals.view",
        "approvals.decide",
        "configuration.view",
        "configuration.update",
        "audit.view",
        "reports.view",
        "reports.export",
        "administration.view",
        "administration.create",
        "administration.update",
        "notifications.view",
        "documents.view",
        "documents.create",
        "tasks.view",
        "tasks.create",
        "tasks.cancel",
    ],
    "Cashier": [
        "customers.view",
        "customers.create",
        "customers.update",
        "customers.manage_credit",
        "products.view",
        "services.view",
        "inventory.view",
        "sales.view",
        "sales.create",
        "sales.discount",
        "sales.refund",
        "payments.view",
        "payments.create",
        "payments.reverse",
        "orders.view",
        "orders.create",
        "orders.update",
        "reports.view",
        "notifications.view",
        "configuration.view",
    ],
    "Sales Assistant": [
        "customers.view",
        "customers.create",
        "products.view",
        "services.view",
        "inventory.view",
        "sales.view",
        "sales.create",
        "payments.view",
        "payments.create",
        "orders.view",
        "notifications.view",
    ],
    "Stock Controller": [
        "products.view",
        "products.create",
        "products.update",
        "products.archive",
        "services.view",
        "inventory.view",
        "inventory.adjust",
        "inventory.stocktake",
        "inventory.receive",
        "inventory.transfer",
        "suppliers.view",
        "suppliers.create",
        "suppliers.update",
        "procurement.view",
        "procurement.create",
        "procurement.update",
        "procurement.receive",
        "reports.view",
        "notifications.view",
    ],
    "Printing Operator": [
        "printing.view",
        "printing.create",
        "printing.assign",
        "printing.complete",
        "orders.view",
        "orders.update",
        "customers.view",
        "products.view",
        "services.view",
        "notifications.view",
    ],
}


def resolve_template_codes(role_name: str) -> list[str]:
    codes = SYSTEM_ROLE_TEMPLATES.get(role_name, [])
    if codes == ["*"]:
        return all_permission_codes()
    return list(codes)
