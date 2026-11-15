"""Document services: validate, checksum and store uploads.

File bytes live on the filesystem under ``STORAGE_ROOT``; the database holds
metadata only. Uploads are written before their rows inside one transaction and
removed again if row creation fails.
"""

import hashlib
import uuid
from datetime import date
from pathlib import Path

from django.conf import settings
from django.db import transaction

from doku_platform.api.exceptions import DokuAPIError, ErrorCode, ImmutableRecord
from modules.documents.models import Document, FileReference

_READ_CHUNK = 1024 * 1024


def _business_id(business):
    return getattr(business, "id", business)


def _storage_root() -> Path:
    root = getattr(settings, "STORAGE_ROOT", None) or getattr(settings, "MEDIA_ROOT", None)
    if not root:
        raise DokuAPIError(
            "File storage is not configured.",
            code=ErrorCode.FILE_REJECTED,
            status_code=400,
        )
    return Path(root)


def _safe_extension(filename: str) -> str:
    suffix = Path(filename or "").suffix.lower()
    if 1 < len(suffix) <= 11 and suffix[1:].isalnum():
        return suffix
    return ""


def _read_upload(uploaded_file) -> bytes:
    data = uploaded_file.read()
    if isinstance(data, str):  # defensive: text-mode streams
        data = data.encode("utf-8")
    return data


def file_path(storage_key: str) -> Path:
    """Resolve a storage key to an on-disk path, refusing traversal."""
    root = _storage_root().resolve()
    candidate = (root / storage_key).resolve()
    if root != candidate and root not in candidate.parents:
        raise DokuAPIError(
            "The requested file is not available.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
        )
    return candidate


def document_file_path(document: Document) -> Path:
    path = file_path(document.file_reference.storage_key)
    if not path.is_file():
        raise DokuAPIError(
            "The requested file is not available.",
            code=ErrorCode.NOT_FOUND,
            status_code=404,
        )
    return path


@transaction.atomic
def store_document(
    *,
    business,
    uploaded_file,
    document_type,
    title,
    actor,
    related_entity_type="",
    related_entity_id=None,
) -> Document:
    """Persist an uploaded file and its metadata.

    Raises ``DokuAPIError`` code ``FILE_REJECTED`` (400) when the file exceeds
    ``DOKU_MAX_UPLOAD_BYTES`` or is empty.
    """
    max_bytes = getattr(settings, "DOKU_MAX_UPLOAD_BYTES", 0) or 0
    declared_size = getattr(uploaded_file, "size", None)
    if max_bytes and declared_size is not None and declared_size > max_bytes:
        raise DokuAPIError(
            "The file exceeds the maximum upload size.",
            code=ErrorCode.FILE_REJECTED,
            status_code=400,
            details={"max_bytes": max_bytes, "size": declared_size},
        )

    data = _read_upload(uploaded_file)
    if not data:
        raise DokuAPIError(
            "The uploaded file is empty.",
            code=ErrorCode.FILE_REJECTED,
            status_code=400,
        )
    if max_bytes and len(data) > max_bytes:
        raise DokuAPIError(
            "The file exceeds the maximum upload size.",
            code=ErrorCode.FILE_REJECTED,
            status_code=400,
            details={"max_bytes": max_bytes, "size": len(data)},
        )

    business_id = _business_id(business)
    original_filename = Path(getattr(uploaded_file, "name", "") or "upload").name[:255]
    stored_filename = f"{uuid.uuid4().hex}{_safe_extension(original_filename)}"
    today = date.today()
    storage_key = f"{business_id}/{today:%Y}/{today:%m}/{stored_filename}"

    path = file_path(storage_key)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

    try:
        reference = FileReference.objects.create(
            business_id=business_id,
            original_filename=original_filename or stored_filename,
            stored_filename=stored_filename,
            storage_key=storage_key,
            mime_type=(getattr(uploaded_file, "content_type", "") or "")[:128],
            file_size=len(data),
            checksum=hashlib.sha256(data).hexdigest(),
            uploaded_by=actor,
        )
        return Document.objects.create(
            business_id=business_id,
            document_type=document_type,
            title=(title or original_filename or stored_filename)[:255],
            file_reference=reference,
            related_entity_type=related_entity_type or "",
            related_entity_id=related_entity_id,
            created_by=actor,
        )
    except Exception:
        path.unlink(missing_ok=True)
        raise


@transaction.atomic
def delete_document(document: Document, actor=None) -> None:
    """Remove a document and its file, unless audit records reference it."""
    from modules.audit.models import AuditEvent

    if AuditEvent.objects.filter(
        entity_type__in=("document", "documents"), entity_id=document.id
    ).exists():
        raise ImmutableRecord(
            message="Documents referenced by audit records cannot be deleted."
        )

    reference = document.file_reference
    try:
        path = file_path(reference.storage_key)
    except DokuAPIError:
        path = None

    document.delete()
    reference.delete()

    if path is not None:
        transaction.on_commit(lambda: path.unlink(missing_ok=True))
