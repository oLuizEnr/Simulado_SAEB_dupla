from django.urls import path
from .views import CriarMovimentacao, ListarMovimentacao, estoque

urlpatterns = [
    path('historico/', ListarMovimentacao.as_view(), name='lista_movimentacoes'),
    path('criar/', CriarMovimentacao.as_view(), name='criar_movimentacao'),
    path('', estoque, name='estoque'),
]