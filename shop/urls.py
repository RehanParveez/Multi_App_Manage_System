from django.urls import path
from shop.views import product_list, product_create, product_update, product_delete, product_increase_quantity, product_decrease_quantity, order_list, order_create

urlpatterns = [
     path('product/', product_list, name='product_list'),
     path('productcreate/', product_create, name='product_create'),
     path('productupdate/<int:pk>/', product_update, name='product_update'),
     path('productdelete/<int:pk>/', product_delete, name='product_delete'),
     path('productincreasequantity/<int:pk>/', product_increase_quantity, name='product_increase_quantity'),
     path('productdecreasequantity/<int:pk>/', product_decrease_quantity, name='product_decrease_quantity'),
     
     path('order/', order_list, name='order_list'),
     path('ordercreate/', order_create, name='order_create'),
 ]
 