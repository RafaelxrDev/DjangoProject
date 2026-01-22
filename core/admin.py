from django.contrib import admin
from .models import Projeto, Atividade, Colaborador


class AtividadeInline(admin.TabularInline):
    model = Atividade
    extra = 1
    fields = ("titulo", "status", "prazo", "atribuido_para")
    autocomplete_fields = ("atribuido_para",)


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ("nome", "status", "data_inicio", "data_fim", "criado_em", "atualizado_em")
    list_filter = ("status", "data_inicio", "data_fim")
    search_fields = ("nome", "descricao")
    ordering = ("-criado_em",)
    inlines = [AtividadeInline]


@admin.register(Atividade)
class AtividadeAdmin(admin.ModelAdmin):
    list_display = ("titulo", "projeto", "status", "prazo", "atribuido_para", "criado_em")
    list_filter = ("status", "prazo", "projeto")
    search_fields = ("titulo", "descricao", "projeto__nome")
    autocomplete_fields = ("projeto", "atribuido_para")
    ordering = ("-criado_em",)


@admin.register(Colaborador)
class ColaboradorAdmin(admin.ModelAdmin):
    list_display = ("user", "cargo")
    search_fields = ("user__username", "user__email", "cargo")
