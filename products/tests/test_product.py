# products/tests/test_product.py
from rest_framework.test import APITestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from products.models import Product, Category

User = get_user_model()

class ProductTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="TestPass123!")
        self.client.force_authenticate(user=self.user)
        self.category = Category.objects.create(name="Electronics")
        self.product_data = {"name": "Laptop", "category": self.category.id, "price": 1200.0}

    def test_create_product(self):
        url = reverse('product-list-create')
        response = self.client.post(url, self.product_data, format='json')
        self.assertEqual(response.status_code, 201)
