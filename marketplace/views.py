from django.shortcuts import render
from django.http import HttpResponse 


# Create your views here.
def base(request):
    return render(request,'marketplace/base.html')
def kheti(request):
    return render(request,'marketplace/landingpage.html')
def index(request):
    return render(request,'marketplace/index.html')
def user_login(request):
    return render(request,'marketplace/user_login.html')
def user_login(request):
    return render(request,'marketplace/user_login.html')

def signup(request):
    return render(request,'marketplace/signup.html')


def about(request):
    return render(request,'marketplace/about.html')
def products(request):
    return render(request,'marketplace/products.html')
def contact(request):
    return render(request,'marketplace/contact.html')
def moreaboutus(request):
    return render(request,'marketplace/moreaboutus.html')
def moreaboutus(request):
    return render(request,'marketplace/moreaboutus.html')


#backend process of login 
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate,   login
from django.contrib import messages

def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # Logs in the user
            messages.success(request, "Logged in successfully!")  # Success message
            return redirect('index')  # Redirect after login
        else:
            messages.error(request, "Invalid username or password.")  # Error message
            return redirect('user_login')  # Redirect back to login page
    return render(request, 'marketplace/user_login.html')



#backend of signup 
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect

def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role')  # farmer / buyer (we’ll use later)

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('signup')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Account created successfully. Please login.")
        return redirect('user_login')

    return render(request, 'marketplace/signup.html')



'''
        #logout backend
from django.contrib.auth import logout
from django.contrib import messages
from django.shortcuts import redirect

def user_logout(request):
    logout(request)  # Logs out the user
    messages.success(request, "You have been logged out successfully.")
    return redirect('kheti')  # Redirect to homepage after logout



#login required page protection
from django.contrib.auth.decorators import login_required

@login_required(login_url='user_login')
def index(request):
    return render(request, 'marketplace/index.html')
'''

