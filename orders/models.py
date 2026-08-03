from django.db import models
from meal.models import Meal
# Create your models here.
class Order(models.Model):
    location = models.TextField(max_length=100)
    phone = models.TextField(max_length=10)
    name = models.TextField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    ## change it while uploading to real server
    total_price = models.IntegerField(default=0,blank=True,null=True)
    state = models.CharField(default="not_finish",max_length=20)
    note = models.CharField(max_length=200,blank=True,null=True)

class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        related_name='items',
        on_delete=models.CASCADE
    )
    meal = models.ForeignKey(
        Meal,
        on_delete=models.CASCADE
    )
    quantity = models.PositiveIntegerField(default=1)
