from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CadastroUsuarioForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

from django import forms

class PesquisaLivroForm(forms.Form):
    titulo = forms.CharField(label='Pesquisar por título', max_length=200, required=False)

from django import forms

class PesquisaGoogleForm(forms.Form):
    termo = forms.CharField(label="Pesquisar no Google Books", max_length=100)
