from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import AdminTable, CompanyModel1, CompanyModel2, CompanyModel3, CompanyModel4, CompanyModel5

admin.site.register(CompanyModel1)
admin.site.register(CompanyModel2)
admin.site.register(CompanyModel3)
admin.site.register(CompanyModel4)
admin.site.register(CompanyModel5)


admin.site.register(AdminTable)