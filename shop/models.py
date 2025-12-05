from django.db import models

# Create your models here.
class Products(models.Model):
    name = models.CharField(max_length=60)
    quantity = models.IntegerField(default=0)
    price = models.IntegerField()
    category = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    
class Order(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.quantity} {self.product.name}"
    
    