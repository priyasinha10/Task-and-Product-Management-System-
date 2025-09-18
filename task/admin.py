from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'status', 'assigned_user', 'product', 'due_date', 'created_at', 'updated_at')
    search_fields = ('title', 'description')
    list_filter = ('status', 'assigned_user', 'due_date')
