from django.contrib import admin
from django.urls import path, include
from seguridad.views import dashboard  # Importamos la vista que acabas de crear

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cuentas/', include('django.contrib.auth.urls')),
    path('', dashboard, name='dashboard'), # Esta es la ruta de tu panel principal
]