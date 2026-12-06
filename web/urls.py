from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('login/', views.login, name='login'),
    path('registro/', views.registro, name='registro'),
    path('salir/', views.salir, name='salir'),
    path('panel/', views.panel, name='panel'),
    path('cuestionario/', views.cuestionario, name='cuestionario'),
    path('recomendaciones/', views.recomendaciones, name='recomendaciones'),
    path('historial/', views.historial, name='historial'),
    path('aviso/', views.aviso, name='aviso'),
]