from django.db import models
import uuid
from apps.users.models import User

class Case(models.Model):
    CASE_TYPES = [
        ('merger', 'Merger'),
        ('cartel', 'Cartel'),
        ('abuse_dominance', 'Abuse of Dominance'),
        ('price_discrimination', 'Price Discrimination'),
        ('vertical_restraints', 'Vertical Restraints'),
        ('excessive_pricing', 'Excessive Pricing'),
        ('other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('assigned', 'Assigned'),
        ('investigating', 'Investigating'),
        ('hearing_scheduled', 'Hearing Scheduled'),
        ('decision_pending', 'Decision Pending'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
        ('appealed', 'Appealed'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    case_number = models.CharField(max_length=50, unique=True, blank=True)
    title = models.CharField(max_length=255)
    case_type = models.CharField(max_length=50, choices=CASE_TYPES)
    description = models.TextField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='draft')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    
    submitter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submitted_cases')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_cases')
    
    parties_involved = models.TextField(blank=True)
    affected_market = models.TextField(blank=True)
    estimated_damage = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    
    submission_date = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    due_date = models.DateTimeField(null=True, blank=True)
    resolution_date = models.DateTimeField(null=True, blank=True)
    
    is_public = models.BooleanField(default=False)
    requires_urgent_attention = models.BooleanField(default=False)

    class Meta:
        db_table = 'cases'
        ordering = ['-submission_date']
        verbose_name = 'Case'
        verbose_name_plural = 'Cases'

    def __str__(self):
        return f"{self.case_number}: {self.title}"

    def save(self, *args, **kwargs):
        if not self.case_number:
            year = timezone.now().year
            count = Case.objects.filter(submission_date__year=year).count() + 1
            self.case_number = f"CCSA-{year}-{count:05d}"
        super().save(*args, **kwargs)


class CaseStatusHistory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name='status_history')
    status = models.CharField(max_length=50)
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'case_status_history'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.case.case_number} - {self.status}"


class CaseNote(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name='notes')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    is_internal = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'case_notes'
        ordering = ['-created_at']

    def __str__(self):
        return f"Note on {self.case.case_number} by {self.author.email}"


from django.utils import timezone
