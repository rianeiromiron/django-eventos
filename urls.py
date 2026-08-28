from django.urls import path

from . import views

urlpatterns = [
    path('', views.registro_evento, name='registro_evento'),
    path('confirmar/<int:pk>/', views.confirmar_asistencia, name='confirmar_asistencia'),
]
