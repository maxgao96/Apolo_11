from django.contrib import admin
from django.urls import path, include
from seguridad.views import dashboard, registro_staff
from clientes.views import nuevo_cliente
from catalogo.views import nuevo_producto, nueva_variante # <-- Importamos las de catálogo

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cuentas/', include('django.contrib.auth.urls')),
    path('', dashboard, name='dashboard'),
    path('registro-staff/', registro_staff, name='registro_staff'),
    path('nuevo-cliente/', nuevo_cliente, name='nuevo_cliente'),
    path('nuevo-producto/', nuevo_producto, name='nuevo_producto'), # <-- Ruta HU6
    path('nueva-variante/', nueva_variante, name='nueva_variante'), # <-- Ruta HU7
]