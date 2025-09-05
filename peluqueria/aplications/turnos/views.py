from django.shortcuts import render

# Create your views here.

from .models import Turnos

def lista_turnos (request):
    turnos = Turnos.objects.all()
    return render(request, 'turnos/turnos.html', {'turnos': turnos})