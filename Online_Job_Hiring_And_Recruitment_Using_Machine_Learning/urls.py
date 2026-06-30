"""Online_Job_Hiring_And_Recruitment_Using_Machine_Learning URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Online_Job_Hiring_And_Recruitment_Using_Machine_Learning import views as mv
from Admin import views as av
from Users import views as uv
from RecruitmentTeam import views as rv

urlpatterns = [
    path('admin/', admin.site.urls),

    #Main View urls
    path('',mv.index,name='index'),
    path('adminLoginForm',mv.adminLoginForm,name='adminLoginForm'),
    path('UserRegister',mv.UserRegister,name='UserRegister'),
    path('UserLogin',mv.UserLogin,name='UserLogin'),
    path('employers',mv.employers,name='employers'),
    path('employeeRegisterForm',mv.employeeRegisterForm,name='employeeRegisterForm'),
    path('aboutus',mv.aboutus,name='aboutus'),


    #AdminUrls
    path('adminLoginCheck',av.adminLoginCheck,name='adminLoginCheck'),
    path('adminHome',av.adminHome,name='adminHome'),
    path('employeeDetails',av.employeeDetails,name='employeeDetails'),
    path('userDetails',av.userDetails,name='userDetails'),
    path('searchEmployee',av.searchEmployee,name='searchEmployee'),
    path('activateEmployer',av.activateEmployer,name='activateEmployer'),
    path('deleteEmployer',av.deleteEmployer,name='deleteEmployer'),
    path('activateUser',av.activateUser,name='activateUser'),
    path('deleteUser',av.deleteUser,name='deleteUser'),
    path('adminForgotPassword',av.adminForgotPassword,name='adminForgotPassword'),
    

    #employer Urls
    path('employeeRegister',rv.employeeRegister,name='employeeRegister'),
    path('Votp',rv.verifyOtp,name='verifyOtp'),
    path('EmployerLoginCheck',rv.EmployerLoginCheck,name='EmployerLoginCheck'),
    path('rtHome',rv.rtHome,name='rtHome'),
    path('jobPost',rv.jobPostings,name='jobPostings'),
    path('deleteJob',rv.deleteJob,name='deleteJob'),
    path('jobApplications',rv.jobApplications,name='jobApplications'),
    path('rtForgotPassword',rv.rtForgotPassword,name='rtForgotPassword'),
    path('rtOtpForgot',rv.rtOtpForgot,name='rtOtpForgot'),
    path('updateProfile',rv.updateProfile,name='updateProfile'),
    path('rtResendOtpForgot',rv.rtResendOtpForgot,name='rtResendOtpForgot'),
    

    #speacial url
    path('Resume',rv.download_resume,name='download_resume'),

    
    #user Urls
    path('register',uv.register,name='register'),
    path('userOtp',uv.userOtp,name='userOtp'),
    path('userHome',uv.userHome,name="userHome"),
    path('userLoginCheck',uv.userLoginCheck,name='userLoginCheck'),
    path('searchJobs',uv.searchJobs,name='searchJobs'),
    path('applyJob',uv.applyJob,name='applyJob'),
    path('upload_resume',uv.upload_resume,name='upload_resume'),
    path('applyToJob',uv.applyToJob,name='applyToJob'),
    path('myApplications',uv.myApplications,name='myApplications'),
    path('deleteUserJob',uv.deleteUserJob,name='deleteUserJob'),
    path('searchJob',uv.searchJob,name='searchJob'),
    path('userForgotPassword',uv.userForgotPassword,name='userForgotPassword'),
    path('uOtpForgot',uv.uOtpForgot,name='uOtpForgot'),
    path('uReSendOtpForgot',uv.uReSendOtpForgot,name='uReSendOtpForgot'),
    path('profileUpdate',uv.profileUpdate,name='profileUpdate'),
    path('userDataUpdate',uv.userDataUpdate,name='userDataUpdate'),
    path('accept_job', rv.accept_job, name='accept_job'),
    path('rejectJob', rv.reject_job, name='reject_job'),
        
]
