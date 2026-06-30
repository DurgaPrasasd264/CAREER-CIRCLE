from django.contrib import admin

from RecruitmentTeam.models import Employer, JobApplication,JobPost

# Register your models here.
admin.site.register(Employer)

admin.site.register(JobPost)

admin.site.register(JobApplication)