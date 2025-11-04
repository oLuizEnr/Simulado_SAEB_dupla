from django.urls import path
from .views import AdicionarProduto, ListarProduto, DeletarProduto, AtualizarProduto

urlpatterns = [
    path('', ListarProduto.as_view(), name='lista_produtos'),
    path('criar/', AdicionarProduto.as_view(), name='criar_produto'),
    path('deletar/<int:pk>', DeletarProduto.as_view()),
    path('editar/<int:pk>', AtualizarProduto.as_view()),
]