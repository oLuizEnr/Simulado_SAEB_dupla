from django.db import models
from produtos.models import Produto

# Create your models here.
class Movimentacao(models.Model):
    TIPO_CHOICES = [
        ('Entrada', 'Entrada'),
        ('Saida', 'Saida')
    ]

    data = models.DateTimeField(auto_now_add=True)
    tipo = models.CharField(choices=TIPO_CHOICES, null=False)
    item = models.ForeignKey(Produto, on_delete=models.CASCADE, null=False)
    quantidade = models.IntegerField(null=False)

    def __str__(self):
        return f'Movimentação realizada em {self.data}, do tipo {self.tipo} envolvendo {self.item}'