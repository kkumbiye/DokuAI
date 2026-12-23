"""Web views for finance, cashbook, reports, administration and search."""

from decimal import Decimal

from django.contrib import messages
from django.http import FileResponse, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from modules.documents.models import Document
from web.parsing import InputError, decimal_value, optional_date, required_date, text
from web.workspace import (
    base_context,
    error_message,
    permission_required,
    render_screen,
    workspace_required,
)


def _period(request):
    today = timezone.localdate()
    start = optional_date(request.GET, "start", "start date") or today.replace(day=1)
    end = optional_date(request.GET, "end", "end date") or today
    return start, end


# ---------------------------------------------------------------------------
# Finance overview and expenses
# ---------------------------------------------------------------------------
@permission_required("finance.view")
def finance_overview_page(request):
    from modules.finance.selectors import (
        finance_overview,
        list_expenses,
        list_journals,
        profit_and_loss,
    )

    business = request.workspace.business
    start, end = _period(request)
    expenses = list(list_expenses(business.pk))
    pending = [e for e in expenses if e.status not in {"posted", "rejected", "reversed"}]
    return render_screen(
        request,
        "web/finance/overview.html",
        "Finance Overview",
        "finance",
        subtitle="Cash position, profitability and open financial work.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Finance Overview"},
        ],
        overview=finance_overview(business),
        pnl=profit_and_loss(business, start=start, end=end),
        start=start,
        end=end,
        journals=list(list_journals(business.pk))[:8],
        pending_expenses=pending[:8],
    )


@permission_required("finance.view")
def expenses(request):
    from modules.finance.selectors import list_expenses

    business = request.workspace.business
    status = (request.GET.get("status") or "").strip()
    rows = list(list_expenses(business.pk, status=status or None))
    unpaid_total = sum(
        (expense.amount for expense in list_expenses(business.pk, payment_status="unpaid")),
        Decimal("0"),
    )
    return render_screen(
        request,
        "web/finance/expenses.html",
        "Expenses",
        "expenses",
        subtitle="Recorded expenses, payment status and posting state.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Expenses"},
        ],
        expenses=rows,
        status=status,
        unpaid_total=unpaid_total,
    )


def _expense_accounts(business):
    from modules.finance.models import Account

    return list(Account.objects.filter(business=business, account_type="expense").order_by("account_code"))


@permission_required("finance.record_expense")
def expense_new(request):
    from modules.finance.services import (
        create_expense,
        pay_expense,
        submit_expense,
    )

    business = request.workspace.business
    accounts = _expense_accounts(business)
    error = ""
    if request.method == "POST":
        try:
            account_id = text(request.POST, "category_account", required=True, label="an expense account")
            account = next((a for a in accounts if str(a.pk) == account_id), None)
            if account is None:
                raise InputError("Choose a valid expense account.")
            expense = create_expense(
                business=business,
                branch=request.workspace.branch,
                category_account=account,
                description=text(request.POST, "description", required=True, label="a description"),
                amount=decimal_value(request.POST, "amount", label="amount", minimum=0, allow_zero=False),
                expense_date=required_date(request.POST, "expense_date", "expense date"),
                currency_code=request.workspace.currency,
                recorded_by=request.user,
                payment_reference=text(request.POST, "payment_reference"),
            )
            if request.POST.get("mark_paid") == "on":
                submit_expense(expense=expense, actor=request.user)
                pay_expense(
                    expense=expense,
                    actor=request.user,
                    payment_reference=text(request.POST, "payment_reference"),
                )
                messages.success(request, f"Expense {expense.expense_number} was recorded and paid.")
            else:
                messages.success(request, f"Expense {expense.expense_number} was saved as a draft.")
            return redirect("web:expenses")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
            # Re-read accounts in case of stale state; cheap and read-only.
            accounts = _expense_accounts(business)
    return render_screen(
        request,
        "web/finance/expense_form.html",
        "Record expense",
        "expenses",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Expenses", "url": reverse("web:expenses")},
            {"label": "Record expense"},
        ],
        accounts=accounts,
        form=request.POST if request.method == "POST" else {"expense_date": timezone.localdate()},
        error=error,
    )


@require_POST
@permission_required("finance.record_expense")
def expense_pay(request, pk):
    from modules.finance.selectors import list_expenses
    from modules.finance.services import pay_expense, submit_expense

    business = request.workspace.business
    try:
        expense = next((e for e in list_expenses(business.pk) if str(e.pk) == str(pk)), None)
        if expense is None:
            raise InputError("The expense could not be found.")
        if expense.status == "draft":
            submit_expense(expense=expense, actor=request.user)
            expense.refresh_from_db()
        pay_expense(
            expense=expense,
            actor=request.user,
            payment_reference=text(request.POST, "payment_reference", default=""),
        )
        messages.success(request, f"Expense {expense.expense_number} was paid.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:expenses")


