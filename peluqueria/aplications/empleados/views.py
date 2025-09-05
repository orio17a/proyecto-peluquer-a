from django.shortcuts import render

# Create your views here.
from .models import Empleado

def lista_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'empleados/lista_empleados.html', {'empleados': empleados})