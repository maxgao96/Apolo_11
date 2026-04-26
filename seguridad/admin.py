from django.contrib import admin
from .models import Usuario

# Le decimos a Django que muestre nuestra tabla de Usuarios en el panel azul
admin.site.register(Usuario)
