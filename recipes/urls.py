from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ChefViewSet, RecipeViewSet, IngredientViewSet

router = DefaultRouter()
router.register(r'chefs', ChefViewSet)
router.register(r'recipes', RecipeViewSet)
router.register(r'ingredients', IngredientViewSet)

urlpatterns = [
    path('', include(router.urls)),
]