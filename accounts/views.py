from django.shortcuts import render, redirect
from accounts.forms import RegisterForm
from django.views import View
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.urls import reverse_lazy
from django.contrib.auth.views import LogoutView




class RegisterationView(View):
    template_name = 'accounts/register.html'
    
    def get(self, request, *args, **kwargs):
        if request.method == 'GET':
            form = RegisterForm()
            return render(request, self.template_name, {'form': form})
    
    def post(self, request, *args, **kwargs):
        form = RegisterForm(request.POST)
        
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect('login')
        return render(request, self.template_name, {'form': form})
    

class OwnLoginView(View):
    template_name = 'accounts/login.html'
    
    def get(self ,request):
        form = AuthenticationForm()
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        form = AuthenticationForm(data = request.POST)
    
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('course_list')
        return render(request, self.template_name, {'form': form})
    

class OwnLogoutView(LogoutView):
    next_page = 'course_list'
    template_name = 'accounts/logout.html'

