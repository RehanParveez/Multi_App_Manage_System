from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from django.views import View
from shop.models import Products, Order
from django.db.models import Sum, Max, Min, Avg, Count
from shop.forms import ProductForm, OrderForm
from django.contrib import messages

# Create your views here.
# def product_list(request):
#     products = Products.objects.all()
#     return render(request, 'shop/product_list.html', {'products': products})


# def product_create(request):
#     form = ProductForm(request.POST)
    
#     if form.is_valid():
#         form.save()
#         return redirect('product_list')
    
#     return render(request, 'shop/product_form.html', {'form':form})


# def product_update(request, pk):
#     product = get_object_or_404(Products, pk=pk)
#     form = ProductForm(request.POST, instance=product)
    
#     if form.is_valid():
#         form.save()
#         return redirect('product_list')
    
#     return render(request, 'shop/product_form.html', {'form':form})


# def product_delete(request, pk):
#     product = get_object_or_404(Products, pk=pk)
#     product.delete()
#     return redirect('product_list')


# def product_increase_quantity(reqeust, pk):
#     product = get_object_or_404(Products, pk=pk)
    
#     product.quantity += 1
#     product.save()
    
#     return redirect('product_list')


# def product_decrease_quantity(request, pk):
#     product = get_object_or_404(Products, pk=pk)
    
#     if product.quantity >= 0:
#         product.quantity -= 1
#         product.save()
        
#         return redirect('product_list')
        

# def order_list(request):
#     order = Order.objects.select_related('product').all()
#     return render(request, 'shop/order_list.html', {'order':order})

# def order_create(request):
#     form = OrderForm(request.POST)
#     if form.is_valid():
#         order = form.save()
    
#     # this logic is about when order is made then i will reduce the quantity of the product.
    
#         product = order.product
#         if product.quantity >= order.quantity:
#           product.quantity -= order.quantity
#           product.save()
#         return redirect('order_list')
#     return render(request, 'shop/order_form.html',{'form':form})






# Class Based Views

class ProductListView(ListView):
    template_name = 'shop/product_list.html'
    model = Products
    context_object_name = 'products'
    
class ProductCreateView(CreateView):
    template_name = 'shop/product_form.html'
    model = Products
    form_class = ProductForm
    success_url = reverse_lazy('product_list')
    
class ProductUpdateView(UpdateView):
    template_name = 'shop/product_form.html'
    model = Products
    form_class = ProductForm
    success_url = reverse_lazy('product_list')
    
class ProductDeleteView(DeleteView):
    template_name = 'shop/product_confirm_delete.html'
    model = Products
    success_url = reverse_lazy('product_list')
    

class IncreaseQuantityView(View):
    def get(self, request, pk):
        product = get_object_or_404(Products, pk=pk)
        product.quantity += 1
        product.save()
        return redirect('product_list')
    
class DecreaseQuantityView(View):
    def get(self, request, pk):
        product = get_object_or_404(Products, pk=pk)
        if product.quantity >= 0:
          product.quantity -= 1
          product.save()
          
          return redirect('product_list')
      

class OrderListView(ListView):
    template_name = 'shop/order_list.html'
    model = Order
    context_object_name = 'orders'
    queryset = Order.objects.select_related('product').all()
    

class OrderCreateView(CreateView):
    template_name = 'shop/order_form.html'
    model = Order
    form_class = OrderForm
    context_object_name = 'orders'
    success_url = reverse_lazy('order_list')
    
    def form_valid(self, form):
        order = form.save(commit=False)
        
        product = order.product
        if product.quantity >= order.quantity:
            product.quantity -= order.quantity
            product.save()
            order.save()
        else:
            form.add_error('Not enough product quantity')
            return self.form_invalid(form)
            
        return super().form_valid(form)
    
    
class DashBoardView(TemplateView):
    template_name = 'shop/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        context['product_stats'] = Products.objects.aggregate(
            total_products = Count('name'),
            low_count = Sum('quantity'),
            avg_price = Avg('price'),
            high_price = Max('price'),
            low_price  = Min('price'),
        )  
         
        context['low_stock'] =  Products.objects.filter(quantity__lt=5).count
        context['orders'] = Order.objects.select_related('product').all()
        return context
        
class SellingProductView(View):
    def post(self, request, pk):
        product = get_object_or_404(Products, pk=pk)
        amount = int(request.POST.get('amount', 1))
        
        if 0 < amount <= product.quantity:
            product.quantity -= amount
            product.save()
            messages.success(request, 'your product is sold successfully')
        else:
            messages.error(request, 'your quantity is not sufficient')
        
        return redirect('product_detail', pk)
        
        
    
    
        
    
    