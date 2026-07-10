from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):

    tags = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = "__all__"

    def get_tags(self, obj):
        return obj.get_tags()