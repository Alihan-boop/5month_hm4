from django.contrib import admin
from .models import Chef, Recipe, Ingredient


class IngredientInline(admin.TabularInline):
    model = Ingredient
    extra = 1


@admin.register(Chef)
class ChefAdmin(admin.ModelAdmin):
    list_display = ['name', 'country']
    list_filter = ['country']
    search_fields = ['name']


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['title', 'chef', 'cooking_time_minutes']
    list_filter = ['chef', 'cooking_time_minutes']
    search_fields = ['title']
    inlines = [IngredientInline]


@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ['name', 'quantity', 'recipe']
    list_filter = ['recipe']
    search_fields = ['name']
