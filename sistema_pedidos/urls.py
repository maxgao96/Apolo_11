from django.contrib import admin
from django.urls import path, include
from seguridad.views import dashboard, registro_staff # <-- Agregamos registro_staff aquí

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cuentas/', include('django.contrib.auth.urls')),
    path('', dashboard, name='dashboard'),
    path('registro-staff/', registro_staff, name='registro_staff'), # <-- Nueva ruta
]