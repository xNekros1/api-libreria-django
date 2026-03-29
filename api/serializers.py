from rest_framework import serializers
from .models import Curso, Alumno, Sucursal, Matricula


class MatriculaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Matricula
        fields = '__all__'


class CursoSerializer(serializers.ModelSerializer):
    matriculas = MatriculaSerializer(many=True, read_only=True)

    class Meta:
        model = Curso
        fields = '__all__'


class AlumnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alumno
        fields = '__all__'


class SucursalSerializer(serializers.ModelSerializer):
    cantidad_matriculas = serializers.IntegerField(read_only=True)

    class Meta:
        model = Sucursal
        fields = '__all__'
