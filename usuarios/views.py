from django.shortcuts import render
from django.views.generic import CreateView
from .models import Usuario
from .forms import UsuarioForm
from django.urls import reverse_lazy

# Create your views here.
class CriarUsuario(CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'usuarios/add.html'
    success_url = reverse_lazy('login')

def inicio(request):
    return render(request, 'usuarios/inicio.html')