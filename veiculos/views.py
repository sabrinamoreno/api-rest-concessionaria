
from django.db import transaction
from django.db.models.deletion import ProtectedError
from django.shortcuts import get_object_or_404

from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response

from .models import Veiculo, Marca, Cliente, Venda
from .serializers import (
    VeiculoSerializer,
    MarcaSerializer,
    ClienteSerializer,
    VendaSerializer
)


# Tratamento de exclusões protegidas
class ProtectedDeleteMixin:

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)

        except ProtectedError:
            return Response(
                {
                    "erro": "Não é possível excluir este registro, "
                            "pois existem registros relacionados."
                },
                status=status.HTTP_409_CONFLICT
            )


# ViewSet de marcas
class MarcaViewSet(ProtectedDeleteMixin, viewsets.ModelViewSet):
    queryset = Marca.objects.all()
    serializer_class = MarcaSerializer


# ViewSet de clientes
class ClienteViewSet(ProtectedDeleteMixin, viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


# ViewSet de veículos
class VeiculoViewSet(ProtectedDeleteMixin, viewsets.ModelViewSet):
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer

    def get_queryset(self):
        queryset = Veiculo.objects.select_related('marca').all()

        marca = self.request.query_params.get('marca')
        marca_id = self.request.query_params.get('marca_id')
        combustivel = self.request.query_params.get('combustivel')
        preco_max = self.request.query_params.get('preco_max')

        if marca:
            queryset = queryset.filter(marca__nome__icontains=marca)

        if marca_id:
            queryset = queryset.filter(marca_id=marca_id)

        if combustivel:
            queryset = queryset.filter(combustivel=combustivel)

        if preco_max:
            queryset = queryset.filter(preco__lte=preco_max)

        return queryset

    # Ação para registrar a venda de um veículo
    @action(detail=True, methods=['post'])
    def vender(self, request, pk=None):

        with transaction.atomic():

            veiculo = get_object_or_404(
                Veiculo.objects.select_for_update(),
                pk=pk
            )

            if veiculo.vendido or Venda.objects.filter(
                veiculo=veiculo
            ).exists():
                return Response(
                    {"erro": "Este veículo já foi vendido."},
                    status=status.HTTP_409_CONFLICT
                )

            dados = request.data.copy()
            dados['veiculo'] = veiculo.pk

            serializer = VendaSerializer(data=dados)

            if not serializer.is_valid():
                return Response(
                    serializer.errors,
                    status=status.HTTP_400_BAD_REQUEST
                )

            venda = serializer.save()

            veiculo.vendido = True
            veiculo.save(update_fields=['vendido'])

        return Response(
            {
                "mensagem": "Veículo vendido com sucesso!",
                "venda": VendaSerializer(venda).data
            },
            status=status.HTTP_201_CREATED
        )


# ViewSet de vendas
class VendaViewSet(viewsets.ModelViewSet):
    queryset = Venda.objects.select_related(
        'veiculo',
        'cliente',
        'veiculo__marca'
    ).all()

    serializer_class = VendaSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        veiculo = self.request.query_params.get('veiculo')
        cliente = self.request.query_params.get('cliente')

        if veiculo:
            queryset = queryset.filter(veiculo_id=veiculo)

        if cliente:
            queryset = queryset.filter(cliente_id=cliente)

        return queryset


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
