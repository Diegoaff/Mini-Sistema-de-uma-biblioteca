from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.utils import timezone

from .models import Livros, Emprestimo
from .forms import CadastroUsuarioForm
from .forms import forms


def lista_livros(request):
    livros = Livros.objects.all()
    return render(request, 'livro/lista_livro.html', {'livros': livros})


def cadastrar_livro(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        autor = request.POST.get('autor')
        data_public = request.POST.get('data_public')
        categoria = request.POST.get('categoria')
        disponivel = request.POST.get('disponivel') == 'on'
        capa = request.FILES.get('capa')
        descricao = request.POST.get('descricao')

        livro = Livros(
            titulo=titulo,
            autor=autor,
            categoria=categoria,
            disponivel=disponivel,
            data_public=data_public,
            capa=capa,
            descricao=descricao
        )
        livro.save()
        return redirect('lista_livro')

    return render(request, 'livro/cadastrar_livro.html')


def editar_livro(request, id):
    livro = get_object_or_404(Livros, id=id)
    if request.method == "POST":
        livro.titulo = request.POST.get('titulo')
        livro.autor = request.POST.get('autor')
        livro.data_public = request.POST.get('data_public')
        livro.categoria = request.POST.get('categoria')
        livro.capa = request.POST.get('capa')
        livro.descricao = request.POST.get('descricao')
    
        if request.FILES.get('capa'):
            livro.capa = request.FILES.get('capa')

        livro.save()
        return redirect('lista_livro')

    return render(request, 'livro/editar_livro.html', {"livro": livro})


def excluir_livro(request, id):
    livro = get_object_or_404(Livros, id=id)
    if request.method == "POST":
        livro.delete()
        return redirect('lista_livro')

    return render(request, 'livro/excluir_livro.html', {'livro': livro})


@login_required
def confirma(request, id):
    livro = get_object_or_404(Livros, id=id)

    if request.method == "POST":
        if livro.disponivel:
            livro.disponivel = False
            livro.save()

            Emprestimo.objects.create(
                livro=livro,
                usuario=request.user
            )

        return redirect('lista_emprestimo')

    return render(request, 'emprestimo/confirmacao.html', {'livro': livro})


class MeuLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True


def cadastro(request):
    if request.method == "POST":
        form = CadastroUsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = CadastroUsuarioForm()

    return render(request, "accounts/cadastro.html", {"form": form})


def pagina_inicial(request):
    livros = Livros.objects.all()
    return render(request, 'inicio/pagina_inicial.html', {'livros': livros})


def pagina_usuario(request):
    return render(request, 'inicio/pagina_usuario.html')


def descricao_livro(request, id):
    livro = get_object_or_404(Livros, id=id)
    return render(request, 'inicio/descricao_livro.html', {'livro': livro})


def lista_emprestimo(request):
    emprestimos = Emprestimo.objects.filter(usuario=request.user)
    return render(request, "emprestimo/lista_emprestimo.html", {"emprestimos": emprestimos})


@login_required
def devolucao(request, id):
    livro = get_object_or_404(Livros, id=id)

    if request.method == "POST":
        if not livro.disponivel:
            livro.disponivel = True
            livro.save()

            emprestimo = Emprestimo.objects.filter(livro=livro, usuario=request.user).last()
            if emprestimo:
                emprestimo.delete()

        return redirect('lista_emprestimo')

    return render(request, 'emprestimo/devolucao_confirmacao.html', {'livro': livro})


from django.shortcuts import render
from .models import Livros
from .forms import PesquisaLivroForm

def pesquisar_livro(request):
    form = PesquisaLivroForm(request.GET or None)
    resultados = []

    if form.is_valid():
        titulo = form.cleaned_data.get('titulo')
        if titulo:
            resultados = Livros.objects.filter(titulo__icontains=titulo)

    return render(request, 'livro/pesquisa_livro.html', {'form': form, 'resultados': resultados})
import requests
from django.shortcuts import render
from .forms import PesquisaGoogleForm

def pesquisar_google_books(request):
    resultados = []
    if request.method == "POST":
        form = PesquisaGoogleForm(request.POST)
        if form.is_valid():
            termo = form.cleaned_data['termo']
            url = f"https://www.googleapis.com/books/v1/volumes?q={termo}"
            response = requests.get(url)
            if response.status_code == 200:
                dados = response.json()
                for item in dados.get("items", []):
                    volume_info = item.get("volumeInfo", {})
                    resultados.append({
                        "titulo": volume_info.get("title"),
                        "autores": volume_info.get("authors"),
                        "publicado": volume_info.get("publishedDate"),
                        "descricao": volume_info.get("description"),
                        "imagem": volume_info.get("imageLinks", {}).get("thumbnail"),
                    })
            # salvar resultados na sessão
            request.session['resultados_google'] = resultados
    else:
        form = PesquisaGoogleForm()

    return render(
        request, 
        "produto/pesquisar_google.html", 
        {"form": form, "resultados": resultados}
    )


from datetime import datetime
from django.shortcuts import redirect
from .models import Livros


def salvar_livro(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo") or "Sem título"
        autor = request.POST.get("autor") or "Desconhecido"
        descricao = request.POST.get("descricao") or ""
        capa = request.POST.get("capa") or ""
        categoria = request.POST.get("categoria") or "Sem categoria"
        disponivel = request.POST.get("disponivel", "True") == "True"

        data_public_str = request.POST.get("data_public")
        data_public = None
        if data_public_str:
            try:
                if len(data_public_str) == 4:
                    data_public_str += "-01-01"
                elif len(data_public_str) == 7:
                    data_public_str += "-01"
                data_public = datetime.strptime(data_public_str, "%Y-%m-%d").date()
            except:
                data_public = None

        Livros.objects.create(
            titulo=titulo,
            autor=autor,
            descricao=descricao,
            capa=capa,
            data_public=data_public,
            categoria=categoria,
            disponivel=disponivel
        )

    return redirect("pagina_inicial")

def salvar_varios_livros(request):
    if request.method == "POST":
        resultados = request.session.get('resultados_google', [])
        selecionados = request.POST.getlist("livros_selecionados")

        for idx in selecionados:
            idx = int(idx)
            livro_data = resultados[idx]

            Livros.objects.create(
                titulo=livro_data.get("titulo", "Sem título"),
                autor=", ".join(livro_data.get("autores", ["Desconhecido"])),
                descricao=livro_data.get("descricao", ""),
                data_public=None,  # opcional: você pode converter a data se quiser
                categoria="Sem categoria",
                disponivel=True,
                capa=livro_data.get("imagem", "")
            )

    return redirect("pagina_inicial")
