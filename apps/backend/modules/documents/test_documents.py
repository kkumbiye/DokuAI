"""Document service tests: storage, checksum and size limits."""

import hashlib

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from modules.documents import selectors, services
from modules.identity.models import User
from modules.organisation.models import Business

pytestmark = pytest.mark.django_db


@pytest.fixture
def business():
    return Business.objects.create(name="Doku Stationery")


@pytest.fixture
def user():
    return User.objects.create_user(
        username="clerk", email="clerk@example.com", password="secret-pass-123"
    )


def test_store_document_writes_file_and_metadata(business, user, tmp_path):
    payload = b"doku receipt payload"
    upload = SimpleUploadedFile("Receipt #1.txt", payload, content_type="text/plain")

    with override_settings(STORAGE_ROOT=tmp_path):
        document = services.store_document(
            business=business,
            uploaded_file=upload,
            document_type="receipt",
            title="Receipt for sale",
            actor=user,
        )

        reference = document.file_reference
        stored = tmp_path / reference.storage_key

        assert document.business_id == business.id
        assert document.created_by_id == user.id
        assert reference.original_filename == "Receipt #1.txt"
        assert reference.mime_type == "text/plain"
        assert reference.file_size == len(payload)
        assert reference.checksum == hashlib.sha256(payload).hexdigest()
        assert reference.uploaded_by_id == user.id
        assert stored.is_file()
        assert stored.read_bytes() == payload


def test_store_document_rejects_oversized_file(business, user, tmp_path):
    upload = SimpleUploadedFile("big.txt", b"0123456789", content_type="text/plain")

    with override_settings(STORAGE_ROOT=tmp_path, DOKU_MAX_UPLOAD_BYTES=4):
        with pytest.raises(DokuAPIError) as error:
            services.store_document(
                business=business,
                uploaded_file=upload,
                document_type="other",
                title="Too big",
                actor=user,
            )

    assert error.value.api_code == ErrorCode.FILE_REJECTED
    assert not any(tmp_path.iterdir())


def test_delete_document_removes_row_and_file(
    business, user, tmp_path, django_capture_on_commit_callbacks
):
    upload = SimpleUploadedFile("job.pdf", b"%PDF-doku", content_type="application/pdf")

    with override_settings(STORAGE_ROOT=tmp_path):
        document = services.store_document(
            business=business,
            uploaded_file=upload,
            document_type="job_file",
            title="Job file",
            actor=user,
        )
        path = tmp_path / document.file_reference.storage_key
        assert path.is_file()

        with django_capture_on_commit_callbacks(execute=True):
            services.delete_document(document, actor=user)

        assert not path.exists()
        assert not selectors.get_document(business.id, document.id)
