from rest_framework import serializers
from .models import Livros, Emprestimo

class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livros
        fields = [
            'id',
            'titulo',
            'autor',
            'capa',
            'data_public',
            'categoria',
            'disponivel',
            'descricao',
        ]


class EmprestimoSerializer(serializers.ModelSerializer):
    livro_titulo = serializers.CharField(source='livro.titulo', read_only=True)
    usuario_nome = serializers.CharField(source='usuario.username', read_only=True)

    class Meta:
        model = Emprestimo
        fields = [
            'id',
            'livro',
            'livro_titulo',
            'usuario',
            'usuario_nome',
            'data_emprestimo',
            'data_devolucao',
            'disponivel',
        ]
        read_only_fields = ['data_emprestimo']
