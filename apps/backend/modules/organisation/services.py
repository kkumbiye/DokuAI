"""Organisation domain services. All mutations go through here."""

from django.db import transaction

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from modules.organisation.models import Branch, Business, Department, LegalEntity


@transaction.atomic
def create_business(*, name, business_profile="stationery_printing", **fields):
    business = Business.objects.create(
        name=name, business_profile=business_profile, **fields
    )
    return business


@transaction.atomic
def update_business(business, **fields):
    for key, value in fields.items():
        setattr(business, key, value)
    business.save()
    return business


@transaction.atomic
def create_branch(*, business, branch_code, name, **fields):
    if Branch.objects.filter(business=business, branch_code=branch_code).exists():
        raise DokuAPIError(
            "A branch with this code already exists.",
            code=ErrorCode.DUPLICATE_REFERENCE,
            status_code=409,
            details={"branch_code": branch_code},
        )
    return Branch.objects.create(
        business=business, branch_code=branch_code, name=name, **fields
    )


@transaction.atomic
def update_branch(branch, **fields):
    for key, value in fields.items():
        setattr(branch, key, value)
    branch.save()
    return branch


@transaction.atomic
def create_department(*, business, name, **fields):
    return Department.objects.create(business=business, name=name, **fields)


@transaction.atomic
def update_department(department, **fields):
    for key, value in fields.items():
        setattr(department, key, value)
    department.save()
    return department


@transaction.atomic
def create_legal_entity(*, business, name, **fields):
    return LegalEntity.objects.create(business=business, name=name, **fields)
