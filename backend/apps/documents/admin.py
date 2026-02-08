from django.contrib import admin
from apps.documents.models import Document, DocumentVersion, DocumentAccessLog

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ['original_filename', 'case', 'document_type', 'uploaded_by', 'uploaded_at', 'is_confidential']
    list_filter = ['document_type', 'is_confidential', 'is_evidence', 'uploaded_at']
    search_fields = ['original_filename', 'description', 'case__case_number']
    ordering = ['-uploaded_at']
    date_hierarchy = 'uploaded_at'


@admin.register(DocumentVersion)
class DocumentVersionAdmin(admin.ModelAdmin):
    list_display = ['document', 'version_number', 'uploaded_by', 'uploaded_at']
    list_filter = ['version_number', 'uploaded_at']
    ordering = ['-uploaded_at']


@admin.register(DocumentAccessLog)
class DocumentAccessLogAdmin(admin.ModelAdmin):
    list_display = ['document', 'user', 'action', 'timestamp', 'ip_address']
    list_filter = ['action', 'timestamp']
    ordering = ['-timestamp']
    date_hierarchy = 'timestamp'
