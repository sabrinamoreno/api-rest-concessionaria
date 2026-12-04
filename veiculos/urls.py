from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import VeiculoViewSet, resumo_veiculos


router = DefaultRouter()
router.register(r'veiculos', VeiculoViewSet)

urlpatterns = [
    path('veiculos/resumo/', resumo_veiculos, name='resumo-veiculos'),
]

urlpatterns += router.urls

