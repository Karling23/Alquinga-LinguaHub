from django.urls import path
from .views import CalculoNotasView, CursoViewSet, EstudianteViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'cursos', CursoViewSet)
router.register(r'estudiantes', EstudianteViewSet)

urlpatterns = [
    path('academia/notas/', CalculoNotasView.as_view(), name='calculo-notas'),
] + router.urls