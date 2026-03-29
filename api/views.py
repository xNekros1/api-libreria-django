from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count

from .models import Curso, Alumno, Sucursal, Matricula
from .serializers import (
    CursoSerializer,
    AlumnoSerializer,
    SucursalSerializer,
    MatriculaSerializer
)

class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']

class AlumnoViewSet(viewsets.ModelViewSet):
    queryset = Alumno.objects.all()
    serializer_class = AlumnoSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['rut', 'nombre', 'apellido_paterno', 'apellido_materno']

class SucursalViewSet(viewsets.ModelViewSet):
    queryset = Sucursal.objects.annotate(
        cantidad_matriculas=Count('matricula')
    )
    serializer_class = SucursalSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre', 'ciudad']

class MatriculaViewSet(viewsets.ModelViewSet):
    queryset = Matricula.objects.all()
    serializer_class = MatriculaSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['curso', 'alumno', 'sucursal', 'fecha']