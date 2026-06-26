from django.db import models

class Integrante(models.Model):
    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()

    def __str__(self):
        return self.nombre
    
class Tarea(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=200)

    integrante = models.ForeignKey(
        Integrante,
        on_delete=models.CASCADE
    )
    def __str__(self):
        return self.nombre
