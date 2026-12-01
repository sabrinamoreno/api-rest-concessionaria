from django.contrib import admin
from .models import Veiculo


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

    search_fields = ('marca', 'modelo')