# ---------------------------------------------------------------------------
# Receivables, payables, cashbook
# ---------------------------------------------------------------------------
@permission_required("finance.view")
def receivables(request):
    from modules.finance.selectors import list_receivables, receivables_summary

    business = request.workspace.business
    status = (request.GET.get("status") or "").strip()
    return render_screen(
        request,
        "web/finance/receivables.html",
        "Receivables",
        "receivables",
        subtitle="Outstanding customer balances by invoice.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Receivables"},
        ],
        summary=receivables_summary(business),
        receivables=list(list_receivables(business.pk, status=status or None)),
        status=status,
    )


@permission_required("finance.view")
def payables(request):
    from modules.finance.selectors import list_payables, payables_summary

    business = request.workspace.business
    status = (request.GET.get("status") or "").strip()
    return render_screen(
        request,
        "web/finance/payables.html",
        "Payables",
        "payables",
        subtitle="Amounts owed to suppliers.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Payables"},
        ],
        summary=payables_summary(business),
        payables=list(list_payables(business.pk, status=status or None)),
        status=status,
    )


@permission_required("payments.view")
def cashbook(request):
    from modules.payments.selectors import cash_sessions_for, payments_for

    business = request.workspace.business
    sessions = list(cash_sessions_for(business))
    open_sessions = [s for s in sessions if s.cash_session_status == "Open"]
    return render_screen(
        request,
        "web/finance/cashbook.html",
        "Cashbook",
        "cashbook",
        subtitle="Payments received and till sessions.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Cashbook"},
        ],
        payments=list(payments_for(business))[:50],
        sessions=sessions[:20],
        open_session=open_sessions[0] if open_sessions else None,
        branch=request.workspace.branch,
        today=timezone.localdate(),
    )


@require_POST
@permission_required("payments.create")
def cash_session_open(request):
    from modules.payments.services import open_cash_session

    workspace = request.workspace
    try:
        if workspace.branch is None:
            raise InputError("Your business needs a branch before a till session can be opened.")
        opening_float = decimal_value(request.POST, "opening_float", label="opening float", minimum=0)
        session = open_cash_session(
            business=workspace.business,
            branch=workspace.branch,
            opening_float=opening_float,
            opened_by=request.user,
        )
        messages.success(request, f"Till session {session.session_number} was opened.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:cashbook")


@require_POST
@permission_required("payments.create")
def cash_session_close(request, pk):
    from modules.payments.selectors import cash_sessions_for
    from modules.payments.services import close_cash_session

    business = request.workspace.business
    try:
        session = next((s for s in cash_sessions_for(business) if str(s.pk) == str(pk)), None)
        if session is None:
            raise InputError("The till session could not be found.")
        counted_cash = decimal_value(request.POST, "counted_cash", label="counted cash", minimum=0)
        close_cash_session(
            session=session,
            counted_cash=counted_cash,
            closed_by=request.user,
            notes=text(request.POST, "notes"),
        )
        messages.success(request, f"Till session {session.session_number} was closed.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:cashbook")


# ---------------------------------------------------------------------------
# Financial reports
# ---------------------------------------------------------------------------
REPORTS = {
    "profit-loss": "Profit and Loss",
    "trial-balance": "Trial Balance",
    "balance-sheet": "Balance Sheet",
    "cash-summary": "Cash Summary",
    "sales": "Daily Sales",
    "inventory": "Inventory Summary",
    "printing": "Printing Jobs",
}


@permission_required("finance.view_reports")
def finance_reports(request):
    return render_screen(
        request,
        "web/finance/reports.html",
        "Financial Reports",
        "finance_reports",
        subtitle="Statements derived from posted accounting records.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Financial Reports"},
        ],
        reports=[
            {"slug": slug, "title": title, "url": reverse("web:report_detail", args=[slug])}
            for slug, title in REPORTS.items()
        ],
    )


def _report_data(business, report, *, start, end, as_of):
    from modules.finance import selectors as finance_selectors
    from modules.reporting import selectors as reporting_selectors

    data: dict = {}
    if report == "profit-loss":
        data = finance_selectors.profit_and_loss(business, start=start, end=end)
    elif report == "trial-balance":
        data = finance_selectors.trial_balance(business, start=start, end=end)
    elif report == "balance-sheet":
        data = finance_selectors.balance_sheet(business, as_of=as_of)
    elif report == "cash-summary":
        data = finance_selectors.cash_summary(business, start=start, end=end)
    elif report == "sales":
        data = {"rows": reporting_selectors.daily_sales(business, start_date=start, end_date=end)}
    elif report == "inventory":
        data = reporting_selectors.inventory_summary(business)
    elif report == "printing":
        data = reporting_selectors.printing_jobs_report(business, start_date=start, end_date=end)
    return data


