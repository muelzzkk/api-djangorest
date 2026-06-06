from django.contrib import admin

from .models import Consulta, Paciente, Prescricao

admin.site.register(Paciente)
admin.site.register(Consulta)
admin.site.register(Prescricao)

