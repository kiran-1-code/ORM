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
