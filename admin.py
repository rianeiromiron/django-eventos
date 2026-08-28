from django.contrib import admin

from .models import Asistente


@admin.register(Asistente)
class AsistenteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'confirmado')
