"""Printing module tests."""

from decimal import Decimal

import pytest

from modules.identity.services import bootstrap_business


def _seed(business, owner):
    from modules.customers.models import Customer
    from modules.organisation.models import Branch

    branch = Branch.objects.create(
        business=business, branch_code="B1", name="Branch 1", is_primary=True
    )
    customer = Customer.objects.create(
        business=business,
        customer_type="Organisation",
        organisation_name="PNG Print Works",
    )
    return branch, customer


def _job(business, branch, owner, customer, **spec):
    from modules.printing.services import create_job

    specification = {
        "document_type": "Business Cards",
        "paper_size": "A4",
        "colour_mode": "Colour",
        "orientation": "Portrait",
        "page_count": 4,
        "copies": 100,
    }
    specification.update(spec)
    return create_job(
        business=business,
        branch=branch,
        received_by=owner,
        job_title="500 business cards",
        customer=customer,
        specification=specification,
    )


@pytest.mark.django_db
def test_create_job_with_specification():
    business, _, owner = bootstrap_business(
        business_name="PrintCo", owner_username="pr_owner", owner_password="pw"
    )
    branch, customer = _seed(business, owner)
    from modules.printing.models import JobStatus

    job = _job(business, branch, owner, customer)
    assert job.job_number.startswith("JOB-")
    assert job.job_status == JobStatus.RECEIVED
    assert job.specification.document_type == "Business Cards"
    assert job.specification.copies == 100
    assert job.customer == customer


@pytest.mark.django_db
def test_invalid_transition_rejected():
    business, _, owner = bootstrap_business(
        business_name="BadPrintCo", owner_username="bp_owner", owner_password="pw"
    )
    branch, customer = _seed(business, owner)
    from doku_platform.api.exceptions import ConflictingState
    from modules.printing.services import transition_job

    job = _job(business, branch, owner, customer)
    with pytest.raises(ConflictingState):
        transition_job(job, "In Production", actor=owner)


@pytest.mark.django_db
def test_full_ten_state_lifecycle():
    business, _, owner = bootstrap_business(
        business_name="LifePrintCo", owner_username="lp_owner", owner_password="pw"
    )
    branch, customer = _seed(business, owner)
    from modules.printing.models import JobStatus
    from modules.printing.services import (
        approve_quotation,
        assign_job,
        complete_job,
        create_quotation,
        transition_job,
    )

    job = _job(business, branch, owner, customer)
    quotation = create_quotation(
        job, subtotal=Decimal("450.00"), tax=Decimal("45.00"), actor=owner
    )
    assert quotation.quotation_number.startswith("QUO-")
    assert quotation.total == Decimal("495.00")
    job.refresh_from_db()
    assert job.job_status == JobStatus.AWAITING_APPROVAL
    approve_quotation(quotation, actor=owner)
    job.refresh_from_db()
    assert job.job_status == JobStatus.CONFIRMED
    job = transition_job(job, "Queued", actor=owner)
    job = assign_job(job, technician=owner, actor=owner)
    assert job.assigned_to == owner
    job = transition_job(job, "In Production", actor=owner)
    assert job.production_records.count() == 1
    job = transition_job(job, "Quality Check", actor=owner)
    job = transition_job(job, "Ready for Collection", actor=owner)
    job = complete_job(job, actor=owner)
    assert job.job_status == JobStatus.COMPLETED
    assert job.completed_at is not None
    assert job.production_records.count() == 2


@pytest.mark.django_db
def test_quality_check_failed_reopens_production():
    business, _, owner = bootstrap_business(
        business_name="QCco", owner_username="q_owner", owner_password="pw"
    )
    branch, customer = _seed(business, owner)
    from modules.printing.models import JobStatus
    from modules.printing.services import (
        add_quality_check,
        approve_quotation,
        create_quotation,
        transition_job,
    )

    job = _job(business, branch, owner, customer)
    quotation = create_quotation(
        job, subtotal=Decimal("100.00"), tax=Decimal("10.00"), actor=owner
    )
    approve_quotation(quotation, actor=owner)
    transition_job(job, "Queued", actor=owner)
    transition_job(job, "In Production", actor=owner)
    transition_job(job, "Quality Check", actor=owner)
    check = add_quality_check(job, actor=owner, result="Failed", comments="misaligned")
    assert check.result == "Failed"
    job.refresh_from_db()
    assert job.job_status == JobStatus.IN_PRODUCTION


@pytest.mark.django_db
def test_attach_file():
    business, _, owner = bootstrap_business(
        business_name="FilePrintCo", owner_username="f_owner", owner_password="pw"
    )
    branch, customer = _seed(business, owner)
    from modules.documents.models import FileReference
    from modules.printing.services import attach_file

    file_ref = FileReference.objects.create(
        business=business,
        original_filename="artwork.pdf",
        stored_filename="artwork-001.pdf",
        storage_key="2026/artwork-001.pdf",
        mime_type="application/pdf",
        file_size=2048,
        checksum="0" * 64,
        uploaded_by=owner,
    )
    job = _job(business, branch, owner, customer)
    job_file = attach_file(
        job, file_reference=file_ref, actor=owner, file_role="Artwork"
    )
    assert job_file.file_role == "Artwork"
    assert job.job_files.count() == 1
