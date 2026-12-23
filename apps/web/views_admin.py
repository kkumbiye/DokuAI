"""Web views for V1 administration: users, roles and local backups."""

from __future__ import annotations

from django.contrib import messages
from django.contrib.auth import logout
from django.http import FileResponse, Http404
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from web.parsing import InputError, text
from web.workspace import (
    base_context,
    error_message,
    permission_required,
    render_screen,
)


def _permission_groups():
    from modules.identity.selectors import list_permissions

    groups: dict[str, list] = {}
    for permission in list_permissions():
        groups.setdefault(permission.module, []).append(permission)
    return [{"module": module, "permissions": items} for module, items in groups.items()]


@permission_required("users.create")
def user_new(request):
    from modules.identity.selectors import roles_for_business
    from modules.identity.services import add_membership, create_user

    workspace = request.workspace
    business = workspace.business
    error = ""
    if request.method == "POST":
        try:
            username = text(request.POST, "username", required=True, label="a username").lower()
            if " " in username:
                raise InputError("Enter a username without spaces.")
            email = text(request.POST, "email", required=True, label="an email address")
            password = request.POST.get("password") or ""
            if len(password) < 8:
                raise InputError("Enter a password of at least 8 characters.")
            first_name = text(request.POST, "first_name")
            last_name = text(request.POST, "last_name")
            role_name = text(request.POST, "role", required=True, label="a role")
            role_names = [role.name for role in roles_for_business(business.pk)]
            if role_name not in role_names:
                raise InputError("Choose a valid role.")
            user = create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
            )
            add_membership(
                user=user,
                business=business,
                role_names=[role_name],
                assigned_by=request.user,
            )
            messages.success(request, f"{user.display_name} ({username}) was added with the {role_name} role.")
            return redirect("web:users")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/admin/user_form.html",
        "New user",
        "users",
        subtitle="Create a sign-in account and assign this business's role.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Users and Roles", "url": reverse("web:users")},
            {"label": "New user"},
        ],
        roles=list(roles_for_business(business.pk)),
        form=request.POST if request.method == "POST" else {},
        error=error,
    )


@permission_required("roles.view")
def roles(request):
    from modules.identity.selectors import roles_for_business

    workspace = request.workspace
    business = workspace.business
    rows = []
    for role in roles_for_business(business.pk):
        codes = list(role.role_permissions.values_list("permission__code", flat=True))
        rows.append({"role": role, "permission_count": len(codes), "custom": role.business_id == business.pk})
    return render_screen(
        request,
        "web/admin/roles.html",
        "Roles and permissions",
        "users",
        subtitle="Role templates shared by Doku and custom roles for this business.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Users and Roles", "url": reverse("web:users")},
            {"label": "Roles"},
        ],
        roles=rows,
        can_create=workspace.can("roles.create"),
    )


@permission_required("roles.create")
def role_new(request):
    workspace = request.workspace
    business = workspace.business
    error = ""
    if request.method == "POST":
        try:
            from modules.identity.services import create_role

            name = text(request.POST, "name", required=True, label="a role name")
            codes = request.POST.getlist("permissions")
            role = create_role(
                business=business,
                name=name,
                description=text(request.POST, "description"),
                permission_codes=codes,
            )
            messages.success(request, f"Role {role.name} was created.")
            return redirect("web:roles")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    return render_screen(
        request,
        "web/admin/role_form.html",
        "New role",
        "users",
        subtitle="Choose the permissions this role grants.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Users and Roles", "url": reverse("web:users")},
            {"label": "Roles", "url": reverse("web:roles")},
            {"label": "New role"},
        ],
        role=None,
        permission_groups=_permission_groups(),
        selected_codes=set(request.POST.getlist("permissions")) if request.method == "POST" else set(),
        form=request.POST if request.method == "POST" else {},
        error=error,
        can_edit=True,
    )


