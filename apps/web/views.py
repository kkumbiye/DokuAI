"""Presentation views for the Doku local browser client.

The web layer is presentation and input only. Authentication goes through
Django's ``authenticate``/``login`` session machinery; business rules stay in
the backend modules and services.
"""

import time
from decimal import Decimal

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import connection, transaction
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_http_methods, require_POST

from web.parsing import text
from web.session import SESSION_ACTIVITY_KEY, SESSION_LOCKED_KEY
from web.workspace import (
    _membership_for,
    base_context,
    error_message,
    permission_required,
)

GENERIC_LOGIN_ERROR = "The username or password is incorrect."
EMPTY_LOGIN_ERROR = "Enter your username and password."
GENERIC_UNLOCK_ERROR = "The password is incorrect."
EMPTY_UNLOCK_ERROR = "Enter your password to unlock."

# Dev-only hint mirroring the demo seed command defaults; rendered only when
# DEBUG is on and DOKU_DEMO_HINT_ENABLED is not switched off.
DEMO_USERNAME = "owner"
DEMO_PASSWORD = "doku-demo-2026"


def _backend_status() -> tuple[str, str]:
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except Exception:  # noqa: BLE001 - status is presentational only
        return "unavailable", "Local backend unavailable — check that Doku is running."
    return "connected", "Local backend connected"


def _safe_next_url(request, fallback: str) -> str:
    """Return a safe local ``next`` target, or the fallback."""
    candidate = request.POST.get("next") or request.GET.get("next") or ""
    candidate = candidate.strip()
    if (
        candidate
        and candidate != reverse("web:login")
        and url_has_allowed_host_and_scheme(
            candidate,
            allowed_hosts={request.get_host()},
            require_https=request.is_secure(),
        )
    ):
        return candidate
    return fallback


def _safe_lock_next(request, fallback: str) -> str:
    """Return a safe local application target for post-unlock redirects."""
    candidate = request.POST.get("next") or request.GET.get("next") or ""
    candidate = candidate.strip()
    if (
        candidate.startswith("/app/")
        and url_has_allowed_host_and_scheme(
            candidate,
            allowed_hosts={request.get_host()},
            require_https=request.is_secure(),
        )
    ):
        return candidate
    return fallback


@require_http_methods(["GET", "POST"])
def lock_view(request):
    """AUTH-02 session lock screen: re-authenticate to resume the session."""
    if not request.user.is_authenticated:
        return redirect("web:login")

    if not request.session.get(SESSION_LOCKED_KEY, False):
        return redirect(_safe_next_url(request, reverse("web:app")))

    membership = _membership_for(request)
    next_url = _safe_lock_next(request, reverse("web:app"))
    context = {
        "business": membership.business if membership else None,
        "user_display_name": request.user.display_name or request.user.get_username(),
        "error": "",
        "next": next_url,
    }

    if request.method == "POST":
        password = request.POST.get("password") or ""
        if not password:
            context["error"] = EMPTY_UNLOCK_ERROR
        else:
            user = authenticate(
                request,
                username=request.user.get_username(),
                password=password,
            )
            if user is None or not user.is_active:
                context["error"] = GENERIC_UNLOCK_ERROR
            else:
                login(request, user)
                request.session[SESSION_LOCKED_KEY] = False
                request.session[SESSION_ACTIVITY_KEY] = time.time()
                messages.success(request, "Session unlocked.")
                return redirect(next_url)
        return render(request, "web/lock.html", context)

    return render(request, "web/lock.html", context)


@require_POST
def lock_keepalive(request):
    """Refresh the idle timer while the user is active in the browser."""
    if not request.user.is_authenticated:
        return HttpResponse(status=401)
    if request.session.get(SESSION_LOCKED_KEY, False):
        return HttpResponse(status=409)
    request.session[SESSION_ACTIVITY_KEY] = time.time()
    return HttpResponse(status=204)


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        if request.session.get(SESSION_LOCKED_KEY, False):
            return redirect("web:lock")
        return redirect("web:app")

    backend_status, backend_status_text = _backend_status()
    context = {
        "username": "",
        "error": "",
        "next": _safe_next_url(request, ""),
        "show_demo_hint": bool(settings.DEBUG and getattr(settings, "DOKU_DEMO_HINT_ENABLED", False)),
        "demo_username": DEMO_USERNAME,
        "demo_password": DEMO_PASSWORD,
        "backend_status": backend_status,
        "backend_status_text": backend_status_text,
    }

    if request.method == "POST":
        username = (request.POST.get("username") or "").strip()
        password = request.POST.get("password") or ""
        context["username"] = username

        if not username or not password:
            context["error"] = EMPTY_LOGIN_ERROR
        else:
            user = authenticate(request, username=username, password=password)
            if user is None or not user.is_active:
                # One message for unknown user, wrong password and inactive
                # account: never reveal whether the username exists.
                context["error"] = GENERIC_LOGIN_ERROR
            else:
                login(request, user)
                return redirect(_safe_next_url(request, reverse("web:app")))
        return render(request, "web/login.html", context)

    return render(request, "web/login.html", context)


