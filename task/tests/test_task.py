from django.urls import reverse
from rest_framework.test import APITestCase
from django.utils import timezone
from datetime import timedelta
from unittest.mock import patch

from accounts.models import User
from categories.models import Category
from products.models import Product
from task.models import Task

class TaskTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="TestPass123!")
        self.client.force_authenticate(user=self.user)

        self.category = Category.objects.create(name="Electronics")
        self.product = Product.objects.create(name="Laptop", category=self.category, price=1000)

        self.task_data = {
            "title": "Test Task",
            "description": "Task desc",
            "status": "pending",
            "assigned_user": self.user.id,  
            "product": self.product.id,   
            "due_date": (timezone.now() + timedelta(hours=2)).isoformat()
        }

    def test_create_task(self):
        """
        Test creating a task via API POST request.
        """
        url = reverse('task-list-create') 
        response = self.client.post(url, self.task_data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Task.objects.count(), 1)
        task = Task.objects.first()
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.assigned_user, self.user)
        self.assertEqual(task.product, self.product)

    @patch('task.signals.send_task_reminder.apply_async')
    def test_instant_reminder_trigger(self, mock_apply):
        task = Task.objects.create(
            title="Test Task Signal",
            description="Task with signal",
            status="pending",
            assigned_user=self.user,
            product=self.product,
            due_date=timezone.now() + timedelta(hours=2)
        )

        mock_apply.assert_called_once()
        args, kwargs = mock_apply.call_args
        self.assertEqual(args[0], (task.id,))
        self.assertTrue(kwargs.get('countdown') > 0)

