from django.contrib import admin

# Register your models here.
from atexit import register
from datetime import date
from .models import Servicios

# Register your models here.
admin.site.register(Servicios)