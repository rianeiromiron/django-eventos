from django.shortcuts import get_object_or_404, render

from .models import Asistente


def registro_evento(request):
    asistentes = Asistente.objects.all()
    return render(request, 'eventos/registro.html', {'asistentes': asistentes})


def confirmar_asistencia(request, pk):
    asistente = get_object_or_404(Asistente, pk=pk)
    if request.method == 'POST':
        asistente.confirmado = True
        asistente.save()
    return render(request, 'eventos/fragmento_boton.html', {'asistente': asistente})
