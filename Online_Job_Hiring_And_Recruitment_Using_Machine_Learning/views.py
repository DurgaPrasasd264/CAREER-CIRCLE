

from django.shortcuts import render


def index(request):
    return render(request,'index.html')

def adminLoginForm(request):
    return render(request,'adminLogin.html')

def UserRegister(request):
    return render(request,'userRegister.html')

def UserLogin(request):
    return render(request,'userLogin.html')

def employers(request):
    return render(request,'employee.html')

def employeeRegisterForm(request):
    return render(request,'employeeRegister.html')


def aboutus(request):
    return render(request,'aboutus.html')