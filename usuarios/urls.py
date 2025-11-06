from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import CriarUsuario, inicio

urlpatterns = [
    path('logout/', LogoutView.as_view(), name='logout'),
    path('cadastro/', CriarUsuario.as_view(), name='cadastro'),
    path('', inicio, name='inicio')
]