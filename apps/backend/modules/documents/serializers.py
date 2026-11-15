"""Document API serializers."""

from rest_framework import serializers

from modules.documents.models import Document, FileReference


class FileReferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = FileReference
        fields = [
            "id",
            "original_filename",
            "mime_type",
            "file_size",
            "checksum",
            "status",
            "created_at",
        ]
        read_only_fields = fields


class DocumentSerializer(serializers.ModelSerializer):
    file = FileReferenceSerializer(source="file_reference", read_only=True)
    created_by_name = serializers.CharField(
        source="created_by.display_name", read_only=True, default=None
    )

    class Meta:
        model = Document
        fields = [
            "id",
            "business",
            "document_type",
            "title",
            "file",
            "related_entity_type",
            "related_entity_id",
            "created_by",
            "created_by_name",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class DocumentUploadSerializer(serializers.Serializer):
    file = serializers.FileField()
    document_type = serializers.ChoiceField(choices=Document.Type.choices)
    title = serializers.CharField(max_length=255, required=False, allow_blank=True)
    related_entity_type = serializers.CharField(
        max_length=64, required=False, allow_blank=True, default=""
    )
    related_entity_id = serializers.UUIDField(required=False, allow_null=True)
