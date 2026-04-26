from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    ROLES = (
        ('Administrador', 'Administrador'),
        ('Vendedor', 'Vendedor'),
    )
    ci = models.CharField(max_length=20, unique=True, verbose_name="Cédula de Identidad")
    celular = models.CharField(max_length=20, blank=True, null=True)
    rol = models.CharField(max_length=20, choices=ROLES, default='Vendedor')
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.username} - {self.rol}"