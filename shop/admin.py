from django.contrib import admin
from shop.models import Products, Order

# Register your models here.
admin.register(Products)
class ProductsAdmin(admin.ModelAdmin):
    list_display = ['name', 'quantity', 'price', 'category']

admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['product', 'quantity', 'date']   
    