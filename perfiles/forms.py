from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserChangeForm
from .models import Avatar

class UserEditForm(UserChangeForm):
    password = None 
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        labels = {
            'first_name': 'Nombre',
            'last_name': 'Apellido',
            'email': 'Correo Electrónico',
        }
class AvatarForm(forms.ModelForm):
    class Meta:
        model = Avatar
        fields = ['imagen', 'biografia'] 
        labels = {
            'imagen': 'Foto de Perfil',
            'biografia': 'Cuéntanos sobre ti (Biografía)',
        }