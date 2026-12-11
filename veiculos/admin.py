
from django.contrib import admin
from .models import Veiculo, Marca, Cliente, Venda


@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'pais_origem', 'ano_fundacao', 'ativa')
    list_filter = ('ativa', 'pais_origem')
    search_fields = ('nome', 'pais_origem')


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cpf', 'telefone', 'cidade')
    list_filter = ('cidade',)
    search_fields = ('nome', 'cpf')


@admin.register(Veiculo)
class VeiculoAdmin(admin.ModelAdmin):
    list_display = (
        'marca',
        'modelo',
        'ano',
        'preco',
        'combustivel',
        'vendido'
    )

    list_filter = ('marca', 'combustivel', 'vendido')
    search_fields = ('marca__nome', 'modelo')


@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = (
        'veiculo',
        'cliente',
        'data_venda',
        'valor_final',
        'desconto',
        'forma_pagamento'
    )

    list_filter = ('forma_pagamento', 'data_venda')
    search_fields = (
        'veiculo__modelo',
        'cliente__nome',
        'cliente__cpf'
    )

