"""Identity domain services: users, memberships, roles, permissions."""

from django.db import transaction

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from modules.identity.models import (
    BusinessMembership,
    Permission,
    Role,
    RolePermission,
    User,
    UserRoleAssignment,
)
from modules.identity.permissions_catalogue import (
    PERMISSION_CATALOGUE,
    SYSTEM_ROLE_TEMPLATES,
    resolve_template_codes,
)
from modules.organisation.models import Business


@transaction.atomic
def ensure_permission_catalogue() -> dict[str, Permission]:
    """Create or refresh every permission in the catalogue. Idempotent."""
    created: dict[str, Permission] = {}
    for module, actions in PERMISSION_CATALOGUE.items():
        for action, name in actions:
            code = f"{module}.{action}"
            permission, _ = Permission.objects.update_or_create(
                code=code,
                defaults={"name": name, "module": module},
            )
            created[code] = permission
    return created


@transaction.atomic
def ensure_system_roles() -> dict[str, Role]:
    """Create the shared system roles and their permission sets. Idempotent."""
    permissions = ensure_permission_catalogue()
    roles: dict[str, Role] = {}
    for role_name in SYSTEM_ROLE_TEMPLATES:
        role, _ = Role.objects.update_or_create(
            business=None,
            name=role_name,
            defaults={
                "is_system_role": True,
                "status": "active",
                "description": f"System role: {role_name}",
            },
        )
        codes = resolve_template_codes(role_name)
        wanted = {permissions[code].id for code in codes if code in permissions}
        RolePermission.objects.filter(role=role).exclude(permission_id__in=wanted).delete()
        existing = set(
            RolePermission.objects.filter(role=role).values_list("permission_id", flat=True)
        )
        RolePermission.objects.bulk_create(
            [RolePermission(role=role, permission_id=pid) for pid in wanted - existing],
            ignore_conflicts=True,
        )
        roles[role_name] = role
    return roles


@transaction.atomic
def create_user(*, username, email=None, password=None, business=None, **fields):
    if User.objects.filter(username=username).exists():
        raise DokuAPIError(
            "That username is already taken.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"username": username},
        )
    email = email or f"{username}@doku.local"
    if User.objects.filter(email=email).exists():
        raise DokuAPIError(
            "That email address is already registered.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"email": email},
        )
    user = User(username=username, email=email, **fields)
    if password:
        user.set_password(password)
    else:
        user.set_unusable_password()
    user.save()
    if business is not None:
        add_membership(user=user, business=business)
    return user


@transaction.atomic
def add_membership(*, user, business, role_names=None, assigned_by=None) -> BusinessMembership:
    membership, _ = BusinessMembership.objects.get_or_create(
        business=business, user=user, defaults={"status": "active"}
    )
    if role_names:
        for role_name in role_names:
            # Business-scoped roles override shared system templates, whose
            # ``business`` is NULL (a NULL never matches ``IN`` in SQL).
            role = Role.objects.filter(business=business, name=role_name).first()
            if role is None:
                role = Role.objects.filter(business__isnull=True, name=role_name).first()
            if role is None:
                continue
            UserRoleAssignment.objects.get_or_create(
                business_membership=membership,
                role=role,
                branch=None,
                defaults={"assigned_by": assigned_by or user, "status": "active"},
            )
    return membership


@transaction.atomic
def set_role_permissions(*, role: Role, permission_codes) -> Role:
    permissions = Permission.objects.filter(code__in=list(permission_codes))
    found = {p.code for p in permissions}
    missing = set(permission_codes) - found
    if missing:
        raise DokuAPIError(
            "Unknown permission codes.",
            code=ErrorCode.VALIDATION_ERROR,
            status_code=400,
            details={"permissions": sorted(missing)},
        )
    RolePermission.objects.filter(role=role).delete()
    RolePermission.objects.bulk_create(
        [RolePermission(role=role, permission=permission) for permission in permissions]
    )
    return role


@transaction.atomic
def create_role(*, business, name, description="", permission_codes=None) -> Role:
    if Role.objects.filter(business=business, name=name).exists():
        raise DokuAPIError(
            "A role with this name already exists.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"name": name},
        )
    role = Role.objects.create(
        business=business, name=name, description=description, is_system_role=False
    )
    if permission_codes:
        set_role_permissions(role=role, permission_codes=permission_codes)
    return role


@transaction.atomic
def update_user(user: User, **fields):
    password = fields.pop("password", None)
    for key, value in fields.items():
        setattr(user, key, value)
    if password:
        user.set_password(password)
    user.save()
    return user


@transaction.atomic
def bootstrap_business(*, business_name, owner_username, owner_password, owner_email=None, **fields):
    """Create a business, its first branch, the owner, and system roles.

    Used by first-run setup and by the demo seed.
    """
    from modules.organisation.services import create_branch

    ensure_system_roles()
    business = Business.objects.create(name=business_name, **fields)
    branch = create_branch(
        business=business, branch_code="MAIN", name="Main Branch", is_primary=True
    )
    owner = create_user(
        username=owner_username,
        email=owner_email or f"{owner_username}@doku.local",
        password=owner_password,
        first_name="Business",
        last_name="Owner",
        is_staff=True,
        is_superuser=True,
    )
    add_membership(user=owner, business=business, role_names=["Business Owner"], assigned_by=owner)
    return business, branch, owner
