# Ex02 Django ORM Web Application
# Date: 26-09-2026
# AIM
To develop a Django application to store and retrieve data from a bank loan database using Object Relational Mapping(ORM).

# DESIGN STEPS
## STEP 1:
Clone the problem from GitHub

## STEP 2:
Create a new app in Django project

## STEP 3:
Enter the code for admin.py and models.py

## STEP 4:
Execute Django admin and create details for 10 cars

# PROGRAM
```
##models.py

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

##admin.py

from django.contrib import admin
from .models import FoodItem


@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'restaurant_name',
        'food_name',
        'category',
        'price',
        'quantity',
        'rating',
        'delivery_time',
    )

    search_fields = ('restaurant_name', 'food_name')

    list_filter = ('category', 'restaurant_name')

    ordering = ('id',)

##urls.py

from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]
```
# OUTPUT
<img width="700" height="500" alt="ex2out" src="https://github.com/user-attachments/assets/8fc3c55c-884b-4660-b31c-48d7137df28b" />
<img width="700" height="500" alt="fwadex2o" src="https://github.com/user-attachments/assets/6107a9ba-5e09-4a33-b70c-9e758eec6ec3" />

# RESULT
Thus the program for creating a database using ORM hass been executed successfully
