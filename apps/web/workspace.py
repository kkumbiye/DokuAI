"""Workspace context helpers for the Doku browser client.

The web layer resolves the signed-in user's active business and permissions
through the identity selectors, then exposes them to templates and views.
Business rules and calculations stay in the backend modules.
"""

from functools import wraps

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.urls import reverse

from modules.identity.selectors import effective_permission_codes, memberships_for_user
from modules.notifications.selectors import unread_count
from modules.organisation.selectors import primary_branch
from web.parsing import InputError


class Workspace:
    """The active business context for one signed-in browser session."""

    def __init__(self, request, membership):
        self.request = request
        self.membership = membership
        self.business = membership.business
        self.branch = primary_branch(self.business.pk)
        self.permissions = effective_permission_codes(membership)
        self.unread = unread_count(self.business.pk, request.user)

    def can(self, code):
        if "*" in self.permissions:
            return True
        if code in self.permissions:
            return True
        # A view permission implies read-only access to screens that only ask
        # for a broader action permission in the navigation definition.
        return False

    @property
    def currency(self):
        return self.business.default_currency


def _membership_for(request):
    memberships = list(memberships_for_user(request.user))
    if not memberships:
        return None
    return memberships[0]


def workspace_required(view):
    """Attach ``request.workspace``; send users without one to the landing page."""

    @wraps(view)
    @login_required
    def wrapper(request, *args, **kwargs):
        membership = _membership_for(request)
        if membership is None:
            messages.info(
                request,
                "Your account is not assigned to a business yet. Ask an administrator to add you.",
            )
            return redirect("web:app")
        request.workspace = Workspace(request, membership)
        return view(request, *args, **kwargs)

    return wrapper


def permission_required(code):
    """Require a workspace and a module permission; render a clear 403 otherwise."""

    def decorator(view):
        @wraps(view)
        @workspace_required
        def wrapper(request, *args, **kwargs):
            if not request.workspace.can(code):
                return render(
                    request,
                    "web/forbidden.html",
                    base_context(
                        request,
                        "Access restricted",
                        "",
                        [{"label": "Command Centre", "url": reverse("web:app")}],
                        subtitle="Your role does not include access to this area.",
                    ),
                    status=403,
                )
            return view(request, *args, **kwargs)

        return wrapper

    return decorator


#: Navigation definition: (group label, items). Each item is
#: (label, url name, active key, permission codes — any one grants access).
NAV_GROUPS = [
    (
        "Overview",
        [
            ("Command Centre", "web:app", "dashboard", ()),
        ],
    ),
    (
        "Business Operations",
        [
            ("Point of Sale", "web:pos", "pos", ("sales.view", "sales.create")),
            ("Orders", "web:orders", "orders", ("orders.view",)),
            ("Printing Jobs", "web:printing", "printing", ("printing.view",)),
            ("Inventory", "web:inventory", "inventory", ("inventory.view",)),
            (
                "Stocktakes",
                "web:inventory_stocktakes",
                "inventory_stocktakes",
                ("inventory.view", "inventory.stocktake"),
            ),
            (
                "Products and Services",
                "web:products",
                "products",
                ("products.view", "services.view"),
            ),
            ("Customers", "web:customers", "customers", ("customers.view",)),
            ("Suppliers", "web:suppliers", "suppliers", ("suppliers.view",)),
            ("Procurement", "web:procurement", "procurement", ("procurement.view",)),
        ],
    ),
    (
        "Financial Management",
        [
            ("Finance Overview", "web:finance", "finance", ("finance.view",)),
            ("Cashbook", "web:cashbook", "cashbook", ("payments.view", "finance.view")),
            ("Expenses", "web:expenses", "expenses", ("finance.view",)),
            ("Receivables", "web:receivables", "receivables", ("finance.view",)),
            ("Payables", "web:payables", "payables", ("finance.view",)),
            (
                "Financial Reports",
                "web:finance_reports",
                "finance_reports",
                ("finance.view_reports", "finance.view", "reports.view"),
            ),
        ],
    ),
    (
        "Creative",
        [
            ("Documents", "web:documents", "documents", ("documents.view",)),
        ],
    ),
    (
        "Administration",
        [
            (
                "Users and Roles",
                "web:users",
                "users",
                ("users.view", "roles.view"),
            ),
            (
                "Business Settings",
                "web:settings",
                "settings",
                ("organisation.view", "organisation.manage"),
            ),
            ("Audit Activity", "web:audit", "audit", ("audit.view",)),
            (
                "Backup and Restore",
                "web:backups",
                "backups",
                ("organisation.manage",),
            ),
        ],
    ),
]


def build_nav(workspace):
    groups = []
    for label, items in NAV_GROUPS:
        visible = [
            {"label": item_label, "url_name": url_name, "key": key}
            for item_label, url_name, key, codes in items
            if not codes or any(workspace.can(code) for code in codes)
        ]
        if visible:
            groups.append({"label": label, "items": visible})
    return groups


def error_message(exc):
    """Turn a backend or input exception into one plain-language sentence."""
    from django.core.exceptions import ObjectDoesNotExist
    from django.http import Http404

    from doku_platform.api.exceptions import DokuAPIError

    if isinstance(exc, (InputError, ObjectDoesNotExist, Http404)):
        return str(exc) or "The requested record was not found."
    if isinstance(exc, DokuAPIError):
        detail = getattr(exc, "detail", None)
        if isinstance(detail, (list, dict)):
            parts = []
            values = detail.values() if isinstance(detail, dict) else detail
            for value in values:
                if isinstance(value, (list, tuple)):
                    parts.extend(str(item) for item in value)
                else:
                    parts.append(str(value))
            detail = " ".join(parts)
        return str(detail or exc) or "The request could not be completed."
    return str(exc) or "The request could not be completed."


def base_context(request, title, active, breadcrumbs=None, subtitle=""):
    workspace = getattr(request, "workspace", None)
    return {
        "workspace": workspace,
        "business": workspace.business if workspace else None,
        "page_title": title,
        "page_subtitle": subtitle,
        "active_nav": active,
        "breadcrumbs": breadcrumbs or [],
        "nav_groups": build_nav(workspace) if workspace else [],
        "unread_count": workspace.unread if workspace else 0,
        "session_idle_seconds": max(
            0, int(getattr(settings, "DOKU_SESSION_IDLE_LOCK_SECONDS", 0) or 0)
        ),
    }


def render_screen(
    request, template, title, active, *, breadcrumbs=None, subtitle="", http_status=200, **context
):
    return render(
        request,
        template,
        base_context(request, title, active, breadcrumbs, subtitle) | context,
        status=http_status,
    )
