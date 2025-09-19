from django.urls import path
from . import views
from . import views_api

urlpatterns = [
    # URLs de templates

    path('emprestar/<int:livro_id>/', views.emprestar_livro_template, name='emprestar_livro_template'),

    # URLs de API
    path('api/livros/disponiveis/', views_api.livros_disponiveis_api, name='livros_disponiveis'),
    path('api/livros/<int:pk>/emprestar/', views_api.emprestar_livro_api, name='emprestar_livro_api'),
]
