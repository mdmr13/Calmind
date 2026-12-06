
from django.contrib import admin
from .models import Evaluacion


@admin.register(Evaluacion)
class EvaluacionAdmin(admin.ModelAdmin):

    list_display = (
        'usuario',
        'puntaje_estres',
        'descanso',
        'carga_academica',
        'valor_orientacion',
        'clasificacion',
        'fecha',
    )

    list_filter = (
        'fecha',
        'usuario',
        'clasificacion',
    )

    search_fields = ('usuario__username',)

    ordering = ('-fecha',)

    readonly_fields = ('fecha',)
