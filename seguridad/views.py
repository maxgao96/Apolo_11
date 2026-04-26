from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import RegistroStaffForm

# ==========================================
# VISTA 1: DASHBOARD (PANEL PRINCIPAL)
# ==========================================
@login_required 
def dashboard(request):
    return render(request, 'seguridad/dashboard.html')


# ==========================================
# VISTA 2: REGISTRO DE STAFF (ADMINISTRADORES)
# ==========================================
# Función auxiliar para comprobar si el usuario tiene el rol correcto
def es_admin(user):
    return user.rol == 'Administrador'

# Protegemos la vista: debe estar logueado Y pasar la prueba de ser Administrador
@login_required
@user_passes_test(es_admin, login_url='/') 
def registro_staff(request):
    if request.method == 'POST':
        form = RegistroStaffForm(request.POST)
        if form.is_valid():
            form.save() # Guarda el nuevo empleado en la base de datos
            return redirect('dashboard') # Lo devuelve al panel principal
    else:
        form = RegistroStaffForm()
    
    return render(request, 'seguridad/registro_staff.html', {'form': form})