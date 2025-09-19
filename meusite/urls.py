from django.contrib import admin
from django.urls import path, include
from produto import views
from produto.views import MeuLoginView
   # sua view de login
from django.conf import settings
from django.conf.urls.static import static

from django.contrib.auth.views import LogoutView

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Livros
    path('livro/', views.lista_livros, name='lista_livro'),
    path('criar/', views.cadastrar_livro, name='cadastrar_livro'),
    path('editar/<int:id>/', views.editar_livro, name="editar_livro"),
    path('excluir/<int:id>/', views.excluir_livro, name="excluir_livro"),

    #  aki e a urls de Empréstimos
    path('emprestimo/', views.lista_emprestimo, name='lista_emprestimo'),
    path('confirmacao/<int:id>/', views.confirma, name="confirmacao"),

    #  url de Login e Logout
    path("login/", MeuLoginView.as_view(), name="login"),
    path('salvar-varios-livros/', views.salvar_varios_livros, name='salvar_varios_livros'),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("cadastro/", views.cadastro, name="cadastro"),
    path("pagina_inicial/", views.pagina_inicial, name="pagina_inicial"),
    path("pesquisar-google/", views.pesquisar_google_books, name="pesquisar_google"),
    path("salvar-livro/", views.salvar_livro, name="salvar_livro"),
    path('', include('produto.urls')),
     #--------------------
    path('usuario/', views.pagina_usuario, name="pagina_usuario"),
    #---------------    
    path('descricao/<int:id>/', views.descricao_livro, name=('descricao_livro')),
    path('devolucao/<int:id>/', views.devolucao, name="livro_devolvido"),
    path('pesquisa/', views.pesquisar_livro, name="pesquisa_livro")
]
# aki a para as imagens media
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)