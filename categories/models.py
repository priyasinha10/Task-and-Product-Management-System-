from django.db import models
from django.conf import settings

class Category(models.Model):
    parent_category = models.ForeignKey(
        'self',
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="subcategories",
        db_index=True
    )
    name = models.CharField(max_length=255, unique=True, db_index=True)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True, db_index=True)
    is_deleted = models.BooleanField(default=False, db_index=True)

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, related_name="categories_created",
        db_index=True
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, related_name="categories_updated",
        db_index=True
    )

    def __str__(self):
        return self.name

    class Meta:
        indexes = [
            models.Index(fields=['is_active', 'is_deleted']),
            models.Index(fields=['parent_category', 'is_deleted']),
            models.Index(fields=['created_at']),
        ]
        ordering = ['name']  # optional ordering
