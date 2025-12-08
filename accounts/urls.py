from django.urls import path
from accounts.views import OwnLoginView, OwnLogoutView, RegisterationView

urlpatterns = [
    path('login/',OwnLoginView.as_view(), name='login'),
    path('logout/', OwnLogoutView.as_view(), name='logout'),
    path('register/', RegisterationView.as_view(), name='register'),
]

