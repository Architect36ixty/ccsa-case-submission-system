from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from apps.cases.models import Case
from django.db.models import Count
from datetime import datetime, timedelta

class ReportViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.action in ['cases_summary', 'processing_times', 'submission_volume']:
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAuthenticated]
            # Only staff and admin can access detailed reports
            if hasattr(self.request.user, 'role') and self.request.user.role not in ['staff', 'admin']:
                from rest_framework.permissions import IsAdminUser
                permission_classes = [IsAdminUser]
        return [permission() for permission in permission_classes]

    @action(detail=False, methods=['get'])
    def cases_summary(self, request):
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        total_cases = Case.objects.count()
        by_status = dict(Case.objects.values('status').annotate(count=Count('id')).values_list('status', 'count'))
        by_type = dict(Case.objects.values('case_type').annotate(count=Count('id')).values_list('case_type', 'count'))
        by_priority = dict(Case.objects.values('priority').annotate(count=Count('id')).values_list('priority', 'count'))
        
        # Cases submitted in last 30 days
        last_30_days = datetime.now() - timedelta(days=30)
        recent_cases = Case.objects.filter(submission_date__gte=last_30_days).count()
        
        return Response({
            'total_cases': total_cases,
            'by_status': by_status,
            'by_type': by_type,
            'by_priority': by_priority,
            'recent_cases_30_days': recent_cases
        })

    @action(detail=False, methods=['get'])
    def processing_times(self, request):
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        # Calculate average processing times
        resolved_cases = Case.objects.filter(status='resolved')
        
        processing_times = []
        for case in resolved_cases:
            if case.resolution_date and case.submission_date:
                duration = (case.resolution_date - case.submission_date).days
                processing_times.append(duration)
        
        if processing_times:
            avg_time = sum(processing_times) / len(processing_times)
            min_time = min(processing_times)
            max_time = max(processing_times)
        else:
            avg_time = min_time = max_time = 0
        
        return Response({
            'average_days': round(avg_time, 2),
            'minimum_days': min_time,
            'maximum_days': max_time,
            'total_resolved': len(processing_times)
        })

    @action(detail=False, methods=['get'])
    def submission_volume(self, request):
        if request.user.role not in ['staff', 'admin']:
            return Response({'error': 'Access denied'}, status=status.HTTP_403_FORBIDDEN)
        
        # Monthly submission volume for last 12 months
        from django.db.models.functions import TruncMonth
        
        monthly_data = Case.objects.annotate(
            month=TruncMonth('submission_date')
        ).values('month').annotate(
            count=Count('id')
        ).order_by('month')
        
        return Response({
            'monthly_volume': list(monthly_data)
        })

    @action(detail=False, methods=['get'])
    def user_activity(self, request):
        if request.user.role != 'admin':
            return Response({'error': 'Admin access required'}, status=status.HTTP_403_FORBIDDEN)
        
        # User activity report
        from apps.users.models import User
        
        total_users = User.objects.count()
        users_by_role = dict(User.objects.values('role').annotate(count=Count('id')).values_list('role', 'count'))
        
        # Active users in last 30 days
        last_30_days = datetime.now() - timedelta(days=30)
        # Note: This would require last_login tracking
        
        return Response({
            'total_users': total_users,
            'users_by_role': users_by_role
        })
