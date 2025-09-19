from django.contrib import admin
from .models import Produto, Emprestimo, Livros


admin.site.register(Emprestimo)


# Register your models here.
from django.contrib import admin
from .models import Livros

@admin.register(Livros)
class LivrosAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "capa_preview")

    def capa_preview(self, obj):
        if obj.capa:
            return f'<img src="{obj.capa.url}" width="60" height="80" />'
        return "Sem capa"
    capa_preview.allow_tags = True
    capa_preview.short_description = "Capa"
