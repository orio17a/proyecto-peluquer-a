from django.db import models

from datetime import date

# Create your models here.

class Cliente(models.Model):
    nombre = models.CharField('Nombre', max_length=100)
    apellido = models.CharField('Apellido', max_length=100)
    fecha_nacimiento = models.DateField('Fecha de Nacimiento', default='2000-01-01')
    telefono= models.IntegerField( max_length=15, null=True, blank=True)
    email = models.EmailField(max_length=254, blank=True, null=True)
    domicilio = models.CharField('Domicilio', max_length=100, null=True, blank=True)
    
    def __str__(self):
        return f'{self.nombre} {self.apellido} '


    def edad(self):
        today = date.today()
        return today.year - self.fecha_nacimiento.year - ((today.month, today.day) < (self.fecha_nacimiento.month, self.fecha_nacimiento.day))