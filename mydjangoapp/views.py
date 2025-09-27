from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.models import User


# Create your views here.
def shop_page(request):
    return render(request,'shop.html')


def get_data(request):
    product_details = DressDetailsTable.objects.all()
    return render(request, 'shop.html', {"products": product_details})


def signup_page(request):
    return render(request, 'signup.html')


def login_page(request):
    return render(request, 'login.html')

def signup_handler(request):
    if request.method == "POST":
        firstname = request.POST.get("firstname")
        lastname = request.POST.get("lastname")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        if password == confirm_password:
            if User.objects.filter(username=username).exists():
                return redirect("signup")
            elif User.objects.filter(email = email).exists():
                return redirect("signup")
            else:
                user = User.objects.create_user(first_name=firstname,last_name=lastname,username=username,email=email,password=password)
                user.save()
                return redirect("login")
        else:
            return redirect("signup")    

        


