from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    VeiculoViewSet,
    MarcaViewSet,
    ClienteViewSet,
    VendaViewSet,
    resumo_veiculos
)

router = DefaultRouter()

router.register(r'marcas', MarcaViewSet, basename='marca')
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'veiculos', VeiculoViewSet, basename='veiculo')
router.register(r'vendas', VendaViewSet, basename='venda')

urlpatterns = [
    path('veiculos/resumo/', resumo_veiculos, name='resumo-veiculos'),
]

urlpatterns += router.urls
