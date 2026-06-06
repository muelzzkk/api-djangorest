from rest_framework.routers import DefaultRouter

from .viewsets import ConsultaViewSet, PacienteViewSet, PrescricaoViewSet

router = DefaultRouter()
router.register(r'pacientes', PacienteViewSet, basename='pacientes')
router.register(r'consultas', ConsultaViewSet, basename='consultas')
router.register(r'prescricoes', PrescricaoViewSet, basename='prescricoes')

urlpatterns = router.urls

