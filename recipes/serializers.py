from rest_framework import serializers
from .models import Chef, Recipe, Ingredient


class ChefSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chef
        fields = ['id', 'name', 'country']


class IngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = ['id', 'name', 'quantity', 'recipe']


class RecipeSerializer(serializers.ModelSerializer):
    chef_name = serializers.CharField(source='chef.name', read_only=True)
    ingredients = IngredientSerializer(many=True, read_only=True)

    class Meta:
        model = Recipe
        fields = ['id', 'title', 'chef', 'chef_name', 'cooking_time_minutes', 'ingredients']