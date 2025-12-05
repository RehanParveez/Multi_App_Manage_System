from django.shortcuts import render, redirect, get_object_or_404
from shop.models import Products, Order
from shop.forms import ProductForm, OrderForm

# Create your views here.
def product_list(request):
    products = Products.objects.all()
    return render(request, 'shop/product_list.html', {'products': products})


def product_create(request):
    form = ProductForm(request.POST)
    
    if form.is_valid():
        form.save()
        return redirect('product_list')
    
    return render(request, 'shop/product_form.html', {'form':form})


def product_update(request, pk):
    product = get_object_or_404(Products, pk=pk)
    form = ProductForm(request.POST, instance=product)
    
    if form.is_valid():
        form.save()
        return redirect('product_list')
    
    return render(request, 'shop/product_form.html', {'form':form})


def product_delete(request, pk):
    product = get_object_or_404(Products, pk=pk)
    product.delete()
    return redirect('product_list')


def product_increase_quantity(reqeust, pk):
    product = get_object_or_404(Products, pk=pk)
    
    product.quantity += 1
    product.save()
    
    return redirect('product_list')


def product_decrease_quantity(request, pk):
    product = get_object_or_404(Products, pk=pk)
    
    if product.quantity >= 0:
        product.quantity -= 1
        product.save()
        
        return redirect('product_list')
        

def order_list(request):
    order = Order.objects.select_related('product').all()
    return render(request, 'shop/order_list.html', {'order':order})

def order_create(request):
    form = OrderForm(request.POST)
    if form.is_valid():
        order = form.save()
    
    # this logic is about when order is made then i will reduce the quantity of the product.
    
        product = order.product
        if product.quantity >= order.quantity:
          product.quantity -= order.quantity
          product.save()
        return redirect('order_list')
    return render(request, 'shop/order_form.html',{'form':form})
    