
from django.test import TestCase
from rest_framework.test import APIClient

from .models import Veiculo, Marca, Cliente, Venda


class VeiculoTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.marca = Marca.objects.create(
            nome="Hyundai",
            pais_origem="Coreia do Sul",
            ano_fundacao=1967,
            ativa=True
        )

        self.cliente = Cliente.objects.create(
            nome="João Silva",
            cpf="12345678901",
            telefone="98999999999",
            cidade="São Luís"
        )

        self.carro = Veiculo.objects.create(
            marca=self.marca,
            modelo="HB20",
            ano=2025,
            quilometragem=15000,
            preco="75000.00",
            combustivel="flex",
        )

    def test_listar_veiculos(self):
        resposta = self.client.get("/api/veiculos/")
        self.assertEqual(resposta.status_code, 200)

    def test_criar_veiculo(self):
        nova_marca = Marca.objects.create(
            nome="Fiat",
            pais_origem="Itália",
            ano_fundacao=1899,
            ativa=True
        )

        novo_carro = {
            "marca": nova_marca.id,
            "modelo": "Argo",
            "ano": 2024,
            "quilometragem": 5000,
            "preco": "72000.00",
            "combustivel": "flex",
        }

        resposta = self.client.post(
            "/api/veiculos/",
            novo_carro,
            format="json"
        )

        self.assertEqual(resposta.status_code, 201)

    def test_ano_invalido(self):
        carro_errado = {
            "marca": self.marca.id,
            "modelo": "Gol",
            "ano": 1980,
            "quilometragem": 100000,
            "preco": "15000.00",
            "combustivel": "gasolina",
        }

        resposta = self.client.post(
            "/api/veiculos/",
            carro_errado,
            format="json"
        )

        self.assertEqual(resposta.status_code, 400)

    def test_quilometragem_negativa(self):
        carro_errado = {
            "marca": self.marca.id,
            "modelo": "Onix",
            "ano": 2023,
            "quilometragem": -50,
            "preco": "68000.00",
            "combustivel": "flex",
        }

        resposta = self.client.post(
            "/api/veiculos/",
            carro_errado,
            format="json"
        )

        self.assertEqual(resposta.status_code, 400)

    def test_veiculo_nao_encontrado(self):
        resposta = self.client.get("/api/veiculos/999/")
        self.assertEqual(resposta.status_code, 404)

    def test_vender_veiculo(self):
        url = f"/api/veiculos/{self.carro.id}/vender/"

        dados_venda = {
            "cliente": self.cliente.id,
            "valor_final": "70000.00",
            "desconto": "5000.00",
            "forma_pagamento": "a_vista"
        }

        venda1 = self.client.post(
            url,
            dados_venda,
            format="json"
        )

        self.assertEqual(venda1.status_code, 201)

        self.carro.refresh_from_db()
        self.assertTrue(self.carro.vendido)

        self.assertEqual(Venda.objects.count(), 1)

        # Tentar vender novamente deve retornar 409
        venda2 = self.client.post(
            url,
            dados_venda,
            format="json"
        )

        self.assertEqual(venda2.status_code, 409)

    def test_deletar_veiculo(self):
        resposta = self.client.delete(
            f"/api/veiculos/{self.carro.id}/"
        )

        self.assertEqual(resposta.status_code, 204)

    def test_impedir_exclusao_marca_com_veiculo(self):
        resposta = self.client.delete(
            f"/api/marcas/{self.marca.id}/"
        )

        self.assertEqual(resposta.status_code, 409)
