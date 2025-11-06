from django.db import models

# Create your models here.
class Usuario(models.Model):
    email = models.EmailField(null=False, unique=True)
    senha = models.CharField(null=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []