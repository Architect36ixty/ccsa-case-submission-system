from django.db import models
import uuid
from apps.cases.models import Case
from apps.users.models import User

def document_upload_path(instance, filename):
    return f'cases/{instance.case.id}/documents/{filename}'

class Document(models.Model):
    DOCUMENT_TYPES = [
        ('complaint', 'Complaint Form'),
        ('evidence', 'Evidence'),
        ('affidavit', 'Affidavit'),
        ('contract', 'Contract'),
        ('financial_record', 'Financial Record'),
        ('correspondence', 'Correspondence'),
        ('legal_brief', 'Legal Brief'),
        ('expert_report', 'Expert Report'),
        ('other', 'Other'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name='documents')
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
    file = models.FileField(upload_to=document_upload_path)
    original_filename = models.CharField(max_length=255)
    document_type = models.CharField(max_length=50, choices=DOCUMENT_TYPES)
    description = models.TextField(blank=True)
    file_size = models.BigIntegerField()
    mime_type = models.CharField(max_length=100)
    
    is_confidential = models.BooleanField(default=False)
    is_evidence = models.BooleanField(default=False)
    version = models.IntegerField(default=1)
    
    uploaded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    checksum = models.CharField(max_length=64, blank=True)

    class Meta:
        db_table = 'documents'
        ordering = ['-uploaded_at']
        verbose_name = 'Document'
        verbose_name_plural = 'Documents'

    def __str__(self):
        return f"{self.original_filename} ({self.case.case_number})"


class DocumentVersion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='versions')
    file = models.FileField(upload_to=document_upload_path)
    version_number = models.IntegerField()
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    change_notes = models.TextField(blank=True)

    class Meta:
        db_table = 'document_versions'
        ordering = ['-version_number']

    def __str__(self):
        return f"{self.document.original_filename} v{self.version_number}"


class DocumentAccessLog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='access_logs')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=50, choices=[
        ('view', 'Viewed'),
        ('download', 'Downloaded'),
        ('edit', 'Edited'),
        ('delete', 'Deleted'),
    ])
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'document_access_logs'
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.user.email} {self.action} {self.document.original_filename}"
