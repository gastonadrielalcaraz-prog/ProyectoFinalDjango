from django.shortcuts import render, redirect
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import UpdateView, CreateView 
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm 
from .forms import UserEditForm
from .models import Avatar
from .forms import AvatarForm

class RegistroUsuario(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/registro.html' 
    success_url = reverse_lazy('login')


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserEditForm
    template_name = 'perfiles/edit_profile.html'
    success_url = reverse_lazy('posts')

    def get_object(self):
        return self.request.user


class CambiarPasswordView(LoginRequiredMixin, PasswordChangeView):
    template_name = 'perfiles/change_password.html'
    success_url = reverse_lazy('posts')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        avatar_instance, created = Avatar.objects.get_or_create(user=self.request.user)
        
        if self.request.method == 'POST':
            context['avatar_form'] = AvatarForm(self.request.POST, self.request.FILES, instance=avatar_instance)
        else:
            context['avatar_form'] = AvatarForm(instance=avatar_instance)
        return context

    
    def form_valid(self, form):
        avatar_instance, created = Avatar.objects.get_or_create(user=self.request.user)
        avatar_form = AvatarForm(self.request.POST, self.request.FILES, instance=avatar_instance)
        
        if avatar_form.is_valid():
            avatar_form.save()
            return super().form_valid(form)
        else:
            return self.form_invalid(form)