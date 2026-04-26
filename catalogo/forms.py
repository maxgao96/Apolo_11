from django import forms
from .models import Producto, Variante

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'categoria', 'precio_base']

class VarianteForm(forms.ModelForm):
    class Meta:
        model = Variante
        fields = ['producto', 'nombre', 'precio_adicional']