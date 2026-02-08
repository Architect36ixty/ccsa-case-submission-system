from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from apps.cases.models import Case, CaseStatusHistory, CaseNote
from apps.cases.serializers import (
    CaseSerializer, CaseCreateSerializer, 
    CaseStatusHistorySerializer, CaseNoteSerializer
)
from apps.users.permissions import IsCaseSubmitter, IsCaseHandler, IsAdmin

class CaseViewSet(viewsets.ModelViewSet):
    queryset = Case.objects.all()
    serializer_class = CaseSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'case_type', 'priority', 'is_public']
    search_fields = ['title', 'description', 'case_number']
    ordering_fields = ['submission_date', 'updated_at', 'priority']

    def get_serializer_class(self):
        if self.action == 'create':
            return CaseCreateSerializer
        return CaseSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [IsAuthenticated]
        elif self.action in ['create']:
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAuthenticated, IsCaseSubmitter | IsCaseHandler | IsAdmin]
        return [permission() for permission in permission_classes]

    def get_queryset(self):
        user = self.request.user
        if user.role in ['staff', 'admin']:
            return Case.objects.all()
        return Case.objects.filter(submitter=user) | Case.objects.filter(is_public=True)

    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(submitter=self.request.user)
        else:
            serializer.save()

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def update_status(self, request, pk=None):
        case = self.get_object()
        new_status = request.data.get('status')
        notes = request.data.get('notes', '')
        
        if new_status not in dict(Case.STATUS_CHOICES):
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        
        old_status = case.status
        case.status = new_status
        case.save()
        
        CaseStatusHistory.objects.create(
            case=case,
            status=new_status,
            changed_by=request.user,
            notes=notes
        )
        
        return Response({
            'message': f'Status updated from {old_status} to {new_status}',
            'case': CaseSerializer(case).data
        })

    @action(detail=True, methods=['get'])
    def status_history(self, request, pk=None):
        case = self.get_object()
        history = case.status_history.all()
        serializer = CaseStatusHistorySerializer(history, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get', 'post'])
    def notes(self, request, pk=None):
        case = self.get_object()
        
        if request.method == 'GET':
            notes = case.notes.all()
            if request.user.role not in ['staff', 'admin']:
                notes = notes.filter(is_internal=False)
            serializer = CaseNoteSerializer(notes, many=True)
            return Response(serializer.data)
        
        elif request.method == 'POST':
            serializer = CaseNoteSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(case=case, author=request.user)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def my_cases(self, request):
        cases = Case.objects.filter(submitter=request.user)
        serializer = CaseSerializer(cases, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def assigned_to_me(self, request):
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        cases = Case.objects.filter(assigned_to=request.user)
        serializer = CaseSerializer(cases, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def statistics(self, request):
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        from django.db.models import Count
        
        stats = {
            'total_cases': Case.objects.count(),
            'by_status': dict(Case.objects.values('status').annotate(count=Count('id')).values_list('status', 'count')),
            'by_type': dict(Case.objects.values('case_type').annotate(count=Count('id')).values_list('case_type', 'count')),
            'by_priority': dict(Case.objects.values('priority').annotate(count=Count('id')).values_list('priority', 'count')),
        }
        
        return Response(stats)


class CaseStatusHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CaseStatusHistory.objects.all()
    serializer_class = CaseStatusHistorySerializer
    permission_classes = [IsAuthenticated]


class CaseNoteViewSet(viewsets.ModelViewSet):
    queryset = CaseNote.objects.all()
    serializer_class = CaseNoteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role in ['staff', 'admin']:
            return CaseNote.objects.all()
        return CaseNote.objects.filter(case__submitter=user, is_internal=False)
