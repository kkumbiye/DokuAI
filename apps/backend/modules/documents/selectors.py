"""Read-side queries for documents."""

from modules.documents.models import Document


def documents_for_business(
    business_id, *, document_type=None, related_entity_type=None, related_entity_id=None
):
    queryset = Document.objects.filter(business_id=business_id).select_related(
        "file_reference", "created_by"
    )
    if document_type:
        queryset = queryset.filter(document_type=document_type)
    if related_entity_type:
        queryset = queryset.filter(related_entity_type=related_entity_type)
    if related_entity_id:
        queryset = queryset.filter(related_entity_id=related_entity_id)
    return queryset.order_by("-created_at")


def get_document(business_id, document_id):
    return Document.objects.filter(business_id=business_id, pk=document_id).first()
