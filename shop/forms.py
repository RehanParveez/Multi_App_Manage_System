from django import forms
from django import forms
from shop.models import Products, Order

class ProductForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = "__all__"

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = "__all__"
