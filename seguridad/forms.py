from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario

class RegistroStaffForm(UserCreationForm):
    class Meta:
        model = Usuario
        # Aquí le decimos a Django exactamente qué campos queremos mostrar en la pantalla
        fields = ['username', 'first_name', 'last_name', 'email', 'ci', 'celular', 'rol']