@permission_required("roles.view")
def role_edit(request, pk):
    from modules.identity.selectors import roles_for_business
    from modules.identity.services import set_role_permissions

    workspace = request.workspace
    business = workspace.business
    role = next((r for r in roles_for_business(business.pk) if str(r.pk) == str(pk)), None)
    if role is None:
        return render_screen(
            request,
            "web/not_found.html",
            "Role not found",
            "users",
            http_status=404,
            back_url=reverse("web:roles"),
        )
    custom = role.business_id == business.pk
    can_edit = custom and workspace.can("roles.manage_permissions")
    error = ""
    if request.method == "POST":
        if not can_edit:
            return render(
                request,
                "web/forbidden.html",
                base_context(
                    request,
                    "Access restricted",
                    "users",
                    [{"label": "Command Centre", "url": reverse("web:app")}],
                    subtitle="Your role does not include access to change role permissions.",
                ),
                status=403,
            )
        try:
            codes = request.POST.getlist("permissions")
            set_role_permissions(role=role, permission_codes=codes)
            messages.success(request, f"Permissions for {role.name} were updated.")
            return redirect("web:roles")
        except Exception as exc:  # noqa: BLE001
            error = error_message(exc)
    current_codes = set(role.role_permissions.values_list("permission__code", flat=True))
    return render_screen(
        request,
        "web/admin/role_form.html",
        role.name,
        "users",
        subtitle=("Edit this business role." if custom else "System role templates are shared and read-only."),
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Users and Roles", "url": reverse("web:users")},
            {"label": "Roles", "url": reverse("web:roles")},
            {"label": role.name},
        ],
        role=role,
        permission_groups=_permission_groups(),
        selected_codes=set(request.POST.getlist("permissions")) if request.method == "POST" else current_codes,
        form=request.POST if request.method == "POST" else {},
        custom=custom,
        can_edit=can_edit,
        error=error,
    )


# ---------------------------------------------------------------------------
# Local backups
# ---------------------------------------------------------------------------
@permission_required("organisation.manage")
def backups(request):
    from doku_platform.database.backups import BackupError, backup_dir, list_backups

    try:
        rows = list_backups()
        directory = str(backup_dir())
    except BackupError as exc:
        rows = []
        directory = ""
        messages.error(request, str(exc))
    return render_screen(
        request,
        "web/admin/backups.html",
        "Backup and Restore",
        "backups",
        subtitle="Local archives of the database and stored files.",
        breadcrumbs=[
            {"label": "Command Centre", "url": reverse("web:app")},
            {"label": "Backup and Restore"},
        ],
        backups=rows,
        backup_directory=directory,
    )


@require_POST
@permission_required("organisation.manage")
def backup_create(request):
    from doku_platform.database.backups import BackupError, create_backup

    try:
        result = create_backup(
            note=text(request.POST, "note"),
            created_by=request.user.get_username(),
        )
        messages.success(request, f"Backup {result['name']} was created ({result['size_bytes']} bytes).")
    except BackupError as exc:
        messages.error(request, str(exc))
    return redirect("web:backups")


@permission_required("organisation.manage")
def backup_download(request, name):
    from doku_platform.database.backups import BackupError, backup_path

    try:
        path = backup_path(name)
    except BackupError as exc:
        raise Http404(str(exc)) from exc
    return FileResponse(open(path, "rb"), as_attachment=True, filename=path.name)


@require_POST
@permission_required("organisation.manage")
def backup_restore(request, name):
    from doku_platform.database.backups import BackupError, restore_backup

    password = request.POST.get("password") or ""
    confirm = (request.POST.get("confirm") or "").strip()
    if not request.user.check_password(password):
        messages.error(request, "The password is incorrect.")
        return redirect("web:backups")
    if confirm != "RESTORE":
        messages.error(request, "Type RESTORE to confirm restoring this backup.")
        return redirect("web:backups")
    try:
        result = restore_backup(name)
    except BackupError as exc:
        messages.error(request, str(exc))
        return redirect("web:backups")
    logout(request)
    return redirect(f"{reverse('web:login')}?restored=1&safety={result.get('safety_backup') or ''}")
