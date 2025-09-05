from django.db import models

from aplications.clientes.models import Cliente
from aplications.empleados.models import Empleado
from aplications.servicios.models import Servicios
# Create your models here.

class Turnos (models.Model):
    tipo_turno = models.CharField('Turno',max_length=100)
    nombre_cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    nombre_empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE)
    tipo_servicio = models.ForeignKey(Servicios, on_delete=models.CASCADE)
    costo = models.IntegerField()
    observaciones = models.CharField(max_length=100)
    fecha_hora = models.DateField()

    def __str__(self):
        return self.tipo_turno
    
    def __str__(self):
        return f' {self.nombre_cliente} - {self.nombre_empleado} - {self.tipo_servicio}'