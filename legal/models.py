from django.db import models
from django.core.exceptions import ValidationError

# VALIDACIÓN 1
def validar_nombre(value):
    if len(value) < 3:
        raise ValidationError("El nombre debe tener al menos 3 caracteres")

# VALIDACIÓN 2
def validar_experiencia(value):
    if value < 0:
        raise ValidationError("La experiencia no puede ser negativa")

class Cliente(models.Model):
    nombre = models.CharField(max_length=100, validators=[validar_nombre])
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.nombre


class Abogado(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    anios_experiencia = models.IntegerField(validators=[validar_experiencia])

    def __str__(self):
        return self.nombre


class Caso(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    abogado = models.ForeignKey(Abogado, on_delete=models.CASCADE)
    estado = models.CharField(
        max_length=20,
        choices=[
            ('abierto', 'Abierto'),
            ('en_proceso', 'En proceso'),
            ('cerrado', 'Cerrado'),
        ],
        default='abierto'
    )
    def __str__(self):
        return self.titulo


class Documento(models.Model):
    nombre = models.CharField(max_length=100)
    archivo = models.FileField(upload_to='documentos/')
    caso = models.ForeignKey(Caso, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

class Audiencia(models.Model):
    fecha = models.DateTimeField()
    lugar = models.CharField(max_length=200)
    caso = models.ForeignKey(Caso, on_delete=models.CASCADE)

    def __str__(self):
        return f"Audiencia {self.fecha}"