import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ccsa_backend.settings')

app = Celery('ccsa_backend')

app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()

app.conf.beat_schedule = {
    'check-overdue-cases': {
        'task': 'apps.cases.tasks.check_overdue_cases',
        'schedule': 3600.0,  # Every hour
    },
    'send-daily-reports': {
        'task': 'apps.reports.tasks.send_daily_reports',
        'schedule': 86400.0,  # Every day
    },
}
