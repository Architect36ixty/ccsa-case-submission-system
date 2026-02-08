from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from apps.documents.models import Document, DocumentVersion, DocumentAccessLog
from apps.documents.serializers import DocumentSerializer, DocumentUploadSerializer
from apps.cases.models import Case

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'create':
            return DocumentUploadSerializer
        return DocumentSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role in ['staff', 'admin']:
            return Document.objects.all()
        # Users can see documents from their own cases or public cases
        user_cases = Case.objects.filter(submitter=user).values_list('id', flat=True)
        public_cases = Case.objects.filter(is_public=True).values_list('id', flat=True)
        return Document.objects.filter(case_id__in=list(user_cases) + list(public_cases))

    def perform_create(self, serializer):
        case_id = self.request.data.get('case')
        case = Case.objects.get(id=case_id)
        
        # Log document upload
        document = serializer.save(
            uploaded_by=self.request.user,
            case=case,
            original_filename=self.request.FILES['file'].name,
            file_size=self.request.FILES['file'].size,
            mime_type=self.request.FILES['file'].content_type
        )
        
        # Log access
        DocumentAccessLog.objects.create(
            document=document,
            user=self.request.user,
            action='upload',
            ip_address=self.request.META.get('REMOTE_ADDR'),
            user_agent=self.request.META.get('HTTP_USER_AGENT', '')
        )

    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        document = self.get_object()
        
        # Log download
        DocumentAccessLog.objects.create(
            document=document,
            user=request.user,
            action='download',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT', '')
        )
        
        response = Response({
            'file_url': document.file.url,
            'filename': document.original_filename
        })
        return response

    @action(detail=True, methods=['get'])
    def versions(self, request, pk=None):
        document = self.get_object()
        versions = document.versions.all()
        return Response([{
            'version_number': v.version_number,
            'uploaded_by': v.uploaded_by.email,
            'uploaded_at': v.uploaded_at,
            'change_notes': v.change_notes
        } for v in versions])

    @action(detail=True, methods=['get'])
    def access_logs(self, request, pk=None):
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        document = self.get_object()
        logs = document.access_logs.all()[:50]  # Last 50 access logs
        return Response([{
            'user': log.user.email,
            'action': log.action,
            'timestamp': log.timestamp,
            'ip_address': log.ip_address
        } for log in logs])
