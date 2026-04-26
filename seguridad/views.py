from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# El decorador @login_required protege la pantalla: si alguien no está logueado, lo manda al login.
@login_required 
def dashboard(request):
    return render(request, 'seguridad/dashboard.html')