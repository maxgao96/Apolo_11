from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import ProductoForm, VarianteForm

# Verificamos que sea Administrador
def es_admin(user):
    return user.rol == 'Administrador'

# VISTA PARA HU6 (NUEVO PRODUCTO)
@login_required
@user_passes_test(es_admin, login_url='/')
def nuevo_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProductoForm()
    return render(request, 'catalogo/nuevo_producto.html', {'form': form})

# VISTA PARA HU7 (NUEVA VARIANTE)
@login_required
@user_passes_test(es_admin, login_url='/')
def nueva_variante(request):
    if request.method == 'POST':
        form = VarianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = VarianteForm()
    return render(request, 'catalogo/nueva_variante.html', {'form': form})