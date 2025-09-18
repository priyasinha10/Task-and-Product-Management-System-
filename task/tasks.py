from celery import shared_task
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from .models import Task

@shared_task
def send_task_reminder(task_id):
    try:
        task = Task.objects.get(pk=task_id)
    except Task.DoesNotExist:
        return

    subject = f"Reminder: Task '{task.title}' is due soon"
    from_email = None  # uses EMAIL_HOST_USER from settings
    to_email = [task.assigned_user.email]

    html_content = render_to_string('task/send_reminder.html', {'task': task, 'user': task.assigned_user})

    msg = EmailMultiAlternatives(subject, "", from_email, to_email)
    msg.attach_alternative(html_content, "text/html")
    msg.send()
