"""Identity service regression tests.

Covers the system-role lookup used by ``add_membership``: system role
templates live with ``business`` set to NULL, which must match correctly in
SQL alongside business-scoped roles.
"""

import pytest

from modules.identity import services
from modules.identity.models import Role, User, UserRoleAssignment
from modules.identity.permissions_catalogue import SYSTEM_ROLE_TEMPLATES
from modules.organisation.models import Business

pytestmark = pytest.mark.django_db


@pytest.fixture
def business():
    return Business.objects.create(name="Kumul Stationery & Printing")


@pytest.fixture
def user():
    return User.objects.create_user(username="cashier", email="cashier@example.com", password="secret-pass-123")


def test_ensure_system_roles_creates_shared_templates():
    roles = services.ensure_system_roles()

    assert set(roles) == set(SYSTEM_ROLE_TEMPLATES)
    for name, role in roles.items():
        assert role.name == name
        assert role.business_id is None
        assert role.is_system_role is True
        assert role.status == "active"


def test_add_membership_assigns_system_role_template(business, user):
    services.ensure_system_roles()

    membership = services.add_membership(user=user, business=business, role_names=["Business Owner"])

    assignment = UserRoleAssignment.objects.get(business_membership=membership)
    assert assignment.role.name == "Business Owner"
    assert assignment.role.business_id is None
    assert assignment.role.is_system_role is True
    assert assignment.status == "active"
    assert assignment.assigned_by_id == user.pk


def test_add_membership_assigns_several_system_roles(business, user):
    services.ensure_system_roles()

    membership = services.add_membership(
        user=user, business=business, role_names=["Cashier", "Stock Controller"]
    )

    names = set(
        UserRoleAssignment.objects.filter(business_membership=membership).values_list("role__name", flat=True)
    )
    assert names == {"Cashier", "Stock Controller"}


def test_add_membership_prefers_business_role_over_system_role(business, user):
    services.ensure_system_roles()
    custom = Role.objects.create(business=business, name="Cashier", is_system_role=False)

    membership = services.add_membership(user=user, business=business, role_names=["Cashier"])

    assignment = UserRoleAssignment.objects.get(business_membership=membership)
    assert assignment.role_id == custom.pk


def test_add_membership_ignores_unknown_roles(business, user):
    services.ensure_system_roles()

    membership = services.add_membership(user=user, business=business, role_names=["No Such Role"])

    assert not UserRoleAssignment.objects.filter(business_membership=membership).exists()
