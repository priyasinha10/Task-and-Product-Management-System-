from rest_framework import serializers
from .models import Category

class CategorySerializer(serializers.ModelSerializer):
    subcategories = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = [
            'id', 'name', 'description', 'is_active', 'is_deleted', 
            'parent_category', 'subcategories', 'created_at', 'updated_at'
        ]

    def get_subcategories(self, obj):
        # Recursive nested subcategories
        children = obj.subcategories.filter(is_deleted=False)
        serializer = CategorySerializer(children, many=True)
        return serializer.data
