from django.urls import path
from .views import InboxView, NuevoMensajeView

urlpatterns = [
    path('inbox/', InboxView.as_view(), name='inbox'),
    path('enviar/', NuevoMensajeView.as_view(), name='enviar_mensaje'),
]
