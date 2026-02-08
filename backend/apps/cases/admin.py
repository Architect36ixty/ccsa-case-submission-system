from django.contrib import admin
from apps.cases.models import Case, CaseStatusHistory, CaseNote

@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ['case_number', 'title', 'submitter', 'status', 'priority', 'case_type', 'submission_date']
    list_filter = ['status', 'priority', 'case_type', 'submission_date']
    search_fields = ['case_number', 'title', 'description', 'submitter__email']
    ordering = ['-submission_date']
    date_hierarchy = 'submission_date'
    readonly_fields = ['case_number', 'submission_date']


@admin.register(CaseStatusHistory)
class CaseStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ['case', 'status', 'changed_by', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['case__case_number', 'notes']
    ordering = ['-created_at']


@admin.register(CaseNote)
class CaseNoteAdmin(admin.ModelAdmin):
    list_display = ['case', 'author', 'created_at', 'is_internal']
    list_filter = ['is_internal', 'created_at']
    search_fields = ['case__case_number', 'content']
    ordering = ['-created_at']
