from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from datetime import timedelta
from .models import Task
from task.tasks import send_task_reminder

@receiver(post_save, sender=Task)
def schedule_task_reminder(sender, instance, created, **kwargs):
    if created:
        reminder_time = instance.due_date - timedelta(hours=1)
        now = timezone.now()
        countdown = (reminder_time - now).total_seconds()
        if countdown > 0:
            # Schedule Celery task 1 hour before due
            send_task_reminder.apply_async((instance.id,), countdown=countdown)
