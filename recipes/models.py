from django.db import models


class Chef(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя шефа")
    country = models.CharField(max_length=100, verbose_name="Страна")

    class Meta:
        verbose_name = "Шеф"
        verbose_name_plural = "Шефы"

    def __str__(self):
        return f"{self.name} ({self.country})"


class Recipe(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название рецепта")
    chef = models.ForeignKey(Chef, on_delete=models.CASCADE, verbose_name="Шеф")
    cooking_time_minutes = models.PositiveIntegerField(verbose_name="Время приготовления (мин)")

    class Meta:
        verbose_name = "Рецепт"
        verbose_name_plural = "Рецепты"

    def __str__(self):
        return self.title


class Ingredient(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название ингредиента")
    quantity = models.CharField(max_length=50, verbose_name="Количество")
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ingredients', verbose_name="Рецепт")

    class Meta:
        verbose_name = "Ингредиент"
        verbose_name_plural = "Ингредиенты"

    def __str__(self):
        return f"{self.name} - {self.quantity}"
