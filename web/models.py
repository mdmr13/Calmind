
from django.db import models
from django.contrib.auth.models import User


class Evaluacion(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='evaluaciones'
    )

    estres_1 = models.PositiveSmallIntegerField()
    estres_2 = models.PositiveSmallIntegerField()
    estres_3 = models.PositiveSmallIntegerField()
    estres_4 = models.PositiveSmallIntegerField()
    estres_5 = models.PositiveSmallIntegerField()
    estres_6 = models.PositiveSmallIntegerField()
    estres_7 = models.PositiveSmallIntegerField()
    estres_8 = models.PositiveSmallIntegerField()
    estres_9 = models.PositiveSmallIntegerField()
    estres_10 = models.PositiveSmallIntegerField()

    descanso = models.PositiveSmallIntegerField()
    carga_academica = models.PositiveSmallIntegerField()
    puntaje_estres = models.PositiveSmallIntegerField(default=0)

    valor_orientacion = models.FloatField(default=0)
    clasificacion = models.CharField(max_length=20, default='basica')

    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Evaluación de {self.usuario.username} - {self.fecha}'
