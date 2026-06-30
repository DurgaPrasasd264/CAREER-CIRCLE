import time
from django.shortcuts import render
from django.contrib import messages

from Admin.models import *
from RecruitmentTeam.models import Employer
from Users.models import UserRegistrationModel

# Create your views here.

def adminHome(request):
    return render(request,'admin/adminHome.html')

def adminForgotPassword(request):
    if request.method=='POST':
        loginid=request.POST['loginid']
        password=request.POST['password']
        pass1=request.POST['password1']
        pass2=request.POST['password2']
        
        try:
            if pass1==pass2:
                ar=AdminTable.objects.get(loginid=loginid,password=password)
                ar.password=pass1

                try:
                    ar.full_clean()
                    ar.save()
                    messages.success(request,'Password updated Sucessfully')
                    return render(request,'adminLogin.html')
                except:
                    message='Password must contain at least one number, one uppercase, one lowercase letter, and at least 8 characters'

                    messages.success(request,message)
                    return render(request,'admin/adminForgotPassword.html')

            else:
                messages.success(request,'Password missmatched')
                return render(request,'admin/adminForgotPassword.html')
        except Exception as e:
            messages.error(request,'old password missmatched')
            return render(request,'admin/adminForgotPassword.html')

    return render(request,'admin/adminForgotPassword.html')

def adminLoginCheck(request):
    if request.method=="POST":
        username=request.POST['loginid']
        password=request.POST['password']
        try:

            ar=AdminTable.objects.get(loginid=username,password=password)

            if ar.loginid==username and ar.password==password:
                return render(request,'admin/adminHome.html')
            else:
                messages.error(request,'Invalid credintials')
                return render(request,'adminLogin.html')
        except Exception :
            messages.error(request,'Invalid credintials')
            return render(request,'adminLogin.html')
            
            


# def forgotpassword(request):
#     if 
def employeeDetails(request):
    empdata=Employer.objects.all()
    return render(request,'admin/employerDetails.html',{'empdata':empdata})


def userDetails(request):
    data=UserRegistrationModel.objects.all()
    return render(request,'admin/userDetails.html',{'data':data})



def searchEmployee(request):
    if request.method == "POST":
        empid = request.POST.get('employeeId')  # Get the empid from the form
        print(empid)
        if empid:
            # List of all company models
            company_models = [CompanyModel1, CompanyModel2, CompanyModel3, CompanyModel4, CompanyModel5]

            matched_company = None

            for model in company_models:
                try:
                    # Check if the empid exists in the current company model
                    matched_company = model.objects.get(companyid=empid)
                    print(matched_company)
                    break  # Exit loop once a match is found
                except model.DoesNotExist:
                    continue  # Move to the next model if no match is found

            if matched_company:
                # Fetch all associated employer data
                employer_data = Employer.objects.all()
                time.sleep(10)

                return render(request, 'admin/employerDetails.html', {'empdata': employer_data,'employee': matched_company})
            else:
                # No company matched with the provided empid
                employer_data = Employer.objects.all()

                return render(request, 'admin/employerDetails.html', {'empdata': employer_data})
        else:
            # empid was not provided
            return render(request, 'admin/employerDetails.html', {
                'error': "Please provide a valid Employee ID."
            })
    else:
        # Render the search form initially
        return render(request, 'admin/employerDetails.html')



def activateEmployer(request):
    id = request.GET['id']
    employer = Employer.objects.get(id=id)
    if employer.status == 'waiting':
        employer.status = "activated"
        employer.save()

    empdata = Employer.objects.all()
    return render(request, 'admin/employerDetails.html', {'empdata': empdata})

def deleteEmployer(request):
    id = request.GET['id']
    employer = Employer.objects.get(id=id)
    employer.delete()

    empdata = Employer.objects.all()
    return render(request, 'admin/employerDetails.html', {'empdata': empdata})
        



    
def activateUser(request):
    id=request.GET['id']
    usu=UserRegistrationModel.objects.get(id=id)
    if usu.status=='waiting':
        usu.status="activated"
        usu.save()

        data=UserRegistrationModel.objects.all()
        return render(request,'admin/userDetails.html',{'data':data})

def deleteUser(request):
    id=request.GET['id']
    usu=UserRegistrationModel.objects.get(id=id)
    usu.delete()

    data=UserRegistrationModel.objects.all()
    return render(request,'admin/userDetails.html',{'data':data})