from django.urls import path

from web import views, views_admin, views_catalog, views_finance, views_operations

app_name = "web"

urlpatterns = [
    path("", views.login_view, name="login"),
    path("app/", views.app_home, name="app"),
    path("lock/", views.lock_view, name="lock"),
    path("lock/keepalive/", views.lock_keepalive, name="lock_keepalive"),
    path("logout/", views.logout_view, name="logout"),
    path("app/tasks/<uuid:pk>/complete/", views.task_complete, name="task_complete"),
    path("app/search/", views_finance.search, name="search"),
    # Notifications
    path("app/notifications/", views_finance.notifications, name="notifications"),
    path(
        "app/notifications/<uuid:pk>/read/",
        views_finance.notification_read,
        name="notification_read",
    ),
    path(
        "app/notifications/read-all/",
        views_finance.notifications_read_all,
        name="notifications_read_all",
    ),
    # Products and services
    path("app/products/", views_catalog.product_list, name="products"),
    path("app/products/new/", views_catalog.product_new, name="product_new"),
    path("app/products/<uuid:pk>/", views_catalog.product_detail, name="product_detail"),
    path("app/products/<uuid:pk>/edit/", views_catalog.product_edit, name="product_edit"),
    path(
        "app/products/<uuid:pk>/toggle/",
        views_catalog.product_toggle,
        name="product_toggle",
    ),
    path("app/services/", views_catalog.service_list, name="services"),
    path("app/services/new/", views_catalog.service_new, name="service_new"),
    path("app/services/<uuid:pk>/edit/", views_catalog.service_edit, name="service_edit"),
    # Customers
    path("app/customers/", views_catalog.customer_list, name="customers"),
    path("app/customers/new/", views_catalog.customer_new, name="customer_new"),
    path("app/customers/<uuid:pk>/", views_catalog.customer_detail, name="customer_detail"),
    path("app/customers/<uuid:pk>/edit/", views_catalog.customer_edit, name="customer_edit"),
    path(
        "app/customers/<uuid:pk>/payment/",
        views_catalog.customer_payment,
        name="customer_payment",
    ),
    # Suppliers
    path("app/suppliers/", views_catalog.supplier_list, name="suppliers"),
    path("app/suppliers/new/", views_catalog.supplier_new, name="supplier_new"),
    path("app/suppliers/<uuid:pk>/", views_catalog.supplier_detail, name="supplier_detail"),
    path("app/suppliers/<uuid:pk>/edit/", views_catalog.supplier_edit, name="supplier_edit"),
    # Inventory
    path("app/inventory/", views_operations.inventory_list, name="inventory"),
    path(
        "app/inventory/receive/",
        views_operations.inventory_receive,
        name="inventory_receive",
    ),
    path(
        "app/inventory/adjustments/",
        views_operations.inventory_adjustments,
        name="inventory_adjustments",
    ),
    path(
        "app/inventory/adjustments/<uuid:pk>/approve/",
        views_operations.inventory_adjustment_approve,
        name="inventory_adjustment_approve",
    ),
    path(
        "app/inventory/movements/",
        views_operations.inventory_movements,
        name="inventory_movements",
    ),
    # Point of sale and sales
    path("app/pos/", views_operations.pos, name="pos"),
    path("app/pos/checkout/", views_operations.pos_checkout, name="pos_checkout"),
    path("app/sales/", views_operations.sale_list, name="sales"),
    path("app/sales/<uuid:pk>/", views_operations.sale_detail, name="sale_detail"),
    path("app/sales/<uuid:pk>/refund/", views_operations.sale_refund, name="sale_refund"),
    # Orders
    path("app/orders/", views_operations.order_list, name="orders"),
    path("app/orders/new/", views_operations.order_new, name="order_new"),
    path("app/orders/<uuid:pk>/", views_operations.order_detail, name="order_detail"),
    path(
        "app/orders/<uuid:pk>/transition/",
        views_operations.order_transition,
        name="order_transition",
    ),
    # Printing
    path("app/printing/", views_operations.printing_list, name="printing"),
    path("app/printing/new/", views_operations.printing_new, name="printing_new"),
    path("app/printing/<uuid:pk>/", views_operations.printing_detail, name="printing_detail"),
    path(
        "app/printing/<uuid:pk>/transition/",
        views_operations.printing_transition,
        name="printing_transition",
    ),
    path(
        "app/printing/<uuid:pk>/quotation/",
        views_operations.printing_quotation,
        name="printing_quotation",
    ),
    path(
        "app/printing/<uuid:pk>/quotation/<uuid:quotation_pk>/decide/",
        views_operations.printing_quotation_decide,
        name="printing_quotation_decide",
    ),
    # Procurement
    path("app/procurement/", views_operations.procurement_list, name="procurement"),
    path("app/procurement/new/", views_operations.procurement_new, name="procurement_new"),
    path(
        "app/procurement/<uuid:pk>/",
        views_operations.procurement_detail,
        name="procurement_detail",
    ),
    path(
        "app/procurement/<uuid:pk>/transition/",
        views_operations.procurement_transition,
        name="procurement_transition",
    ),
    path(
        "app/procurement/<uuid:pk>/receive/",
        views_operations.procurement_receive,
        name="procurement_receive",
    ),
    # Finance
    path("app/finance/", views_finance.finance_overview_page, name="finance"),
    path("app/finance/reports/", views_finance.finance_reports, name="finance_reports"),
    path(
        "app/finance/reports/<slug:report>/",
        views_finance.report_detail,
        name="report_detail",
    ),
    path("app/expenses/", views_finance.expenses, name="expenses"),
    path("app/expenses/new/", views_finance.expense_new, name="expense_new"),
    path("app/expenses/<uuid:pk>/pay/", views_finance.expense_pay, name="expense_pay"),
    path("app/receivables/", views_finance.receivables, name="receivables"),
    path("app/payables/", views_finance.payables, name="payables"),
    path("app/cashbook/", views_finance.cashbook, name="cashbook"),
    path("app/cashbook/open/", views_finance.cash_session_open, name="cash_session_open"),
    path(
        "app/cashbook/<uuid:pk>/close/",
        views_finance.cash_session_close,
        name="cash_session_close",
    ),
    # Documents and administration
    path("app/documents/", views_finance.documents, name="documents"),
    path("app/users/", views_finance.users, name="users"),
    path("app/settings/", views_finance.settings_page, name="settings"),
    path("app/audit/", views_finance.audit, name="audit"),
    # Setup, categories, stocktakes, administration, documents and exports
    path("setup/", views.setup, name="setup"),
    path("app/products/categories/", views_catalog.categories, name="categories"),
    path("app/products/categories/new/", views_catalog.category_new, name="category_new"),
    path(
        "app/products/categories/<uuid:pk>/edit/",
        views_catalog.category_edit,
        name="category_edit",
    ),
    path(
        "app/inventory/stocktakes/",
        views_operations.inventory_stocktakes,
        name="inventory_stocktakes",
    ),
    path(
        "app/inventory/stocktakes/start/",
        views_operations.inventory_stocktake_start,
        name="inventory_stocktake_start",
    ),
    path(
        "app/inventory/stocktakes/<uuid:pk>/",
        views_operations.inventory_stocktake_detail,
        name="inventory_stocktake_detail",
    ),
    path(
        "app/inventory/stocktakes/<uuid:pk>/complete/",
        views_operations.inventory_stocktake_complete,
        name="inventory_stocktake_complete",
    ),
    path(
        "app/inventory/stocktakes/<uuid:pk>/cancel/",
        views_operations.inventory_stocktake_cancel,
        name="inventory_stocktake_cancel",
    ),
    path("app/users/new/", views_admin.user_new, name="user_new"),
    path("app/roles/", views_admin.roles, name="roles"),
    path("app/roles/new/", views_admin.role_new, name="role_new"),
    path("app/roles/<uuid:pk>/edit/", views_admin.role_edit, name="role_edit"),
    path("app/backups/", views_admin.backups, name="backups"),
    path("app/backups/create/", views_admin.backup_create, name="backup_create"),
    path(
        "app/backups/<str:name>/download/",
        views_admin.backup_download,
        name="backup_download",
    ),
    path(
        "app/backups/<str:name>/restore/",
        views_admin.backup_restore,
        name="backup_restore",
    ),
    path("app/documents/new/", views_finance.document_new, name="document_new"),
    path(
        "app/documents/<uuid:pk>/download/",
        views_finance.document_download,
        name="document_download",
    ),
    path(
        "app/finance/reports/<slug:report>/export/",
        views_finance.report_export,
        name="report_export",
    ),
]
