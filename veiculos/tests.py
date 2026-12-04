from django.test import TestCase
from rest_framework.test import APIClient
from .models import Veiculo


class VeiculoTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.carro = Veiculo.objects.create(
            marca="Hyundai",
            modelo="HB20",
            ano=2025,
            quilometragem=15000,
            preco="75000.00",
            combustivel="flex",
        )

    def test_listar_veiculos(self):
        # Para testar se a lista retorna status 200
        resposta = self.client.get("/api/veiculos/")
        self.assertEqual(resposta.status_code, 200)

    def test_criar_veiculo(self):
        # Para o teste de cadastro
        novo_carro = {
            "marca": "Fiat",
            "modelo": "Argo",
            "ano": 2024,
            "quilometragem": 5000,
            "preco": "72000.00",
            "combustivel": "flex",
        }
        resposta = self.client.post("/api/veiculos/", novo_carro, format="json")
        self.assertEqual(resposta.status_code, 201)

    def test_ano_invalido(self):
        # Para ano abaixo de 1990 deve dar erro 400
        carro_errado = {
            "marca": "Volkswagen",
            "modelo": "Gol",
            "ano": 1980,
            "quilometragem": 100000,
            "preco": "15000.00",
            "combustivel": "gasolina",
        }
        resposta = self.client.post("/api/veiculos/", carro_errado, format="json")
        self.assertEqual(resposta.status_code, 400)

    def test_quilometragem_negativa(self):
        # Para km abaixo de 0 deve dar erro 400
        carro_errado = {
            "marca": "Chevrolet",
            "modelo": "Onix",
            "ano": 2023,
            "quilometragem": -50,
            "preco": "68000.00",
            "combustivel": "flex",
        }
        resposta = self.client.post("/api/veiculos/", carro_errado, format="json")
        self.assertEqual(resposta.status_code, 400)

    def test_veiculo_nao_encontrado(self):
        # Vai procurar um id que nao tem deve dar 404
        resposta = self.client.get("/api/veiculos/999/")
        self.assertEqual(resposta.status_code, 404)

    def test_vender_veiculo(self):
        url = f"/api/veiculos/{self.carro.id}/vender/"

        # Para a 1° venda funciona (200)
        venda1 = self.client.post(url)
        self.assertEqual(venda1.status_code, 200)

        # Ao tentar vender o mesmo carro novamente dar erro 409
        venda2 = self.client.post(url)
        self.assertEqual(venda2.status_code, 409)

    def test_deletar_veiculo(self):
        # Vai retirar o veiculo retorna 204
        resposta = self.client.delete(f"/api/veiculos/{self.carro.id}/")
        self.assertEqual(resposta.status_code, 204)
