from rest_framework import serializers
from .models import Meal , Category
from django.contrib.auth.password_validation import validate_password

class MealSerializer(serializers.ModelSerializer):
    class Meta:
        model = Meal
        fields = '__all__'


class CategorySerializer(serializers.ModelSerializer):
    meals = MealSerializer(many=True, read_only=True)
    class Meta:
        model = Category
        fields = ['name', 'meals']


class SimpleCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class ChangePasswordSerializer(serializers.Serializer):
    oldPassword = serializers.CharField(required=True)
    newPassword = serializers.CharField(required=True)

    def validate_new_password(self, value):
        validate_password(value)
        return value