@permission_required("finance.view_reports")
def report_detail(request, report):
    if report not in REPORTS:
        return render_screen(
            request,
            "web/not_found.html",
            "Report not found",
            "finance_reports",
            http_status=404,
            back_url=reverse("web:finance_reports"),
        )
    business = request.workspace.business
    start, end = _period(request)
    as_of = optional_date(request.GET, "as_of", "as of date") or end
    data = _report_data(business, report, start=start, end=end, as_of=as_of)
    return render_screen(
        request,
        "web/finance/report.html",
        REPORTS[report],
        "finance_reports",
        subtitle="Reporting period shown with every statement.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Financial Reports", "url": reverse("web:finance_reports")},
            {"label": REPORTS[report]},
        ],
        report=report,
        report_title=REPORTS[report],
        data=data,
        start=start,
        end=end,
        as_of=as_of,
    )


@permission_required("finance.view_reports")
def report_export(request, report):
    from web.exports import report_csv

    if report not in REPORTS:
        return render_screen(
            request,
            "web/not_found.html",
            "Report not found",
            "finance_reports",
            http_status=404,
            back_url=reverse("web:finance_reports"),
        )
    business = request.workspace.business
    start, end = _period(request)
    as_of = optional_date(request.GET, "as_of", "as of date") or end
    data = _report_data(business, report, start=start, end=end, as_of=as_of)
    filename, csv_text = report_csv(report, data, start=start, end=end, as_of=as_of)
    response = HttpResponse(csv_text, content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    response["X-Content-Type-Options"] = "nosniff"
    return response


# ---------------------------------------------------------------------------
# Administration
# ---------------------------------------------------------------------------
@permission_required("users.view")
def users(request):
    from modules.identity.selectors import roles_for_business, users_for_business

    business = request.workspace.business
    return render_screen(
        request,
        "web/admin/users.html",
        "Users and Roles",
        "users",
        subtitle="People who can sign in to this business and the roles defined for it.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Users and Roles"},
        ],
        users=list(users_for_business(business.pk)),
        roles=list(roles_for_business(business.pk)),
    )


@permission_required("organisation.view")
def settings_page(request):
    from modules.organisation.selectors import list_branches
    from modules.organisation.services import update_business

    workspace = request.workspace
    business = workspace.business
    error = ""
    if request.method == "POST":
        if not workspace.can("organisation.manage"):
            return render(
                request,
                "web/forbidden.html",
                base_context(
                    request,
                    "Access restricted",
                    "settings",
                    [{"label": "Command Centre", "url": reverse("web:app")}],
                    subtitle="Your role does not include access to change business settings.",
                ),
                status=403,
            )
        try:
            name = text(request.POST, "name", required=True, label="a business name")
            update_business(
                business,
                name=name,
                trading_name=text(request.POST, "trading_name"),
                registration_number=text(request.POST, "registration_number"),
                phone=text(request.POST, "phone"),
                email=text(request.POST, "email"),
                address=text(request.POST, "address"),
            )
            messages.success(request, "Business settings were updated.")
            return redirect("web:settings")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/admin/settings.html",
        "Business Settings",
        "settings",
        subtitle="Business identity, contact details and branches.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Business Settings"},
        ],
        branches=list(list_branches(business.pk)),
        form=request.POST if request.method == "POST" else business,
        error=error,
    )


@permission_required("audit.view")
def audit(request):
    from modules.audit.selectors import list_events

    business = request.workspace.business
    return render_screen(
        request,
        "web/admin/audit.html",
        "Audit Activity",
        "audit",
        subtitle="Recorded business events, newest first.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Audit Activity"},
        ],
        events=list(list_events(business.pk)[:100]),
    )


# ---------------------------------------------------------------------------
# Documents, notifications and global search
# ---------------------------------------------------------------------------
@permission_required("documents.view")
def documents(request):
    from modules.documents.models import Document
    from modules.documents.selectors import documents_for_business

    business = request.workspace.business
    return render_screen(
        request,
        "web/documents/list.html",
        "Documents",
        "documents",
        subtitle="Files and records attached to the business.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Documents"},
        ],
        documents=list(documents_for_business(business.pk)),
        document_types=Document.Type.choices,
    )


@require_POST
@permission_required("documents.create")
def document_new(request):
    from modules.documents.services import store_document

    business = request.workspace.business
    try:
        title = text(request.POST, "title", required=True, label="a document title")
        document_type = text(request.POST, "document_type", required=True, label="a document type")
        if document_type not in Document.Type.values:
            raise InputError("Choose a valid document type.")
        uploaded = request.FILES.get("file")
        if uploaded is None:
            raise InputError("Choose a file to upload.")
        store_document(
            business=business,
            uploaded_file=uploaded,
            document_type=document_type,
            title=title,
            actor=request.user,
        )
        messages.success(request, f"Document {title} was uploaded.")
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:documents")


