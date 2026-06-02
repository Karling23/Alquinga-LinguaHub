from rest_framework import viewsets, filters, permissions
from .models import Curso, Estudiante
from .serializers import CursoSerializer, EstudianteSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff

class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer
    permission_classes = [IsAdminOrReadOnly]

class EstudianteViewSet(viewsets.ModelViewSet):
    queryset = Estudiante.objects.all()
    serializer_class = EstudianteSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'matricula']
    ordering_fields = ['nota_final']

    def get_queryset(self):
        queryset = Estudiante.objects.all()
        curso = self.request.query_params.get('curso')
        aprobado = self.request.query_params.get('aprobado')
        if curso:
            queryset = queryset.filter(curso__id=curso)
        if aprobado is not None:
            queryset = queryset.filter(aprobado=aprobado.lower() == 'true')
        return queryset

class CalculoNotasView(APIView):
    def post(self, request):
        estudiantes = request.data.get('estudiantes', [])
        resultados_detallados = []
        total_aprobados = 0
        total_becas = 0

        for est in estudiantes:
            nombre = est.get('nombre')
            parcial = est.get('nota_parcial', 0)
            final = est.get('nota_final', 0)
            valor_matricula = est.get('valor_matricula', 0)

            nota_ponderada = (parcial * 0.4) + (final * 0.6)
            
            aprobado = nota_ponderada >= 70
            if aprobado:
                total_aprobados += 1

            porcentaje_beca = 0
            if nota_ponderada >= 90:
                porcentaje_beca = 0.30
            elif 80 <= nota_ponderada < 90:
                porcentaje_beca = 0.15
            
            monto_beca = valor_matricula * porcentaje_beca
            if monto_beca > 0:
                total_becas += 1

            resultados_detallados.append({
                "nombre": nombre,
                "nota_ponderada": round(nota_ponderada, 2),
                "aprobado": aprobado,
                "beca": monto_beca
            })

        return Response({
            "resumen": {
                "total_estudiantes": len(estudiantes),
                "total_aprobados": total_aprobados,
                "total_becas_otorgadas": total_becas
            },
            "detalle": resultados_detallados
        }, status=status.HTTP_200_OK)