from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Curso(models.Model):
    codigo = models.CharField(max_length=10, unique=True, default=0)
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    matricula = models.CharField(max_length=20, unique=True)
    nota_parcial = models.FloatField(default=0.0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    nota_final = models.FloatField(default=0.0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    aprobado = models.BooleanField(default=False)
    curso = models.ForeignKey(Curso, on_delete=models.PROTECT, related_name='estudiantes')

    def __str__(self):
        return self.nombre