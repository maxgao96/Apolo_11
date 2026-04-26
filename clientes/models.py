from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    telefono = models.CharField(max_length=20, unique=True, verbose_name="Teléfono/WhatsApp")
    correo = models.EmailField(blank=True, null=True, verbose_name="Correo Electrónico (Opcional)")
    fecha_registro = models.DateTimeField(auto_now_add=True) # Se llena solo al crearlo

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.telefono}"