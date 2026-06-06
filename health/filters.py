import django_filters

from .models import Consulta, Paciente, Prescricao


class PacienteFilter(django_filters.FilterSet):
    nome = django_filters.CharFilter(field_name='nome', lookup_expr='icontains')
    cpf = django_filters.CharFilter(field_name='cpf', lookup_expr='icontains')
    telefone = django_filters.CharFilter(field_name='telefone', lookup_expr='icontains')

    class Meta:
        model = Paciente
        fields = ['nome', 'cpf', 'telefone']


class ConsultaFilter(django_filters.FilterSet):
    paciente = django_filters.NumberFilter(field_name='paciente_id')
    data_consulta__gte = django_filters.DateTimeFilter(field_name='data_consulta', lookup_expr='gte')
    data_consulta__lte = django_filters.DateTimeFilter(field_name='data_consulta', lookup_expr='lte')
    motivo = django_filters.CharFilter(field_name='motivo', lookup_expr='icontains')

    class Meta:
        model = Consulta
        fields = ['paciente', 'data_consulta__gte', 'data_consulta__lte', 'motivo']


class PrescricaoFilter(django_filters.FilterSet):
    consulta = django_filters.NumberFilter(field_name='consulta_id')
    medicamento = django_filters.CharFilter(field_name='medicamento', lookup_expr='icontains')

    class Meta:
        model = Prescricao
        fields = ['consulta', 'medicamento']

