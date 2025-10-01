from django.shortcuts import render, redirect
from .forms import RegistrationForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login, logout


def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "User has been created successfully")
            return redirect('login')
    else:
        form = RegistrationForm()
        
    return render(request, 'users/register.html', {"form": form})
        



def login_view(req):
    if req.user.is_authenticated:
        return redirect('/')
    if req.method == "POST":
        form = AuthenticationForm(req, data=req.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(req, user)
                
                if user.role == 'manager':
                   return redirect('manager')
                elif user.role == 'supervisor':
                   return redirect('supervisor')
                else:
                   return redirect('/')
            else:
                messages.error(req, "Invalid username and password")
    else:
        form = AuthenticationForm()
    
    return render(req, 'users/login.html', {"form": form})


def logout_view(req):
    logout(req)
    messages.success(req, f"You are logout")
    return redirect("/")
