from rest_framework.permissions import BasePermission
from apps.cases.models import Case

class IsCaseSubmitter(BasePermission):
    def has_object_permission(self, request, view, obj):
        if isinstance(obj, Case):
            return obj.submitter == request.user
        return False

class IsCaseHandler(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['staff', 'admin']
    
    def has_object_permission(self, request, view, obj):
        if isinstance(obj, Case):
            return obj.assigned_to == request.user or request.user.role == 'admin'
        return False

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'admin'
    
    def has_object_permission(self, request, view, obj):
        return request.user.role == 'admin'

class IsOwnerOrAdmin(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj == request.user or request.user.role == 'admin'
