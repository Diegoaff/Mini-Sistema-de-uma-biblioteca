from django.db import models
from time import time

class Produto(models.Model):
    nome = models.CharField(max_length=100, blank=False)
    preco = models.FloatField()
    

from django.db import models

from django.db import models
from django.contrib.auth.models import User  # usuário que faz o empréstimo
from django.db import models

class Livros(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=200)
    capa = models.URLField(max_length=500, blank=True, null=True)
    data_public = models.DateField(null=True)
    categoria = models.CharField(max_length=100,)
    disponivel = models.BooleanField(default=True)
    descricao = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.titulo
    

    

class Emprestimo(models.Model):
    livro = models.ForeignKey(Livros, on_delete=models.CASCADE, related_name="emprestimos")
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="emprestimos")
    disponivel = models.BooleanField(default=True)
    data_emprestimo = models.DateTimeField(auto_now_add=True)
    data_devolucao = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.usuario.username} → {self.livro.titulo}"

from django.contrib.auth.models import User
from django.db import models

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    foto_perfil = models.ImageField(upload_to='usuarios/', blank=True, null=True)

