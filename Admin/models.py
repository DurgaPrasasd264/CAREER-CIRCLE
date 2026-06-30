

from django.db import models
from django.core.validators import RegexValidator

class AdminTable(models.Model):

    password_validator = RegexValidator(
        regex=r'(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,}',
        message='Password must contain at least one number, one uppercase, one lowercase letter, and at least 8 characters'
    )
    company_id_validator = RegexValidator(regex=r'^[a-zA-Z0-9]+$', message='Company ID must contain only letters and numbers')

    loginid=models.CharField(max_length=100, unique=True, validators=[company_id_validator])
    password = models.CharField(max_length=100, validators=[password_validator])

    def __str__(self):
        return self.loginid
    

class CompanyModel1(models.Model):
    name = models.CharField(max_length=100)
    companyid = models.CharField(max_length=50, unique=True)
    companyname = models.CharField(max_length=100)
    role = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} - {self.companyname}"

class CompanyModel2(models.Model):
    name = models.CharField(max_length=100)
    companyid = models.CharField(max_length=50, unique=True)
    companyname = models.CharField(max_length=100)
    role = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} - {self.companyname}"

class CompanyModel3(models.Model):
    name = models.CharField(max_length=100)
    companyid = models.CharField(max_length=50, unique=True)
    companyname = models.CharField(max_length=100)
    role = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} - {self.companyname}"

class CompanyModel4(models.Model):
    name = models.CharField(max_length=100)
    companyid = models.CharField(max_length=50, unique=True)
    companyname = models.CharField(max_length=100)
    role = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} - {self.companyname}"

class CompanyModel5(models.Model):
    name = models.CharField(max_length=100)
    companyid = models.CharField(max_length=50, unique=True)
    companyname = models.CharField(max_length=100)
    role = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} - {self.companyname}"
