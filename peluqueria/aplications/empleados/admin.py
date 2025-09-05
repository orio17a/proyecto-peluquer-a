from django.contrib import admin

from .models import Empleado




# Register your models here.
from atexit import register
from datetime import date


# Register your models here.
admin.site.register(Empleado)