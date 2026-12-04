
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response

from .models import Veiculo
from .serializers import VeiculoSerializer


class VeiculoViewSet(viewsets.ModelViewSet):
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer

    # Filtros de veículos
    def get_queryset(self):
        queryset = Veiculo.objects.all()

        marca = self.request.query_params.get('marca')
        combustivel = self.request.query_params.get('combustivel')
        preco_max = self.request.query_params.get('preco_max')

        if marca:
            queryset = queryset.filter(marca__icontains=marca)

        if combustivel:
            queryset = queryset.filter(combustivel=combustivel)

        if preco_max:
            queryset = queryset.filter(preco__lte=preco_max)

        return queryset

    # Ação para vender veículo
    @action(detail=True, methods=['post'])
    def vender(self, request, pk=None):
        veiculo = self.get_object()

        if veiculo.vendido:
            return Response(
                {"erro": "Este veículo já foi vendido."},
                status=status.HTTP_409_CONFLICT
            )

        veiculo.vendido = True
        veiculo.save()

        return Response(
            {"mensagem": "Veículo vendido com sucesso!"},
            status=status.HTTP_200_OK
        )


# Rota de resumo dos veículos
@api_view(['GET'])
def resumo_veiculos(request):
    total = Veiculo.objects.count()
    vendidos = Veiculo.objects.filter(vendido=True).count()
    disponiveis = Veiculo.objects.filter(vendido=False).count()

    return Response({
        "total_veiculos": total,
        "veiculos_vendidos": vendidos,
        "veiculos_disponiveis": disponiveis
    })
