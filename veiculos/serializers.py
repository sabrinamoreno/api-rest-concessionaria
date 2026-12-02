
from rest_framework import serializers
from .models import Veiculo
from datetime import date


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

