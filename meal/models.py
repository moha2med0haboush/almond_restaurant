from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)


class Meal(models.Model):
    name = models.CharField(max_length=200)
    englishName = models.CharField(max_length=200)
    price = models.IntegerField(default=0)
    category = models.ForeignKey(Category, related_name='meals', on_delete=models.CASCADE)
    image_url = models.URLField(blank=True, null=True)