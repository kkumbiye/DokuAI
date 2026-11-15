"""Document API views."""

from django.http import FileResponse
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from doku_platform.api.exceptions import DokuAPIError, ErrorCode
from doku_platform.api.views import DokuViewSet
from modules.documents import selectors, services
from modules.documents.models import Document
from modules.documents.serializers import DocumentSerializer, DocumentUploadSerializer


class DocumentViewSet(DokuViewSet):
    serializer_class = DocumentSerializer
    required_permission = "documents.view"
    permission_map = {
        "upload": "documents.create",
        "destroy": "documents.delete",
    }
    queryset = Document.objects.all()
    http_method_names = ["get", "post", "delete", "head", "options"]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        return selectors.documents_for_business(
            self.business,
            document_type=self.request.query_params.get("document_type"),
            related_entity_type=self.request.query_params.get("related_entity_type"),
            related_entity_id=self.request.query_params.get("related_entity_id"),
        )

    def create(self, request, *args, **kwargs):
        raise DokuAPIError(
            "Documents are created through the upload endpoint.",
            code=ErrorCode.METHOD_NOT_ALLOWED,
            status_code=405,
        )

    @action(
        detail=False,
        methods=["post"],
        parser_classes=[MultiPartParser, FormParser],
    )
    def upload(self, request):
        serializer = DocumentUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        document = services.store_document(
            business=self.business,
            uploaded_file=data["file"],
            document_type=data["document_type"],
            title=data.get("title") or data["file"].name,
            actor=request.user,
            related_entity_type=data.get("related_entity_type", ""),
            related_entity_id=data.get("related_entity_id"),
        )
        return Response(
            self.get_serializer(document).data, status=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=["get"])
    def download(self, request, pk=None):
        document = self.get_object()
        reference = document.file_reference
        path = services.document_file_path(document)
        return FileResponse(
            open(path, "rb"),
            content_type=reference.mime_type or "application/octet-stream",
            as_attachment=True,
            filename=reference.original_filename,
        )

    def destroy(self, request, *args, **kwargs):
        services.delete_document(self.get_object(), actor=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)
