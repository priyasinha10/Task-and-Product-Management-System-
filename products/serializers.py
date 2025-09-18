from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Product
        fields = [
            "id", "name", "price", "stock", "description",
            "is_active", "is_deleted", "category", "category_name",
            "created_at", "updated_at"
        ]
