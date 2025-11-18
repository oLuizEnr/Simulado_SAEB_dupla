from django.shortcuts import render
from django.views.generic import CreateView, ListView
from .models import Movimentacao
from .forms import MovimentacaoForm
from django.urls import reverse_lazy
from produtos.models import Produto

# Create your views here.
class CriarMovimentacao(CreateView):
    model = Movimentacao
    form_class = MovimentacaoForm
    template_name = 'movimentacoes/add.html'
    success_url = reverse_lazy('estoque')

class ListarMovimentacao(ListView):
    model = Movimentacao
    template_name = 'movimentacoes/movimentacoes.html'
    context_object_name = 'movimentacoes'

def estoque(request):
    produtos = Produto.objects.all().order_by('nome')
    return render(request, 'movimentacoes/estoque.html', {'estoque': produtos})