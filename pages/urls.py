from django.urls import path
from .views import PostList, PostDetail, PostCreate, PostDelete, PostUpdate
from . import views 

urlpatterns = [
    path('', PostList.as_view(), name='posts'),
    path('<int:pk>/', PostDetail.as_view(), name='post_detalle'),
    path('nuevo/', PostCreate.as_view(), name='post_nuevo'),
    path('<int:pk>/borrar/', PostDelete.as_view(), name='post_borrar'),
     path('<int:pk>/editar/', PostUpdate.as_view(), name='post_editar'),
    path('about/', views.about, name='about'),
]
