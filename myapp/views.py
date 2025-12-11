from django.http import HttpResponse
from django.shortcuts import render,redirect
from.models import *

from django.contrib.auth import authenticate,login,logout
from django.contrib.messages import success, error
from django.contrib.auth.models import User

def homepage(request):
    return render(request,'index.html')

def aboutpage(request):
    return render(request,'about.html')

def contactpage(request):
    return render(request,'contact.html')

def menupage(request):
    return render(request,'menu.html')

def reservationpage(request):
    return render(request,'reservation.html')

def servicepage(request):
        return render(request,'service.html')

def testimonialpage(request):
    return render(request,'testimonial.html')

# Create your views here.
def user(request):
    user_data=Books.objects.all()

    context={
        "user_data":user_data,


    }
    return render(request,".html",context)


def sf(request):
    if request.method =="POST":
        name=request.POST.get('name')
        

        Books.objects.create(name=name)
        return redirect('home')
    print("get method calld")
    return render(request,'from.html')








def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user_username = User.objects.filter(email=email).first() or User.objects.filter(username=email).first()
        print("\n user_username = ",user_username.username)
        username = user_username.username
        print("\n username = ",username)
        print("\n password = ",password)
        user = authenticate(request, username=username, password=password)
        print("\n user = ",user)
        if user is not None:
            login(request, user)
            success(request, f"Welcome {user.username}!")
            return redirect('reservation')
        else:
            error(request, 'Invalid credentials')
            return render(request, 'auth\login.html')
    return render(request, 'auth\login.html')


def logout_view(request):
    logout(request)
    success(request, f"Goodbye {request.user.username}!")
    return redirect('login_view')

from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not username or not password or not confirm_password:
            messages.error(request, 'All fields are required!')
            return render(request, 'auth\\register.html')
            
        if password != confirm_password:
            messages.error(request, 'Password and confirmation must match!')
            return render(request, 'auth\\register.html',{'username': username})
            
        try:
            User.objects.create_user(username=username, password=password)
            messages.success(request, f'Account created for {username}! Please login.')
            return redirect('login_view')
        except Exception as e:
            if 'username' in str(e):
                messages.error(request, 'Username already exists. Please choose another.')
            else:
                messages.error(request, 'An error occurred during registration.')
            return render(request, 'auth\\register.html',{'username': username})
    
    return render(request, 'auth\\register.html')


