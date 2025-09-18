from django.db import models
from django.conf import settings
from products.models import Product

class Task(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('inprogress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="task",
        db_index=True 
    )
    title = models.CharField(max_length=255, db_index=True)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', db_index=True)
    assigned_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="task",
        db_index=True
    )
    due_date = models.DateTimeField(db_index=True)

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.status})"

    class Meta:
        indexes = [
            models.Index(fields=['status', 'assigned_user']),
            models.Index(fields=['assigned_user', 'due_date']),
            models.Index(fields=['product', 'due_date']),
            models.Index(fields=['created_at']),
        ]
        ordering = ['due_date']