@login_required
def app_home(request):
    """Command Centre: the authenticated landing and business dashboard."""
    from modules.administration.selectors import tasks_for_business
    from modules.finance.selectors import finance_overview, list_expenses
    from modules.inventory.selectors import adjustments_for, low_stock_products
    from modules.notifications.selectors import notifications_for_user
    from modules.orders.selectors import orders_for
    from modules.printing.selectors import job_board_summary
    from modules.sales.selectors import sales_summary_for
    from web.workspace import Workspace, _membership_for

    membership = _membership_for(request)
    context = base_context(request, "Command Centre", "dashboard")
    if membership is None:
        return render(request, "web/app.html", context)

    request.workspace = Workspace(request, membership)
    workspace = request.workspace
    business = workspace.business
    today = timezone.localdate()

    sales_today = sales_summary_for(business, start_date=today, end_date=today)
    today_sales = sales_today["grand_total"] or Decimal("0")
    today_sale_count = sales_today["sale_count"] or 0

    posted = {"posted", "approved", "submitted"}
    today_expenses = sum(
        (
            expense.amount
            for expense in list_expenses(business.pk)
            if expense.expense_date == today and expense.status in posted
        ),
        Decimal("0"),
    )

    orders = list(orders_for(business))
    active_orders = [order for order in orders if order.order_status not in {"Fulfilled", "Cancelled"}]
    pending_work = sum(1 for order in active_orders if order.order_status in {"Draft", "Confirmed"})
    completed_orders = sum(1 for order in orders if order.order_status == "Fulfilled")

    board = job_board_summary(business)
    active_jobs = sum(count for status, count in board.items() if status not in {"Completed", "Cancelled"})
    completed_jobs = sum(count for status, count in board.items() if status == "Completed")
    # Keep the dashboard's "completed work" figure meaningful across both
    # orders and printing jobs.
    completed_work = completed_orders + completed_jobs

    context.update(
        base_context(request, "Command Centre", "dashboard"),
        today=today,
        today_sales=today_sales,
        today_sale_count=today_sale_count,
        today_expenses=today_expenses,
        overview=finance_overview(business),
        active_orders=len(active_orders),
        pending_work=pending_work,
        completed_work=completed_work,
        active_jobs=active_jobs,
        completed_jobs=completed_jobs,
        job_board=board,
        low_stock=list(low_stock_products(business)),
        recent_adjustments=list(adjustments_for(business)[:3]),
        notifications=list(notifications_for_user(business.pk, request.user)[:5]),
        open_tasks=list(tasks_for_business(business.pk, status="open")[:5]),
    )
    return render(request, "web/app.html", context)


@login_required
def setup(request):
    """Create the first business workspace for a signed-in user without one."""
    if _membership_for(request) is not None:
        return redirect("web:app")
    error = ""
    if request.method == "POST":
        try:
            from modules.identity.services import add_membership, ensure_system_roles
            from modules.organisation.services import create_branch, create_business

            name = text(request.POST, "name", required=True, label="a business name")
            with transaction.atomic():
                business = create_business(
                    name=name,
                    business_profile="stationery_printing",
                    trading_name=text(request.POST, "trading_name"),
                    registration_number=text(request.POST, "registration_number"),
                    phone=text(request.POST, "phone"),
                    email=text(request.POST, "email"),
                    address=text(request.POST, "address"),
                )
                create_branch(
                    business=business,
                    branch_code="MAIN",
                    name="Main Branch",
                    is_primary=True,
                )
                ensure_system_roles()
                add_membership(
                    user=request.user,
                    business=business,
                    role_names=["Business Owner"],
                    assigned_by=request.user,
                )
            messages.success(request, f"{business.name} is ready.")
            return redirect("web:app")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    context = base_context(request, "Set up your business", "setup")
    context.update(form=request.POST if request.method == "POST" else {}, error=error)
    return render(request, "web/setup.html", context)


@require_POST
def logout_view(request):
    logout(request)
    return redirect("web:login")


@require_POST
@permission_required("administration.update")
def task_complete(request, pk):
    from modules.administration.selectors import get_task
    from modules.administration.services import complete_task

    try:
        task = get_task(request.workspace.business.pk, pk)
        if task is None:
            raise ValueError
        complete_task(task, actor=request.user)
        messages.success(request, "Task marked as complete.")
    except Exception as exc:  # noqa: BLE001 - surface plain-language message
        messages.error(request, str(exc) or "The task could not be completed.")
    return redirect("web:app")
