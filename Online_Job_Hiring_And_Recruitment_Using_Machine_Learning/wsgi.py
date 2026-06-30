"""
WSGI config for Online_Job_Hiring_And_Recruitment_Using_Machine_Learning project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Online_Job_Hiring_And_Recruitment_Using_Machine_Learning.settings')

application = get_wsgi_application()
