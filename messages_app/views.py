from django.shortcuts import render
from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Mensaje

class InboxView(LoginRequiredMixin, ListView):
    model = Mensaje
    template_name = 'messages_app/inbox.html'
    context_object_name = 'mensajes'

    def get_queryset(self):
        # Filtra los mensajes donde el usuario actual es el receptor
        return Mensaje.objects.filter(receptor=self.request.user).order_by('-fecha')

class NuevoMensajeView(LoginRequiredMixin, CreateView):
    model = Mensaje
    fields = ['receptor', 'contenido']
    template_name = 'messages_app/crear_mensaje.html'
    success_url = reverse_lazy('inbox')

    def form_valid(self, form):
        # Asigna automáticamente al usuario logueado como emisor
        form.instance.emisor = self.request.user
        return super().form_valid(form)