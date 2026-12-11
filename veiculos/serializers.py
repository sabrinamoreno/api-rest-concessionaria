
from rest_framework import serializers
from .models import Veiculo, Marca, Cliente, Venda
from datetime import date


class MarcaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Marca
        fields = [
            'id',
            'nome',
            'pais_origem',
            'ano_fundacao',
            'ativa'
        ]

        read_only_fields = ['id']


class ClienteSerializer(serializers.ModelSerializer):

    class Meta:
        model = Cliente
        fields = [
            'id',
            'nome',
            'cpf',
            'telefone',
            'cidade'
        ]

        read_only_fields = ['id']


class VeiculoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Veiculo

        fields = [
            'id',
            'marca',
            'modelo',
            'ano',
            'quilometragem',
            'preco',
            'combustivel',
            'vendido',
            'data_cadastro'
        ]

        read_only_fields = ['id', 'data_cadastro']

    def validate_ano(self, value):
        ano_atual = date.today().year

        if value < 1990 or value > ano_atual + 1:
            raise serializers.ValidationError(
                f"O ano deve estar entre 1990 e {ano_atual + 1}."
            )

        return value

    def validate_quilometragem(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "A quilometragem não pode ser negativa."
            )

        return value


class VendaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Venda

        fields = [
            'id',
            'veiculo',
            'cliente',
            'data_venda',
            'valor_final',
            'desconto',
            'forma_pagamento'
        ]

        read_only_fields = ['id', 'data_venda']
