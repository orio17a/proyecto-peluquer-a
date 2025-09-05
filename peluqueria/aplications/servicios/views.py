from django.shortcuts import render

# Create your views here.
from .models import Servicios

def lista_servicios (request):
    servicios = Servicios.objects.all()
    return render(request,'servicios/servicios.html', {'servicios' : servicios })