@permission_required("documents.view")
def document_download(request, pk):
    from modules.documents.selectors import get_document
    from modules.documents.services import document_file_path

    business = request.workspace.business
    document = get_document(business.pk, pk)
    if document is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Document not found",
            "documents",
            http_status=404,
            back_url=reverse("web:documents"),
        )
    try:
        path = document_file_path(document)
    except Exception:  # noqa: BLE001 - missing stored file
        return render_screen(
            request,
            "web/not_found.html",
            "Document file not found",
            "documents",
            http_status=404,
            back_url=reverse("web:documents"),
        )
    return FileResponse(
        open(path, "rb"),
        as_attachment=True,
        filename=document.file_reference.original_filename,
    )


@permission_required("notifications.view")
def notifications(request):
    from modules.notifications.selectors import notifications_for_user

    business = request.workspace.business
    return render_screen(
        request,
        "web/notifications.html",
        "Notifications",
        "",
        subtitle="Updates addressed to you and your business.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Notifications"},
        ],
        notifications=list(notifications_for_user(business.pk, request.user)),
    )


@require_POST
@permission_required("notifications.view")
def notification_read(request, pk):
    from modules.notifications.selectors import get_notification
    from modules.notifications.services import mark_read

    business = request.workspace.business
    try:
        notification = get_notification(business.pk, pk)
        if notification is None:
            raise InputError("The notification could not be found.")
        mark_read(notification)
    except Exception as exc:  # noqa: BLE001
        messages.error(request, error_message(exc))
    return redirect("web:notifications")


@require_POST
@permission_required("notifications.view")
def notifications_read_all(request):
    from modules.notifications.services import mark_all_read

    business = request.workspace.business
    mark_all_read(business, request.user)
    messages.success(request, "All notifications were marked as read.")
    return redirect("web:notifications")


@workspace_required
def search(request):
    from modules.customers.selectors import list_customers
    from modules.orders.selectors import orders_for
    from modules.printing.selectors import jobs_for
    from modules.products.selectors import list_products
    from modules.sales.selectors import sales_for
    from modules.suppliers.selectors import list_suppliers

    workspace = request.workspace
    business = workspace.business
    query = (request.GET.get("q") or "").strip()
    groups = []
    if query:
        if workspace.can("products.view"):
            groups.append(
                {
                    "label": "Products",
                    "results": [
                        {
                            "label": product.name,
                            "detail": product.sku,
                            "url": reverse("web:product_detail", args=[product.pk]),
                        }
                        for product in list_products(business.pk, search=query)[:5]
                    ],
                }
            )
        if workspace.can("customers.view"):
            groups.append(
                {
                    "label": "Customers",
                    "results": [
                        {
                            "label": customer.display_name,
                            "detail": customer.phone_number or "",
                            "url": reverse("web:customer_detail", args=[customer.pk]),
                        }
                        for customer in list_customers(business.pk, search=query)[:5]
                    ],
                }
            )
        if workspace.can("suppliers.view"):
            groups.append(
                {
                    "label": "Suppliers",
                    "results": [
                        {
                            "label": supplier.name,
                            "detail": supplier.phone_number or "",
                            "url": reverse("web:supplier_detail", args=[supplier.pk]),
                        }
                        for supplier in list_suppliers(business.pk, search=query)[:5]
                    ],
                }
            )
        if workspace.can("orders.view"):
            groups.append(
                {
                    "label": "Orders",
                    "results": [
                        {
                            "label": order.order_number,
                            "detail": f"{order.customer.display_name} · {order.order_status}",
                            "url": reverse("web:order_detail", args=[order.pk]),
                        }
                        for order in orders_for(business, search=query)[:5]
                    ],
                }
            )
        if workspace.can("printing.view"):
            groups.append(
                {
                    "label": "Printing jobs",
                    "results": [
                        {
                            "label": job.job_number,
                            "detail": f"{job.job_title} · {job.job_status}",
                            "url": reverse("web:printing_detail", args=[job.pk]),
                        }
                        for job in jobs_for(business, search=query)[:5]
                    ],
                }
            )
        if workspace.can("sales.view"):
            groups.append(
                {
                    "label": "Sales",
                    "results": [
                        {
                            "label": sale.sale_number,
                            "detail": (
                                f"{sale.customer.display_name if sale.customer else 'Walk-in'}"
                                f" · {sale.sale_status}"
                            ),
                            "url": reverse("web:sale_detail", args=[sale.pk]),
                        }
                        for sale in sales_for(business, search=query)[:5]
                    ],
                }
            )
    return render_screen(
        request,
        "web/search.html",
        "Search",
        "",
        subtitle="Results across products, people, orders, jobs and sales.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Search"},
        ],
        query=query,
        groups=groups,
    )
