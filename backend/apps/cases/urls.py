from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.cases.views import CaseViewSet, CaseStatusHistoryViewSet, CaseNoteViewSet

router = DefaultRouter()
router.register(r'', CaseViewSet)
router.register(r'status-history', CaseStatusHistoryViewSet)
router.register(r'notes', CaseNoteViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
