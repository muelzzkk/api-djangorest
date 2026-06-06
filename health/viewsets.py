import hashlib
import json

from django.core.cache import cache
from django.db.models import Q
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination

from .filters import ConsultaFilter, PacienteFilter, PrescricaoFilter
from .models import Consulta, Paciente, Prescricao
from .serializers import ConsultaSerializer, PacienteSerializer, PrescricaoSerializer


class DefaultPagination(PageNumberPagination):
    page_size_query_param = 'page_size'
    max_page_size = 100


def _cache_key(prefix: str, params: dict) -> str:
    raw = json.dumps(params, sort_keys=True, default=str).encode('utf-8')
    return f'{prefix}:{hashlib.md5(raw).hexdigest()}'


class CacheListMixin:
    """Cache apenas para listagens (GET /)

    Chave considera: query_params + página.
    """

    cache_prefix = 'health:list'

    def list(self, request, *args, **kwargs):
        params = {
            **request.query_params.dict(),
            'page': request.query_params.get('page'),
        }
        key = _cache_key(self.cache_prefix, params)

        cached = cache.get(key)
        if cached is not None:
            return cached

        response = super().list(request, *args, **kwargs)

        ttl = getattr(self, 'cache_ttl_seconds', None)
        if ttl is None:
            from django.conf import settings

            ttl = getattr(settings, 'CACHE_TTL_SECONDS', 60)

        # Cache do conteúdo serializado.
        cache.set(key, response.data, timeout=ttl)
        return response


class BaseHealthViewSet(CacheListMixin, viewsets.ModelViewSet):
    pagination_class = DefaultPagination

    # cache_ttl_seconds: opcional override
    cache_ttl_seconds = None

    # Search com query_params
    search_fields = []

    def get_queryset(self):
        qs = super().get_queryset()

        # Search de parâmetros adicionais via query_params
        q = self.request.query_params.get('q')
        if q and hasattr(qs, 'filter'):
            or_query = Q()
            for field in getattr(self, 'search_fields', []):
                or_query |= Q(**{f'{field}__icontains': q})
            if or_query:
                qs = qs.filter(or_query)

        return qs


class PacienteViewSet(BaseHealthViewSet):
    serializer_class = PacienteSerializer
    queryset = Paciente.objects.all().order_by('-created_at')
    filterset_class = PacienteFilter

    cache_prefix = 'health:pacientes'

    search_fields = ['nome', 'cpf', 'telefone']


class ConsultaViewSet(BaseHealthViewSet):
    serializer_class = ConsultaSerializer
    queryset = Consulta.objects.select_related('paciente').all().order_by('-data_consulta')
    filterset_class = ConsultaFilter

    cache_prefix = 'health:consultas'

    search_fields = ['motivo']


class PrescricaoViewSet(BaseHealthViewSet):
    serializer_class = PrescricaoSerializer
    queryset = Prescricao.objects.select_related('consulta').all().order_by('-created_at')
    filterset_class = PrescricaoFilter

    cache_prefix = 'health:prescricoes'

    search_fields = ['medicamento', 'dosagem', 'orientacoes']

