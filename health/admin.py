from django.contrib import admin

from .models import Consulta, Paciente, Prescricao


@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'cpf', 'data_nascimento', 'telefone', 'created_at', 'updated_at', 'deleted_at')
    search_fields = ('nome', 'cpf', 'telefone')
    list_filter = ('created_at', 'updated_at', 'deleted_at')

@admin.register(Consulta)
class ConsultaAdmin(admin.ModelAdmin):
    list_display = ('id', 'paciente', 'data_hora', 'created_at', 'updated_at', 'deleted_at')
    search_fields = ('paciente__nome',)
    list_filter = ('data_hora', 'created_at', 'updated_at', 'deleted_at')

@admin.register(Prescricao)
class PrescricaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'paciente', 'medicamento', 'dosagem', 'frequencia', 'created_at', 'updated_at', 'deleted_at')
    search_fields = ('paciente__nome', 'medicamento')
    list_filter = ('created_at', 'updated_at', 'deleted_at')
