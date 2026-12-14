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

    def test_detalhar_e_atualizar_veiculo(self):
        resp_detalhe = self.client.get(f"/api/veiculos/{self.carro.id}/")
        self.assertEqual(resp_detalhe.status_code, 200)
        self.assertEqual(resp_detalhe.data["modelo"], "HB20")
        self.assertEqual(resp_detalhe.data["marca"], self.marca.id)

        resp_patch = self.client.patch(
            f"/api/veiculos/{self.carro.id}/",
            {"preco": "73000.00"},
            format="json",
        )
        self.assertEqual(resp_patch.status_code, 200)
        self.assertEqual(resp_patch.data["preco"], "73000.00")

    def test_criar_veiculo_com_marca_inexistente_retorna_400(self):
        carro_invalido = {
            "marca": 9999,
            "modelo": "Civic",
            "ano": 2024,
            "quilometragem": 0,
            "preco": "150000.00",
            "combustivel": "gasolina",
        }
        resp = self.client.post("/api/veiculos/", carro_invalido, format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("marca", resp.data)

    def test_combustivel_invalido_retorna_400(self):
        carro_invalido = {
            "marca": self.marca.id,
            "modelo": "Gol",
            "ano": 2023,
            "quilometragem": 10000,
            "preco": "50000.00",
            "combustivel": "nuclear",
        }
        resp = self.client.post("/api/veiculos/", carro_invalido, format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("combustivel", resp.data)

    def test_filtrar_veiculos_por_relacionamento_e_atributos(self):
        outra_marca = Marca.objects.create(
            nome="Toyota",
            pais_origem="Japão",
            ano_fundacao=1937,
            ativa=True,
        )
        Veiculo.objects.create(
            marca=outra_marca,
            modelo="Hilux",
            ano=2024,
            quilometragem=1000,
            preco="250000.00",
            combustivel="diesel",
        )

        resp_fk = self.client.get(f"/api/veiculos/?marca_id={outra_marca.id}")
        self.assertEqual(resp_fk.status_code, 200)
        self.assertEqual(len(resp_fk.data), 1)
        self.assertEqual(resp_fk.data[0]["modelo"], "Hilux")

        resp_combinado = self.client.get(
            "/api/veiculos/?marca=Hyundai&combustivel=flex&preco_max=80000"
        )
        self.assertEqual(resp_combinado.status_code, 200)
        self.assertEqual(len(resp_combinado.data), 1)
        self.assertEqual(resp_combinado.data[0]["modelo"], "HB20")

    def test_resumo_veiculos(self):
        resp = self.client.get("/api/veiculos/resumo/")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.data["total_veiculos"], 1)
        self.assertEqual(resp.data["veiculos_vendidos"], 0)
        self.assertEqual(resp.data["veiculos_disponiveis"], 1)

    def test_metodo_nao_permitido_retorna_405(self):
        resp_resumo = self.client.post("/api/veiculos/resumo/", {}, format="json")
        self.assertEqual(resp_resumo.status_code, 405)

        resp_vender = self.client.get(f"/api/veiculos/{self.carro.id}/vender/")
        self.assertEqual(resp_vender.status_code, 405)

    def test_impedir_exclusao_veiculo_com_venda_retorna_409(self):
        Venda.objects.create(
            veiculo=self.carro,
            cliente=self.cliente,
            valor_final="72000.00",
            desconto="3000.00",
            forma_pagamento="a_vista",
        )
        resp = self.client.delete(f"/api/veiculos/{self.carro.id}/")
        self.assertEqual(resp.status_code, 409)
        self.assertIn("erro", resp.data)


class MarcaTests(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.marca = Marca.objects.create(
            nome="Hyundai",
            pais_origem="Coreia do Sul",
            ano_fundacao=1967,
            ativa=True,
        )

    def test_listar_e_detalhar_marca(self):
        resp_lista = self.client.get("/api/marcas/")
        self.assertEqual(resp_lista.status_code, 200)
        self.assertEqual(len(resp_lista.data), 1)

        resp_detalhe = self.client.get(f"/api/marcas/{self.marca.id}/")
        self.assertEqual(resp_detalhe.status_code, 200)
        self.assertEqual(resp_detalhe.data["nome"], "Hyundai")

    def test_criar_atualizar_e_excluir_marca_sem_veiculos(self):
        nova_marca = {
            "nome": "Honda",
            "pais_origem": "Japão",
            "ano_fundacao": 1948,
            "ativa": True,
        }
        resp_post = self.client.post("/api/marcas/", nova_marca, format="json")
        self.assertEqual(resp_post.status_code, 201)
        marca_id = resp_post.data["id"]

        resp_patch = self.client.patch(
            f"/api/marcas/{marca_id}/",
            {"ativa": False},
            format="json",
        )
        self.assertEqual(resp_patch.status_code, 200)
        self.assertFalse(resp_patch.data["ativa"])

        resp_del = self.client.delete(f"/api/marcas/{marca_id}/")
        self.assertEqual(resp_del.status_code, 204)

    def test_impedir_nome_marca_duplicado_retorna_400(self):
        duplicada = {
            "nome": "Hyundai",
            "pais_origem": "Coreia do Sul",
            "ano_fundacao": 1967,
            "ativa": True,
        }
        resp = self.client.post("/api/marcas/", duplicada, format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("nome", resp.data)

    def test_marca_nao_encontrada_retorna_404(self):
        resp = self.client.get("/api/marcas/9999/")
        self.assertEqual(resp.status_code, 404)


class ClienteTests(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.marca = Marca.objects.create(
            nome="Toyota",
            pais_origem="Japão",
            ano_fundacao=1937,
            ativa=True,
        )
        self.cliente = Cliente.objects.create(
            nome="João Silva",
            cpf="12345678901",
            telefone="98999999999",
            cidade="São Luís",
        )
        self.carro = Veiculo.objects.create(
            marca=self.marca,
            modelo="Corolla",
            ano=2024,
            quilometragem=10000,
            preco="140000.00",
            combustivel="flex",
        )

    def test_crud_cliente_sem_vendas(self):
        resp_lista = self.client.get("/api/clientes/")
        self.assertEqual(resp_lista.status_code, 200)
        self.assertEqual(len(resp_lista.data), 1)

        novo_cliente = {
            "nome": "Mariana Alves",
            "cpf": "98765432100",
            "telefone": "98988887777",
            "cidade": "Imperatriz",
        }
        resp_post = self.client.post("/api/clientes/", novo_cliente, format="json")
        self.assertEqual(resp_post.status_code, 201)
        cliente_id = resp_post.data["id"]

        resp_detalhe = self.client.get(f"/api/clientes/{cliente_id}/")
        self.assertEqual(resp_detalhe.status_code, 200)
        self.assertEqual(resp_detalhe.data["cpf"], "98765432100")

        resp_patch = self.client.patch(
            f"/api/clientes/{cliente_id}/",
            {"cidade": "São Luís"},
            format="json",
        )
        self.assertEqual(resp_patch.status_code, 200)
        self.assertEqual(resp_patch.data["cidade"], "São Luís")

        resp_del = self.client.delete(f"/api/clientes/{cliente_id}/")
        self.assertEqual(resp_del.status_code, 204)

    def test_impedir_cpf_duplicado_retorna_400(self):
        duplicado = {
            "nome": "Outro Cliente",
            "cpf": "12345678901",
            "telefone": "98977776666",
            "cidade": "São Luís",
        }
        resp = self.client.post("/api/clientes/", duplicado, format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("cpf", resp.data)

    def test_impedir_exclusao_cliente_com_venda_retorna_409(self):
        Venda.objects.create(
            veiculo=self.carro,
            cliente=self.cliente,
            valor_final="135000.00",
            desconto="5000.00",
            forma_pagamento="a_vista",
        )
        resp = self.client.delete(f"/api/clientes/{self.cliente.id}/")
        self.assertEqual(resp.status_code, 409)
        self.assertIn("erro", resp.data)

    def test_cliente_nao_encontrado_retorna_404(self):
        resp = self.client.get("/api/clientes/9999/")
        self.assertEqual(resp.status_code, 404)

class VendaTests(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.marca = Marca.objects.create(
            nome="Hyundai",
            pais_origem="Coreia do Sul",
            ano_fundacao=1967,
            ativa=True,
        )
        self.cliente = Cliente.objects.create(
            nome="João Silva",
            cpf="12345678901",
            telefone="98999999999",
            cidade="São Luís",
        )
        self.carro = Veiculo.objects.create(
            marca=self.marca,
            modelo="HB20",
            ano=2025,
            quilometragem=15000,
            preco="75000.00",
            combustivel="flex",
        )

    def test_crud_venda(self):
        nova_venda = {
            "veiculo": self.carro.id,
            "cliente": self.cliente.id,
            "valor_final": "71000.00",
            "desconto": "4000.00",
            "forma_pagamento": "consorcio",
        }

        resp_post = self.client.post("/api/vendas/", nova_venda, format="json")
        self.assertEqual(resp_post.status_code, 201)
        venda_id = resp_post.data["id"]

        resp_lista = self.client.get("/api/vendas/")
        self.assertEqual(resp_lista.status_code, 200)
        self.assertEqual(len(resp_lista.data), 1)

        resp_detalhe = self.client.get(f"/api/vendas/{venda_id}/")
        self.assertEqual(resp_detalhe.status_code, 200)
        self.assertEqual(resp_detalhe.data["cliente"], self.cliente.id)

        resp_patch = self.client.patch(
            f"/api/vendas/{venda_id}/",
            {"forma_pagamento": "financiado"},
            format="json",
        )
        self.assertEqual(resp_patch.status_code, 200)
        self.assertEqual(resp_patch.data["forma_pagamento"], "financiado")

        resp_del = self.client.delete(f"/api/vendas/{venda_id}/")
        self.assertEqual(resp_del.status_code, 204)

    def test_criar_venda_com_fk_inexistente_retorna_400(self):
        dados_invalidos = {
            "veiculo": 9999,
            "cliente": 9999,
            "valor_final": "70000.00",
            "desconto": "5000.00",
            "forma_pagamento": "a_vista",
        }
        resp = self.client.post("/api/vendas/", dados_invalidos, format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("veiculo", resp.data)
        self.assertIn("cliente", resp.data)

    def test_impedir_venda_duplicada_para_mesmo_veiculo_retorna_400(self):
        Venda.objects.create(
            veiculo=self.carro,
            cliente=self.cliente,
            valor_final="72000.00",
            desconto="3000.00",
            forma_pagamento="a_vista",
        )
        duplicada = {
            "veiculo": self.carro.id,
            "cliente": self.cliente.id,
            "valor_final": "70000.00",
            "desconto": "5000.00",
            "forma_pagamento": "financiado",
        }
        resp = self.client.post("/api/vendas/", duplicada, format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("veiculo", resp.data)

    def test_filtrar_vendas_por_cliente_e_veiculo(self):
        Venda.objects.create(
            veiculo=self.carro,
            cliente=self.cliente,
            valor_final="71000.00",
            desconto="4000.00",
            forma_pagamento="a_vista",
        )

        resp_cliente = self.client.get(f"/api/vendas/?cliente={self.cliente.id}")
        self.assertEqual(resp_cliente.status_code, 200)
        self.assertEqual(len(resp_cliente.data), 1)

        resp_veiculo = self.client.get(f"/api/vendas/?veiculo={self.carro.id}")
        self.assertEqual(resp_veiculo.status_code, 200)
        self.assertEqual(len(resp_veiculo.data), 1)

    def test_venda_nao_encontrada_retorna_404(self):
        resp = self.client.get("/api/vendas/9999/")
        self.assertEqual(resp.status_code, 404)

    def test_action_vender_com_cliente_inexistente_retorna_400(self):
        url = f"/api/veiculos/{self.carro.id}/vender/"
        dados_invalidos = {
            "cliente": 9999,
            "valor_final": "70000.00",
            "desconto": "5000.00",
            "forma_pagamento": "financiado",
        }
        resp = self.client.post(url, dados_invalidos, format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertIn("cliente", resp.data)
