# categories/tests/test_category.py
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from categories.models import Category

User = get_user_model()

class CategoryTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="TestPass123!")
        self.client.force_authenticate(user=self.user)
        self.category_data = {"name": "Electronics"}

    def test_create_category(self):
        url = reverse('category-list-create')
        response = self.client.post(url, self.category_data, format='json')
        self.assertEqual(response.status_code, 201)
