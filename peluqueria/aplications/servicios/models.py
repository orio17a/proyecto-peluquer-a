from django.db import models

# Create your models here.
class Servicios(models.Model):
    tipo_servicio = models.CharField('Nombre de Servicio', max_length=50, blank=True)
    costo = models.IntegerField(null=True, blank=True)
    observaciones = models.TextField(null=True, blank=True)


    def __str__(self):
        return self.tipo_servicio