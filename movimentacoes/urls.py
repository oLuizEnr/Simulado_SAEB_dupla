from django.urls import path
from .views import CriarMovimentacao, ListarMovimentacao

urlpatterns = [
    path('', ListarMovimentacao.as_view(), name='lista_movimentacoes'),
    path('criar/', CriarMovimentacao.as_view(), name='criar_movimentacao'),
]