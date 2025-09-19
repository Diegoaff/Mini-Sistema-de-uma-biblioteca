from django.apps import AppConfig


class ProdutoConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'produto'

from django import forms

class PesquisaLivroForm(forms.Form):
    titulo = forms.CharField(label='Pesquisar por título', max_length=200, required=False)
