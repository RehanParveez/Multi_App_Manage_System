
# Urls For FBV


# from django.urls import path
# from shop.views import product_list, product_create, product_update, product_delete, product_increase_quantity, product_decrease_quantity, order_list, order_create

# urlpatterns = [
#      path('product/', product_list, name='product_list'),
#      path('productcreate/', product_create, name='product_create'),
#      path('productupdate/<int:pk>/', product_update, name='product_update'),
#      path('productdelete/<int:pk>/', product_delete, name='product_delete'),
#      path('productincreasequantity/<int:pk>/', product_increase_quantity, name='product_increase_quantity'),
#      path('productdecreasequantity/<int:pk>/', product_decrease_quantity, name='product_decrease_quantity'),
     
#      path('order/', order_list, name='order_list'),
#      path('ordercreate/', order_create, name='order_create'),
#  ]
 



# Urls For CBV

from django.urls import path
from shop.views import ProductListView, ProductCreateView, ProductUpdateView, ProductDeleteView, IncreaseQuantityView, DecreaseQuantityView, OrderListView, OrderCreateView, DashBoardView, SellingProductView

urlpatterns = [
    path('product/', ProductListView.as_view(), name='product_list'),
    path('productcreate/', ProductCreateView.as_view(), name='product_create'),
    path('productupdate/<int:pk>/', ProductUpdateView.as_view(), name='product_update'),
    path('productdelete/<int:pk>/', ProductDeleteView.as_view(), name='product_delete'),
    path('increasequantity/<int:pk>/', IncreaseQuantityView.as_view(), name='product_increase_quantity'),
    path('decreasequantity/<int:pk>/', DecreaseQuantityView.as_view(), name='product_decrease_quantity'),
    path('sellingproduct/<int:pk>/', SellingProductView.as_view(), name='selling_product'),
    path('dashboard/', DashBoardView.as_view(), name='dashboard'),
    
    path('order/', OrderListView.as_view(), name='order_list'),
    path('ordercreate/', OrderCreateView.as_view(), name='order_create'),
]



