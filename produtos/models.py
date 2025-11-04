from django.db import models

# Create your models here.
class Produto(models.Model):
    nome = models.TextField(max_length=20, null=False)
    peso = models.FloatField(null=False)
    tamanho = models.FloatField(null=False)
    material = models.TextField(null=False)