from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

# ================================
# HU6: MODELO DE PRODUCTO
# ================================
class Producto(models.Model):
    # Opciones de ejemplo para la categoría (puedes cambiarlas luego)
    CATEGORIAS = (
        ('Bebidas', 'Bebidas'),
        ('Comida Rápida', 'Comida Rápida'),
        ('Postres', 'Postres'),
        ('Otros', 'Otros'),
    )
    
    # Criterio: Nombre y Categoría obligatorios
    nombre = models.CharField(max_length=150, verbose_name="Nombre del Producto")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    categoria = models.CharField(max_length=50, choices=CATEGORIAS, verbose_name="Categoría")
    
    # Criterio: Precio base no puede ser negativo (usamos MinValueValidator)
    precio_base = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(Decimal('0.00'))],
        verbose_name="Precio Base"
    )
    
    # Criterio: Estado automático "Disponible" al guardar (con editable=False el usuario ni lo ve, se pone solo)
    estado = models.CharField(max_length=20, default='Disponible', editable=False)

    def __str__(self):
        return f"{self.nombre} - {self.categoria}"


# ================================
# HU7: MODELO DE VARIANTES
# ================================
class Variante(models.Model):
    # Criterio: Asociar la variante a un Producto ya existente
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='variantes')
    
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Variante (Ej. Tamaño Grande, Queso Extra)")
    
    # Criterio: Valor de 0.00 por defecto si no ingresan precio adicional
    precio_adicional = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=0.00, 
        verbose_name="Precio Adicional"
    )

    def __str__(self):
        return f"{self.nombre} (+ {self.precio_adicional}) para {self.producto.nombre}"