from django.db import models


class Asistente(models.Model):
    nombre = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    confirmado = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre
