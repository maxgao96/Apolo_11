from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ClienteForm

# Cualquier persona del staff (Vendedor o Admin) puede registrar clientes
@login_required 
def nuevo_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard') # Volvemos al inicio tras guardar
    else:
        form = ClienteForm()
    
    return render(request, 'clientes/nuevo_cliente.html', {'form': form})