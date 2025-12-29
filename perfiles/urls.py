from django.urls import path
from .views import RegistroUsuario, ProfileUpdateView, CambiarPasswordView

urlpatterns = [
    path('signup/', RegistroUsuario.as_view(), name='signup'),
    path('perfil/editar/', ProfileUpdateView.as_view(), name='edit_profile'), 
    path('perfil/password/', CambiarPasswordView.as_view(), name='change_password'),
]
