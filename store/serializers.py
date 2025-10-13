from rest_framework import serializers
from .models import Category,Product
 
#category serializer  
class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"
        
#Poducts serializer  
class ProductSerializers(serializers.ModelSerializer):
    category = serializers.StringRelatedField() #show category name instad of id
    class Meta:
        model = Product
        fields = "__all__"
        