from django.shortcuts import render

# Create your views here.

from .models import Cliente

def lista_clientes (request):
    clientes = Cliente.objects.all()
    return render(request, 'templates/clientes/clientes.html', {'cliente':clientes})