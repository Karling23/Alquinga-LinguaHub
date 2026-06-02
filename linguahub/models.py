from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Curso(models.Model):
    codCurso = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.codCurso

class EEstudiante(models.Model):
    nombre = models.CharField(max_length=120)
    matricula = models.CharField(max_length=20, unique=True)
    nota_parcial = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    nota_final = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    aprobado = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.codCurso.nombre}"