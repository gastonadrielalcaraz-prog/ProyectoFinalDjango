from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, DeleteView, UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin 
from django.contrib.auth.decorators import login_required 
from .models import Post


class PostList(ListView):
    model = Post
    template_name = "pages/post_list.html"
    context_object_name = "posts"


class PostDetail(DetailView):
    model = Post
    template_name = "pages/post_detail.html"


class PostCreate(LoginRequiredMixin, CreateView):
    model = Post
    template_name = "pages/post_form.html"
    fields = ['titulo', 'subtitulo', 'cuerpo']
    success_url = reverse_lazy('posts')

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)


class PostUpdate(LoginRequiredMixin, UpdateView):
    model = Post
    template_name = "pages/post_form.html"
    fields = ['titulo', 'subtitulo', 'cuerpo']
    success_url = reverse_lazy('posts')


class PostDelete(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = "pages/post_confirm_delete.html"
    success_url = reverse_lazy('posts')


@login_required 
def about(request):
    return render(request, "pages/about.html")
