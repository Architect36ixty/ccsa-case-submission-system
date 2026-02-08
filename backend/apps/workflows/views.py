from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from apps.cases.models import Case
from apps.users.permissions import IsCaseHandler, IsAdmin

class WorkflowViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def triage_queue(self, request):
        """Get cases awaiting triage/assignment"""
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        from apps.cases.serializers import CaseSerializer
        
        # Cases that need triage (submitted but not assigned)
        cases = Case.objects.filter(status='submitted', assigned_to__isnull=True)
        serializer = CaseSerializer(cases, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def my_assignments(self, request):
        """Get cases assigned to the current user"""
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        from apps.cases.serializers import CaseSerializer
        
        cases = Case.objects.filter(assigned_to=request.user)
        serializer = CaseSerializer(cases, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def assign_case(self, request):
        """Assign a case to a staff member"""
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        case_id = request.data.get('case_id')
        user_id = request.data.get('user_id')
        
        try:
            case = Case.objects.get(id=case_id)
            from apps.users.models import User
            assigned_user = User.objects.get(id=user_id)
            
            case.assigned_to = assigned_user
            case.status = 'assigned'
            case.save()
            
            # Log status change
            from apps.cases.models import CaseStatusHistory
            CaseStatusHistory.objects.create(
                case=case,
                status='assigned',
                changed_by=request.user,
                notes=f"Assigned to {assigned_user.get_full_name()}"
            )
            
            from apps.cases.serializers import CaseSerializer
            return Response({
                'message': 'Case assigned successfully',
                'case': CaseSerializer(case).data
            })
        except Case.DoesNotExist:
            return Response({'error': 'Case not found'}, status=status.HTTP_404_NOT_FOUND)
        except User.DoesNotExist:
            return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'])
    def urgent_cases(self, request):
        """Get cases requiring urgent attention"""
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        from apps.cases.serializers import CaseSerializer
        
        cases = Case.objects.filter(requires_urgent_attention=True)
        serializer = CaseSerializer(cases, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def overdue_cases(self, request):
        """Get cases that are past their due date"""
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        from django.utils import timezone
        from apps.cases.serializers import CaseSerializer
        
        cases = Case.objects.filter(due_date__lt=timezone.now(), status__in=['assigned', 'investigating'])
        serializer = CaseSerializer(cases, many=True)
        return Response(serializer.data)
