# couriers/celery.py
from __future__ import absolute_import, unicode_literals
import os
from celery import Celery

# set default Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'couriers.settings')

app = Celery('couriers')

# read config from Django settings, using CELERY_ prefix
app.config_from_object('django.conf:settings', namespace='CELERY')

# auto-discover tasks.py in installed apps
app.autodiscover_tasks()
