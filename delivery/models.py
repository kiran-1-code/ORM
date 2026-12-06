from django.db import models
from django.db import models

class FoodItem(models.Model):
    restaurant_name = models.CharField(max_length=100)
    food_name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.IntegerField()
    rating = models.FloatField()
    delivery_time = models.IntegerField()

    def __str__(self):
        return self.food_name
