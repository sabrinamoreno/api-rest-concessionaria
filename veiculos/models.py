
from django.db import models


class Marca(models.Model):
    nome = models.CharField(max_length=60, unique=True)
    pais_origem = models.CharField(max_length=60)
    ano_fundacao = models.PositiveIntegerField()
    ativa = models.BooleanField(default=True)

    def __str__(self):
        return self.nome

    class Meta:
        ordering = ['nome']


class Cliente(models.Model):
    nome = models.CharField(max_length=120)
    cpf = models.CharField(max_length=11, unique=True)
    telefone = models.CharField(max_length=15)
    cidade = models.CharField(max_length=80)

    def __str__(self):
        return self.nome

    class Meta:
        ordering = ['nome']


class Veiculo(models.Model):

    COMBUSTIVEL_CHOICES = [
        ('flex', 'Flex'),
        ('gasolina', 'Gasolina'),
        ('diesel', 'Diesel'),
        ('eletrico', 'Elétrico'),
    ]

    marca = models.ForeignKey(
        Marca,
        on_delete=models.PROTECT,
        related_name='veiculos'
    )
    modelo = models.CharField(max_length=100)
    ano = models.IntegerField()
    quilometragem = models.IntegerField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    combustivel = models.CharField(
        max_length=20,
        choices=COMBUSTIVEL_CHOICES
    )

    vendido = models.BooleanField(default=False)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.marca.nome} {self.modelo}"

    class Meta:
        ordering = ['marca__nome', 'modelo']


class Venda(models.Model):

    FORMA_PAGAMENTO_CHOICES = [
        ('a_vista', 'À vista'),
        ('financiado', 'Financiado'),
        ('consorcio', 'Consórcio'),
    ]

    data_venda = models.DateTimeField(auto_now_add=True)
    valor_final = models.DecimalField(max_digits=12, decimal_places=2)
    desconto = models.DecimalField(max_digits=10, decimal_places=2)
    forma_pagamento = models.CharField(
        max_length=20,
        choices=FORMA_PAGAMENTO_CHOICES
    )

    veiculo = models.ForeignKey(
        Veiculo,
        on_delete=models.PROTECT,
        unique=True,
        related_name='venda'
    )
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name='vendas'
    )

    def __str__(self):
        return f"Venda: {self.veiculo} - {self.cliente}"

    class Meta:
        ordering = ['-data_venda']
