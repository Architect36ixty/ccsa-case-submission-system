from rest_framework import serializers
from apps.documents.models import Document

class DocumentSerializer(serializers.ModelSerializer):
    uploaded_by_name = serializers.CharField(source='uploaded_by.get_full_name', read_only=True)
    document_type_display = serializers.CharField(source='get_document_type_display', read_only=True)
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Document
        fields = ['id', 'case', 'uploaded_by', 'uploaded_by_name', 'file', 'file_url',
                  'original_filename', 'document_type', 'document_type_display', 
                  'description', 'file_size', 'mime_type', 'is_confidential', 
                  'is_evidence', 'version', 'uploaded_at', 'updated_at']
        read_only_fields = ['id', 'uploaded_at', 'updated_at', 'version']

    def get_file_url(self, obj):
        if obj.file:
            return obj.file.url
        return None


class DocumentUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ['case', 'document_type', 'description', 'file', 'is_confidential', 'is_evidence']

    def validate_file(self, value):
        # Validate file size (50MB max)
        if value.size > 50 * 1024 * 1024:
            raise serializers.ValidationError('File size cannot exceed 50MB')
        
        # Validate file type
        allowed_types = [
            'application/pdf',
            'application/msword',
            'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            'application/vnd.ms-excel',
            'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            'image/jpeg',
            'image/png',
            'text/plain'
        ]
        
        if value.content_type not in allowed_types:
            raise serializers.ValidationError(f'File type {value.content_type} is not allowed')
        
        return value
